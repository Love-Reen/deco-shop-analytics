import json
import random
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent  # read and write next to this script

random.seed(42)

# ── Product catalogue ──────────────────────────────────────────────────────────
products = [
    {"id": "P01", "name": "Balloon Arch Kit",         "category": "Balloons",      "cost": 18.00, "price": 45.00},
    {"id": "P02", "name": "Foil Number Balloons",     "category": "Balloons",      "cost":  4.50, "price": 12.00},
    {"id": "P03", "name": "LED Fairy Light String",   "category": "Lighting",      "cost":  8.00, "price": 22.00},
    {"id": "P04", "name": "Neon Sign Rental (custom)","category": "Lighting",      "cost": 25.00, "price": 80.00},
    {"id": "P05", "name": "Flower Wall Panel",        "category": "Florals",       "cost": 35.00, "price": 95.00},
    {"id": "P06", "name": "Centerpiece Arrangement",  "category": "Florals",       "cost": 22.00, "price": 60.00},
    {"id": "P07", "name": "Table Runner (satin)",     "category": "Linens",        "cost":  3.50, "price":  9.00},
    {"id": "P08", "name": "Chair Sash Set (10 pcs)",  "category": "Linens",        "cost":  6.00, "price": 15.00},
    {"id": "P09", "name": "Photo Booth Backdrop",     "category": "Backdrops",     "cost": 20.00, "price": 55.00},
    {"id": "P10", "name": "Sequin Backdrop Panel",    "category": "Backdrops",     "cost": 28.00, "price": 70.00},
    {"id": "P11", "name": "Candle Holder Set",        "category": "Accessories",   "cost":  5.00, "price": 14.00},
    {"id": "P12", "name": "Confetti Cannon",          "category": "Accessories",   "cost":  7.00, "price": 18.00},
    {"id": "P13", "name": "Marquee Letter Rental",    "category": "Signage",       "cost": 15.00, "price": 40.00},
    {"id": "P14", "name": "Welcome Sign Board",       "category": "Signage",       "cost": 10.00, "price": 28.00},
    {"id": "P15", "name": "Full Event Setup Service", "category": "Services",      "cost": 80.00, "price": 250.00},
]

# ── Seasonal demand multipliers (month 1–12) ──────────────────────────────────
# High season: Feb (Valentine), Jun (weddings), Oct (Halloween), Dec (Christmas)
seasonal = [0.75, 1.30, 0.80, 0.85, 0.95, 1.40, 0.90, 0.85, 1.00, 1.20, 1.10, 1.50]

months = [
    "January","February","March","April","May","June",
    "July","August","September","October","November","December"
]

# ── Fixed & variable overheads ────────────────────────────────────────────────
fixed_overhead   = 2_200   # rent, utilities, salaries (monthly)
variable_pct     = 0.06    # 6 % of revenue (packaging, delivery, misc)

# ── Base units sold per product per month (before seasonal adjustment) ────────
base_units = {
    "P01": 40, "P02": 80, "P03": 60, "P04": 15,
    "P05": 20, "P06": 35, "P07": 90, "P08": 70,
    "P09": 30, "P10": 25, "P11": 55, "P12": 45,
    "P13": 18, "P14": 40, "P15": 10,
}

# ── Generate monthly sales records ────────────────────────────────────────────
monthly_summary = []
all_sales       = []

for m_idx, month in enumerate(months):
    mult = seasonal[m_idx]
    month_revenue = 0
    month_cogs    = 0
    product_sales = []

    for p in products:
        pid   = p["id"]
        noise = random.uniform(0.85, 1.15)
        units = max(1, int(base_units[pid] * mult * noise))
        rev   = round(units * p["price"], 2)
        cogs  = round(units * p["cost"],  2)
        gp    = round(rev - cogs, 2)
        gp_pct= round((gp / rev) * 100, 1) if rev else 0

        product_sales.append({
            "product_id":   pid,
            "product_name": p["name"],
            "category":     p["category"],
            "units_sold":   units,
            "unit_price":   p["price"],
            "revenue":      rev,
            "cogs":         cogs,
            "gross_profit": gp,
            "gp_margin_pct":gp_pct,
        })
        month_revenue += rev
        month_cogs    += cogs

        all_sales.append({
            "month":        month,
            "month_num":    m_idx + 1,
            **product_sales[-1],
        })

    var_overhead  = round(month_revenue * variable_pct, 2)
    total_overhead= round(fixed_overhead + var_overhead, 2)
    gross_profit  = round(month_revenue - month_cogs, 2)
    net_profit    = round(gross_profit - total_overhead, 2)
    net_margin    = round((net_profit / month_revenue) * 100, 1) if month_revenue else 0

    # top 3 products by revenue
    top3 = sorted(product_sales, key=lambda x: x["revenue"], reverse=True)[:3]

    monthly_summary.append({
        "month":            month,
        "month_num":        m_idx + 1,
        "total_revenue":    round(month_revenue, 2),
        "total_cogs":       round(month_cogs, 2),
        "gross_profit":     gross_profit,
        "fixed_overhead":   fixed_overhead,
        "variable_overhead":var_overhead,
        "total_overhead":   total_overhead,
        "net_profit":       net_profit,
        "net_margin_pct":   net_margin,
        "is_profitable":    net_profit >= 0,
        "top_products":     [{"name": t["product_name"], "revenue": t["revenue"], "units": t["units_sold"]} for t in top3],
        "product_sales":    product_sales,
    })

# ── Annual summary ────────────────────────────────────────────────────────────
annual_revenue  = round(sum(m["total_revenue"]  for m in monthly_summary), 2)
annual_cogs     = round(sum(m["total_cogs"]     for m in monthly_summary), 2)
annual_gross    = round(sum(m["gross_profit"]   for m in monthly_summary), 2)
annual_overhead = round(sum(m["total_overhead"] for m in monthly_summary), 2)
annual_net      = round(sum(m["net_profit"]     for m in monthly_summary), 2)

# ── Product annual totals ─────────────────────────────────────────────────────
from collections import defaultdict
prod_totals = defaultdict(lambda: {"units": 0, "revenue": 0, "cogs": 0, "gross_profit": 0})
for row in all_sales:
    pid = row["product_id"]
    prod_totals[pid]["name"]     = row["product_name"]
    prod_totals[pid]["category"] = row["category"]
    prod_totals[pid]["units"]   += row["units_sold"]
    prod_totals[pid]["revenue"] += row["revenue"]
    prod_totals[pid]["cogs"]    += row["cogs"]
    prod_totals[pid]["gross_profit"] += row["gross_profit"]

product_annual = sorted(
    [{"product_id": k, **v,
      "gp_margin_pct": round((v["gross_profit"]/v["revenue"])*100,1) if v["revenue"] else 0}
     for k, v in prod_totals.items()],
    key=lambda x: x["revenue"], reverse=True
)

# ── Category annual totals ────────────────────────────────────────────────────
cat_totals = defaultdict(lambda: {"revenue": 0, "units": 0, "gross_profit": 0})
for row in all_sales:
    cat = row["category"]
    cat_totals[cat]["revenue"]      += row["revenue"]
    cat_totals[cat]["units"]        += row["units_sold"]
    cat_totals[cat]["gross_profit"] += row["gross_profit"]

category_annual = sorted(
    [{"category": k, **v,
      "gp_margin_pct": round((v["gross_profit"]/v["revenue"])*100,1) if v["revenue"] else 0}
     for k, v in cat_totals.items()],
    key=lambda x: x["revenue"], reverse=True
)

# ── Final data object ─────────────────────────────────────────────────────────
data = {
    "shop_name":       "Bloom & Glam Events Decor",
    "year":            2025,
    "products":        products,
    "monthly_summary": monthly_summary,
    "product_annual":  product_annual,
    "category_annual": category_annual,
    "annual": {
        "revenue":        annual_revenue,
        "cogs":           annual_cogs,
        "gross_profit":   annual_gross,
        "total_overhead": annual_overhead,
        "net_profit":     annual_net,
        "net_margin_pct": round((annual_net / annual_revenue) * 100, 1),
    },
}

with open(HERE / "shop_data.json", "w") as f:
    json.dump(data, f, indent=2)

print("Data generated successfully!")
print(f"Annual Revenue : ${annual_revenue:,.2f}")
print(f"Annual Net P&L : ${annual_net:,.2f}")
print(f"Net Margin     : {round((annual_net/annual_revenue)*100,1)}%")
