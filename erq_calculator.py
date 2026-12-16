"""
ERQ (Exporters' Retention Quota) & BDT Encashment Treasury Calculator
Aligned with Bangladesh Bank FEPD-1 Circular No. 26 (July 30, 2026)
"""

def calculate_erq_split(monthly_bdt_crore: float, usd_bdt_rate: float = 120.0, erq_cap_pct: float = 0.50) -> dict:
    total_bdt = monthly_bdt_crore * 10_000_000
    gross_usd = total_bdt / usd_bdt_rate
    retained_usd = gross_usd * erq_cap_pct
    encashed_usd = gross_usd - retained_usd
    encashed_bdt = encashed_usd * usd_bdt_rate

    return {
        "monthly_bdt_crore": monthly_bdt_crore,
        "usd_bdt_rate": usd_bdt_rate,
        "erq_cap_pct": erq_cap_pct * 100,
        "gross_usd_inflow": round(gross_usd, 2),
        "retained_erq_usd": round(retained_usd, 2),
        "encashed_usd": round(encashed_usd, 2),
        "encashed_bdt_crore": round(encashed_bdt / 10_000_000, 2),
    }


if __name__ == "__main__":
    print("BRAC Bank AD Treasury & ERQ Split Model (Software/ICT 50% Retention Cap)\n")
    for tier in [10, 50, 100]:
        res = calculate_erq_split(monthly_bdt_crore=tier, usd_bdt_rate=120.0, erq_cap_pct=0.50)
        print(
            f"Tier BDT {res['monthly_bdt_crore']:>3} Cr | "
            f"Gross USD: ${res['gross_usd_inflow']:>12,.2f} | "
            f"50% ERQ USD: ${res['retained_erq_usd']:>11,.2f} | "
            f"Encashed BDT: {res['encashed_bdt_crore']:>5} Cr"
        )
