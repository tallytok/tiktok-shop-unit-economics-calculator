"""
TallyTok - TikTok Shop Unit Economics & Break-Even ROAS Helper
Live web calculators: https://tallytok.com
"""


def analyze_tiktok_sku(
    selling_price: float,
    cogs: float,
    fulfillment_cost: float,
    referral_fee_pct: float = 0.06,
    affiliate_pct: float = 0.10,
    refund_rate_pct: float = 0.03,
) -> dict:
    referral_fee = selling_price * referral_fee_pct
    affiliate_fee = selling_price * affiliate_pct
    refund_allowance = selling_price * refund_rate_pct

    net_payout = selling_price - referral_fee - affiliate_fee
    pre_ad_profit = net_payout - cogs - fulfillment_cost - refund_allowance
    pre_ad_margin = (pre_ad_profit / selling_price) if selling_price > 0 else 0.0
    break_even_roas = (1 / pre_ad_margin) if pre_ad_margin > 0 else float("inf")

    return {
        "selling_price": round(selling_price, 2),
        "net_payout": round(net_payout, 2),
        "pre_ad_profit": round(pre_ad_profit, 2),
        "pre_ad_margin_pct": round(pre_ad_margin * 100, 2),
        "break_even_roas": round(break_even_roas, 2),
        "max_cpa": round(max(pre_ad_profit, 0), 2),
    }


if __name__ == "__main__":
    sample_sku = analyze_tiktok_sku(
        selling_price=34.99,
        cogs=8.50,
        fulfillment_cost=4.25,
        referral_fee_pct=0.06,
        affiliate_pct=0.12,
        refund_rate_pct=0.03,
    )
    print("TallyTok Sample SKU Breakdown:", sample_sku)
