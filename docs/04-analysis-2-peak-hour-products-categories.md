# 04 — Analysis 2: peak hour, products, categories (Day 3, Thu 10 Dec 2026)

**Dataset/tools:** as docs 01–02. Pivot first to derive the numbers, then
chart; show the full distribution before any top/bottom shortcut.
**Done when:** four charts with takeaways — peak hour by store, all
80 products, top 10 / bottom 10 products, revenue by category.

## Chart 1 — Peak hour by store

1. Hour column Q (P holds the Day 2 check values — see doc 02):
   Q1 `Hour`, Q2 `=HOUR(C2)`, filled down to Q149117.
2. Pivot: Hour → Rows, store_location → Columns, Revenue → Values (Sum).
   Source range must include column Q (`'in'!$A$1:$Q$149117`).
3. Clustered column chart from Hour + the three store columns, excluding
   Grand Total row/column.

**Expected:** 10:00 is the peak hour at all three stores, by revenue and
transactions (10:00 revenue: Astoria $24,426.12, Hell's Kitchen
$33,605.81, Lower Manhattan $30,641.46). The 08:00–10:00 block totals
$256,542.79 — 37% of all revenue. Astoria has no sales at 06:00 or 20:00;
it opens later and closes earlier.

**Takeaway:** "10:00 is the peak hour at every store, and the 08:00–10:00
rush makes 37% of all revenue. Astoria opens later and closes earlier."

## Chart 2 — All 80 products

Pivot: product_detail → Rows, Revenue → Values (Sum), sorted largest to
smallest; chart all 80 bars. Only about every third product name fits on
the axis — the bars are all there. Top product: Sustainably Grown Organic
Lg, $21,151.75. Bottom: Dark chocolate, $755.20 (while Dark chocolate Lg
is second at $21,006.00 — size matters).

## Chart 3 — Top 10 and bottom 10 products

Separate filtered pivot (top 10, then bottom 10), charted together.

| Top 10 | Revenue | Bottom 10 | Revenue |
|---|---:|---|---:|
| Sustainably Grown Organic Lg | $21,151.75 | Morning Sunrise Chai | $1,596.00 |
| Dark chocolate Lg | $21,006.00 | Serenity Green Tea | $1,470.75 |
| Latte Rg | $19,112.25 | English Breakfast | $1,440.95 |
| Cappuccino Lg | $17,641.75 | Peppermint | $1,369.35 |
| Morning Sunrise Chai Lg | $17,384.00 | Traditional Blend Chai | $1,369.35 |
| Latte | $17,257.50 | Lemon Grass | $1,360.40 |
| Jamaican Coffee River Lg | $16,481.25 | Guatemalan Sustainably Grown | $1,340.00 |
| Sustainably Grown Organic Rg | $16,233.75 | Spicy Eye Opener Chai | $1,335.90 |
| Cappuccino | $15,997.50 | Earl Grey | $1,270.90 |
| Brazilian Lg | $15,109.50 | Dark chocolate | $755.20 |
| **Top 10 total** | **$177,375.25 (25.4%)** | **Bottom 10 total** | **$13,308.80 (1.9%)** |

**Takeaway:** "The top 10 products make a quarter of all revenue; the
bottom 10 make under 2%."

## Chart 4 — Revenue by category

Pivot: product_category → Rows, Revenue → Values (Sum), clustered column.

| Category | Revenue | Share |
|---|---:|---:|
| Coffee | $269,952.45 | 38.6% |
| Tea | $196,405.95 | 28.1% |
| Bakery | $82,315.64 | 11.8% |
| Drinking Chocolate | $72,416.00 | 10.4% |
| Coffee beans | $40,085.25 | 5.7% |
| Branded | $13,607.00 | 1.9% |
| Loose Tea | $11,213.60 | 1.6% |
| Flavours | $8,408.80 | 1.2% |
| Packaged Chocolate | $4,407.64 | 0.6% |

**Takeaway:** "Coffee and tea together make two-thirds of all revenue
(66.7%)."

## Decision recorded

The full 80-product distribution is shown before the top/bottom cut,
because a top-5/bottom-5 shortcut hides the middle 70 products. Exact
percentages are shown, not rounded ones.

## What went wrong

- **Product pivot source range rejected:** typing `'in'!$A$1:$Q$149117`
  gave "Data source reference is not valid". Final fix: accept the
  auto-detected range.
- **The 80-product chart looked like 27 bars.** 27 was the number of
  x-axis labels shown, not bars. Chart widened; all 80 long names will
  never fit readably on one axis.
