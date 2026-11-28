import { test } from "node:test";
import assert from "node:assert/strict";
import { subtotal, applyDiscount, total } from "./cart.ts";

const items = [{ name: "book", price: 20, qty: 2 }, { name: "pen", price: 5, qty: 2 }];

test("subtotal adds price times quantity", () => assert.equal(subtotal(items), 50));
test("empty cart costs nothing", () => assert.equal(subtotal([]), 0));
test("no discount leaves the price alone", () => assert.equal(applyDiscount(50, 0), 50));
test("applies a 10% discount", () => assert.equal(applyDiscount(50, 10), 45));
test("total includes the discount", () => assert.equal(total(items, 20), 40));
