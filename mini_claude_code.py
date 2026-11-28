# A minimal tool-use loop (episode 53). Run it inside demo_cart/:
#   cd demo_cart && ../.venv/bin/python ../mini_claude_code.py
# Needs: the .venv (python3 -m venv .venv && .venv/bin/pip install anthropic)
# and ANTHROPIC_API_KEY set.
import anthropic, pathlib, subprocess
client = anthropic.Anthropic()
ROOT = pathlib.Path.cwd().resolve()

# ---- The tools (slide 12) ----
def inside(path):                    # only files in this folder
    p = (ROOT / path).resolve()
    if not p.is_relative_to(ROOT): raise ValueError("outside the project")
    return p

def run_tests(a):                    # one fixed command, time limit
    r = subprocess.run(["npm", "test"], capture_output=True,
                       text=True, timeout=120)
    return f"exit code {r.returncode}\n" + (r.stdout + r.stderr)[-4000:]

def read_file(a):                    # only inside the project
    return inside(a["path"]).read_text()

def write_file(a):                   # asks you first
    if input(f"Write {a['path']}? [y/N] ") != "y":
        return "The user denied this."
    inside(a["path"]).write_text(a["content"])
    return "Written."

# ---- Plumbing (not on the slides) ----
FUNCS = {"run_tests": run_tests, "read_file": read_file, "write_file": write_file}
tools = [{"name": n, "description": d,
          "input_schema": {"type": "object", "required": keys,
                           "properties": {k: {"type": "string"} for k in keys}}}
         for n, d, keys in [("run_tests", "Run the test suite", []),
                            ("read_file", "Read a file", ["path"]),
                            ("write_file", "Replace a file", ["path", "content"])]]

def run(b):                          # run one tool call, never crash the loop
    try: return str(FUNCS[b.name](b.input))
    except Exception as e: return f"Error: {e}"

def text(r):
    return "".join(b.text for b in r.content if b.type == "text")

# ---- The loop (slide 13) ----
messages = [{"role": "user", "content": "Fix the failing tests."}]
for turn in range(10):                                # turn limit
    r = client.messages.create(model="claude-sonnet-5-5", max_tokens=8000,
                               tools=tools, messages=messages)
    messages.append({"role": "assistant", "content": r.content})
    if r.stop_reason != "tool_use":                   # no tool calls: done
        print(text(r)); break
    results = [{"type": "tool_result", "tool_use_id": b.id,
                "content": run(b)}                    # run each tool call
               for b in r.content if b.type == "tool_use"]
    messages.append({"role": "user", "content": results})   # feed results back
else:
    print("Stopped: turn limit reached.")
