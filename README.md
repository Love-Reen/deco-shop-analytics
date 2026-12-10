# 🌸 Bloom & Glam Events Decor: Business Analytics Dashboard

An interactive, single-page dashboard for a small events-decoration shop. It tracks monthly revenue, gross and net profit, overheads and the performance of the shop's 15 products across 2025. The page is built with Python, HTML and Chart.js. The data is **simulated** by a seeded Python script, so the whole project is reproducible.

![Dashboard overview](images/dashboard_overview.png)

## What it shows

| Section | Purpose |
|---|---|
| **KPI cards** | Annual revenue, gross profit, net profit, overhead, best and weakest month, #1 product and #1 category |
| **Monthly trend** | Revenue, gross profit and net profit, January to December |
| **Monthly net profit** | Net profit per month (green = profit, red = loss) |
| **Product and category performance** | Revenue and gross profit per product, revenue share by category, gross margin % and units sold |
| **Monthly drill-down** | Pick a month to see that month's product revenue and a top-products table |
| **P&L summary and leaderboard** | Full monthly P&L table and all products ranked by revenue |

![Product and category performance](images/dashboard_products.png)

## Headline results (simulated FY 2025)

- **Revenue $251.7K**, gross profit $159.3K (63.3% margin) and **net profit $117.8K (46.8%)** after $41.5K of overhead.
- **Seasonality:** December ($29.8K), June ($27.7K) and February ($26.2K) are peak months, matching the Christmas, wedding and Valentine's seasons built into the simulation. January is the weakest month.
- **Products:** *Full Event Setup Service* earns the most revenue ($28.8K) and has one of the best margins (68%), despite selling only 115 times. *Table Runners* sell the most units (1,122) but rank 12th by revenue.
- **Categories:** Florals lead with 19.4% of revenue.

**Caveat:** the simulation applies a fixed cost and price per product and no returns or discounts, so margins are higher and steadier than a real shop's would be. No month makes a loss.

![Monthly drill-down](images/dashboard_monthly_drilldown.png)

## Metrics

| Metric | Calculation |
|---|---|
| Gross profit | Revenue − cost of goods sold |
| Overhead | $2,200 fixed per month + 6% of revenue (packaging, delivery and miscellaneous) |
| Net profit | Gross profit − overhead |
| GP margin % | Gross profit ÷ revenue × 100 |
| Net margin % | Net profit ÷ revenue × 100 |

## How the data is made

`generate_data.py` simulates a year of sales with `random.seed(42)`:
- 15 products in 8 categories, each with a fixed unit cost and price
- a base monthly demand per product, multiplied by a seasonal factor (for example 1.5× in December and 0.75× in January) and ±15% random noise
- fixed and variable overheads as above

It writes `shop_data.json`. Then `build_html.py` injects that JSON into the dashboard template and writes `index.html`.

## Run it

```bash
python generate_data.py   # writes shop_data.json (no third-party packages needed)
python build_html.py      # writes index.html
```

Open `index.html` in a browser. Chart.js loads from a CDN, so you need an internet connection.

**Live version:** in the repository's **Settings → Pages**, publish the `main` branch from `/ (root)`. The dashboard will then be at `https://love-reen.github.io/deco-shop-analytics/`.

## Files

```
├── generate_data.py   # simulates the year's sales (seed 42)
├── build_html.py      # builds index.html from shop_data.json
├── shop_data.json     # generated data: products, monthly P&L, product and category totals
├── index.html         # the dashboard
└── images/            # screenshots used in this README
```

**Tech:** Python 3 (standard library only), HTML, CSS, JavaScript and Chart.js 4 with the datalabels plugin.

## Author

**Doreen Wathimu Gitari**, Data Analyst · [GitHub](https://github.com/Love-Reen)
