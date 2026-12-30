'use strict';
const assert = require('assert');
const core = require('./agent-core');
assert.strictEqual(core.priceFor('a4_bw', 1), 5);
assert.strictEqual(core.priceFor('a4_colour', 3), 30);
assert.strictEqual(core.priceFor('photo_4x6', 1), 30);
assert.throws(() => core.priceFor('a3', 1));
// thumbnail/full twin counts once; intentional resend counts again
const batch = [{ id: 'a' }, { id: 'b', twinOf: 'a' }, { id: 'c' }];
assert.strictEqual(core.batchSummary(batch).total, 2);
assert.strictEqual(core.batchSummary([{ id: 'a' }, { id: 'a2' }]).total, 2);
assert.strictEqual(core.LIMITS.perOrder, 20);
console.log('agent-core tests: all pass');
