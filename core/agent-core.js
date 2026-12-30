// Shared core for Rajesh Agent (Windows / Linux / Android).
// One copy of the shop rules every platform must agree on.
// Platform code (printer, tray, Android UI) stays in apps/<platform>/.
'use strict';

const CORE_VERSION = '1.0.0';

// Print prices (INR). A4 B&W Rs5, A4 colour Rs10 - one line on the site.
const PRICES = { a4_bw: 5, a4_colour: 10, photo_4x6: 30, a4_photo: 50 };

function priceFor(kind, copies) {
  const unit = PRICES[kind];
  if (unit === undefined) throw new Error('unknown print kind: ' + kind);
  const n = Math.max(1, Math.floor(copies || 1));
  return unit * n;
}

// WhatsApp sends a thumbnail + full-size twin for one photo: count once.
// An intentional resend (different message id) is a NEW print - never dedupe it.
function dedupeBatch(files) {
  const seen = new Set();
  const out = [];
  for (const f of files || []) {
    const twinKey = f.twinOf ? 'twin:' + f.twinOf : null;
    if (twinKey && seen.has(twinKey)) continue;
    if (f.id) seen.add('twin:' + f.id);
    out.push(f);
  }
  return out;
}

// Whole batch, ONE total-count message, then options.
function batchSummary(files) {
  const items = dedupeBatch(files);
  return { total: items.length, items };
}

const LIMITS = { perCustomerPerHour: 200, perOrder: 20, reprintWindowMin: 60, joinWindowMin: 10 };

module.exports = { CORE_VERSION, PRICES, priceFor, dedupeBatch, batchSummary, LIMITS };
