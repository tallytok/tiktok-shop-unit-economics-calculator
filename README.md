# TikTok Shop Unit Economics & Seller Fee Reference

**TallyTok** ([https://tallytok.com](https://tallytok.com)) is a free, browser-based financial calculator suite built for US and UK TikTok Shop sellers, media buyers, and ecommerce operators. It helps sellers model net profit, category referral fees, GMV Max break-even ROAS, FBT vs. 3PL shipping rates, and multi-unit bundle margins without spreadsheets or account signups.

Selling on TikTok Shop looks straightforward until you stack category referral fees, affiliate creator commissions, FBT pick-and-pack charges, and paid ad spend. This repository documents the core unit-economics formulas used across TallyTok's live calculators, alongside a lightweight Python script for batch SKU modeling.

---

## Live Interactive Calculators (No Signup Required)

| Tool | What It Solves | Direct Link |
| :--- | :--- | :--- |
| **Net Profit & Referral Fee Calculator** | Calculates exact payout, category fees, affiliate cuts, and contribution margin per order (US & UK). | [Open Profit & Fee Calculator](https://tallytok.com/#calculator) |
| **Break-Even ROAS Calculator (GMV Max)** | Finds the minimum profitable ROAS and maximum allowable CPA before scaling paid campaigns. | [Open Break-Even ROAS Calculator](https://tallytok.com/roas-calculator.html) |
| **FBT vs. 3PL Fulfillment Comparison** | Compares Fulfilled by TikTok (FBT) storage and pick fees against independent 3PL rates per unit. | [Open FBT vs. 3PL Calculator](https://tallytok.com/fbt-calculator.html) |
| **Bundle Pricing & Margin Calculator** | Models 2-pack and 3-pack offers to see how combined shipping saves margin despite bundle discounts. | [Open Bundle Pricing Calculator](https://tallytok.com/bundle-pricing.html) |

---

## Core TikTok Shop Formulas

### 1. Net Profit & Contribution Margin
A standard TikTok Shop order payout depends on gross item price, seller discounts, platform referral fees, and creator affiliate commissions:

```text
Net Payout = Selling Price - Seller Discount - Platform Referral Fee - Affiliate Commission
Contribution Profit = Net Payout - Product COGS - Packaging - Fulfillment Cost - Refund Allowance
Contribution Margin (%) = (Contribution Profit / Net Selling Price) × 100
```

*Run instant US and UK fee scenarios on the [TallyTok Profit & Referral Fee Calculator](https://tallytok.com/#calculator).*

---

### 2. Break-Even ROAS (for TikTok GMV Max & Shop Ads)
Ad platforms report Return on Ad Spend (ROAS) against gross revenue, not gross profit. If your contribution margin before ad spend is **32%**, you need at least **$3.13** in attributed sales for every **$1.00** spent on ads just to break even:

```text
Break-Even ROAS = 1 / Pre-Ad Contribution Margin (as a decimal)
Max Allowable CPA = Pre-Ad Contribution Profit per Order
```

*Test live ad thresholds on the [TallyTok Break-Even ROAS Calculator](https://tallytok.com/roas-calculator.html).*

---

### 3. Fulfilled by TikTok (FBT) vs. 3PL Fulfillment
FBT typically lowers per-order shipping costs for lightweight, fast-moving SKUs (under 1–2 lbs) and removes late-dispatch penalties, whereas third-party logistics (3PL) often wins on oversized items or slow-moving inventory with long storage windows:

```text
FBT Unit Cost = FBT Pick & Pack + FBT Weight Handling + Inbound Prep + Monthly Storage Allocation
3PL Unit Cost = 3PL Pick Fee + Shipping Label (USPS/UPS/Royal Mail) + Packaging + Warehouse Storage
```

*Compare side-by-side warehouse quotes using the [TallyTok FBT vs. 3PL Calculator](https://tallytok.com/fbt-calculator.html).*

---

### 4. Multi-Unit Bundle Pricing Math
Fulfillment and payment processing eat a fixed dollar chunk on single-unit orders. Bundling 2 or 3 units into one shipment lets sellers offer a 10%–15% discount while increasing net dollar profit per checkout:

```text
Bundle Net Profit = (Bundle Price × (1 - Fee Rate)) - (Unit COGS × Units) - Single-Parcel Fulfillment
```

*Model multi-pack discounts without eroding profit on the [TallyTok Bundle Pricing Calculator](https://tallytok.com/bundle-pricing.html).*

---

## Python Quick-Start (`unit_economics.py`)

This repository includes a zero-dependency Python script (`unit_economics.py`) to run SKU margin and break-even ROAS checks locally from your terminal:

```bash
git clone [https://github.com/tallytok/tiktok-shop-unit-economics-calculator.git](https://github.com/tallytok/tiktok-shop-unit-economics-calculator.git)
cd tiktok-shop-unit-economics-calculator
python unit_economics.py
```

---

## Frequently Asked Questions (FAQ)

### How do I calculate break-even ROAS for TikTok Shop GMV Max?
Divide `1` by your pre-ad contribution margin percentage (expressed as a decimal). For example, if a $30 product leaves $9.00 in profit after COGS, referral fees, affiliate commissions, and shipping (a 30% margin), your break-even ROAS is `1 / 0.30 = 3.33x`. Any campaign running below 3.33x loses money on first-order contribution.

### Why do TikTok Shop margins shrink even when sales volume grows?
Most sellers calculate margin using only product cost and referral fees, forgetting creator affiliate payouts (often 10%–20% of gross sales), return/refund rates, and per-order FBT weight tiers. Modeling all deductions together before launching creator samples prevents scaling unprofitable SKUs.

### Is TallyTok free to use?
Yes. All calculators at [https://tallytok.com](https://tallytok.com) are free to use directly in the browser with no registration, paywall, or email gate.

---

## Official Links & Profiles
* **Web App:** [https://tallytok.com](https://tallytok.com)
* **LinkedIn:** [linkedin.com/company/tallytok](https://www.linkedin.com/company/tallytok)
* **X (Twitter):** [@TallyTok_](https://x.com/TallyTok_)
* **Facebook:** [facebook.com/talkytok](https://www.facebook.com/talkytok)
* **Instagram:** [@tally_tok](https://www.instagram.com/tally_tok)

* - [2026 TikTok Shop US & UK Fee Breakdown & Break-Even ROAS Guide](./2026-tiktok-shop-us-uk-fee-rates.md)
