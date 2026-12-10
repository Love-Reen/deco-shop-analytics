import json, os
from pathlib import Path

HERE = Path(__file__).resolve().parent  # read and write next to this script

with open(HERE / "shop_data.json") as f:
    data = json.load(f)

data_js = json.dumps(data)

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1.0"/>
<title>Bloom &amp; Glam Events Decor — Business Analytics 2025</title>
<script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.2/dist/chart.umd.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/chartjs-plugin-datalabels@2.2.0/dist/chartjs-plugin-datalabels.min.js"></script>
<style>
  :root{{
    --bg:#0f1117;--surface:#1a1d27;--card:#22263a;--accent:#c084fc;
    --accent2:#f472b6;--accent3:#38bdf8;--green:#4ade80;--red:#f87171;
    --text:#e2e8f0;--muted:#94a3b8;--border:#2d3148;
    --grad:linear-gradient(135deg,#c084fc 0%,#f472b6 50%,#38bdf8 100%);
  }}
  *{{box-sizing:border-box;margin:0;padding:0}}
  body{{background:var(--bg);color:var(--text);font-family:'Segoe UI',system-ui,sans-serif;min-height:100vh}}

  /* ── HEADER ── */
  header{{
    background:var(--surface);border-bottom:1px solid var(--border);
    padding:24px 32px;display:flex;align-items:center;justify-content:space-between;
    position:sticky;top:0;z-index:100;backdrop-filter:blur(8px);
  }}
  .logo{{display:flex;align-items:center;gap:12px}}
  .logo-icon{{width:44px;height:44px;border-radius:12px;
    background:var(--grad);display:flex;align-items:center;justify-content:center;
    font-size:22px}}
  .logo-text h1{{font-size:1.25rem;font-weight:700;background:var(--grad);
    -webkit-background-clip:text;-webkit-text-fill-color:transparent}}
  .logo-text p{{font-size:.75rem;color:var(--muted);margin-top:2px}}
  .year-badge{{background:var(--card);border:1px solid var(--border);
    padding:6px 16px;border-radius:20px;font-size:.85rem;color:var(--accent)}}

  /* ── LAYOUT ── */
  main{{max-width:1400px;margin:0 auto;padding:32px 24px}}
  section{{margin-bottom:48px}}
  h2{{font-size:1.15rem;font-weight:600;margin-bottom:20px;
    display:flex;align-items:center;gap:8px;color:var(--text)}}
  h2 span.dot{{width:8px;height:8px;border-radius:50%;background:var(--grad);display:inline-block}}

  /* ── KPI CARDS ── */
  .kpi-grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:16px}}
  .kpi-card{{
    background:var(--card);border:1px solid var(--border);border-radius:16px;
    padding:20px 22px;position:relative;overflow:hidden;transition:transform .2s;
  }}
  .kpi-card:hover{{transform:translateY(-3px)}}
  .kpi-card::before{{
    content:'';position:absolute;top:0;left:0;right:0;height:3px;
    background:var(--grad);
  }}
  .kpi-label{{font-size:.75rem;color:var(--muted);text-transform:uppercase;letter-spacing:.06em}}
  .kpi-value{{font-size:1.7rem;font-weight:700;margin:6px 0 4px;}}
  .kpi-sub{{font-size:.78rem;color:var(--muted)}}
  .kpi-green{{color:var(--green)}}
  .kpi-red{{color:var(--red)}}
  .kpi-purple{{color:var(--accent)}}
  .kpi-blue{{color:var(--accent3)}}
  .kpi-pink{{color:var(--accent2)}}

  /* ── CHART CARDS ── */
  .chart-grid-2{{display:grid;grid-template-columns:1fr 1fr;gap:20px}}
  .chart-grid-3{{display:grid;grid-template-columns:2fr 1fr;gap:20px}}
  @media(max-width:900px){{
    .chart-grid-2,.chart-grid-3{{grid-template-columns:1fr}}
  }}
  .chart-card{{
    background:var(--card);border:1px solid var(--border);border-radius:16px;
    padding:24px;
  }}
  .chart-card h3{{font-size:.9rem;font-weight:600;color:var(--muted);
    text-transform:uppercase;letter-spacing:.06em;margin-bottom:18px}}
  .chart-wrap{{position:relative;height:300px}}
  .chart-wrap-tall{{position:relative;height:360px}}
  .chart-wrap-sm{{position:relative;height:240px}}

  /* ── TABLE ── */
  .table-card{{
    background:var(--card);border:1px solid var(--border);border-radius:16px;
    padding:24px;overflow-x:auto;
  }}
  .table-card h3{{font-size:.9rem;font-weight:600;color:var(--muted);
    text-transform:uppercase;letter-spacing:.06em;margin-bottom:18px}}
  table{{width:100%;border-collapse:collapse;font-size:.85rem}}
  th{{text-align:left;padding:10px 14px;color:var(--muted);
    border-bottom:1px solid var(--border);font-weight:500;white-space:nowrap}}
  td{{padding:10px 14px;border-bottom:1px solid var(--border);white-space:nowrap}}
  tr:last-child td{{border-bottom:none}}
  tr:hover td{{background:rgba(255,255,255,.03)}}
  .badge{{display:inline-block;padding:3px 10px;border-radius:20px;font-size:.72rem;font-weight:600}}
  .badge-green{{background:rgba(74,222,128,.15);color:var(--green)}}
  .badge-red{{background:rgba(248,113,113,.15);color:var(--red)}}
  .badge-purple{{background:rgba(192,132,252,.15);color:var(--accent)}}
  .rank-1{{color:#fbbf24;font-weight:700}}
  .rank-2{{color:#94a3b8;font-weight:600}}
  .rank-3{{color:#b45309;font-weight:600}}

  /* ── MONTH SELECTOR ── */
  .month-nav{{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:20px}}
  .month-btn{{
    background:var(--surface);border:1px solid var(--border);
    color:var(--muted);padding:6px 14px;border-radius:20px;
    cursor:pointer;font-size:.8rem;transition:all .2s;
  }}
  .month-btn:hover,.month-btn.active{{
    background:var(--accent);border-color:var(--accent);color:#fff;
  }}

  /* ── PROGRESS BARS ── */
  .prog-row{{display:flex;align-items:center;gap:12px;margin-bottom:12px}}
  .prog-label{{font-size:.8rem;color:var(--text);width:180px;flex-shrink:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
  .prog-bar-bg{{flex:1;height:8px;background:var(--surface);border-radius:4px;overflow:hidden}}
  .prog-bar{{height:100%;border-radius:4px;background:var(--grad);transition:width .6s ease}}
  .prog-val{{font-size:.8rem;color:var(--muted);width:80px;text-align:right;flex-shrink:0}}

  /* ── FOOTER ── */
  footer{{text-align:center;padding:32px;color:var(--muted);font-size:.8rem;
    border-top:1px solid var(--border);margin-top:32px}}

  /* ── TOOLTIP OVERRIDE ── */
  .chartjs-tooltip{{pointer-events:none}}

  /* ── PROFIT/LOSS INDICATOR ── */
  .pl-indicator{{display:flex;align-items:center;gap:6px;font-size:.8rem}}
  .pl-dot{{width:10px;height:10px;border-radius:50%;flex-shrink:0}}
</style>
</head>
<body>

<header>
  <div class="logo">
    <div class="logo-icon">🌸</div>
    <div class="logo-text">
      <h1>Bloom &amp; Glam Events Decor</h1>
      <p>Business Analytics Dashboard</p>
    </div>
  </div>
  <div class="year-badge">FY 2025</div>
</header>

<main>

<!-- ══ KPI STRIP ══════════════════════════════════════════════════════════ -->
<section>
  <h2><span class="dot"></span> Annual Performance at a Glance</h2>
  <div class="kpi-grid" id="kpi-grid"></div>
</section>

<!-- ══ REVENUE & PROFIT TREND ════════════════════════════════════════════ -->
<section>
  <h2><span class="dot"></span> Monthly Revenue, Gross Profit &amp; Net Profit</h2>
  <div class="chart-card">
    <h3>Revenue vs Profit Trend (Jan – Dec 2025)</h3>
    <div class="chart-wrap-tall"><canvas id="trendChart"></canvas></div>
  </div>
</section>

<!-- ══ PROFIT / LOSS BAR ═════════════════════════════════════════════════ -->
<section>
  <h2><span class="dot"></span> Monthly Net Profit / Loss</h2>
  <div class="chart-card">
    <h3>Net Profit by Month — Green = Profit, Red = Loss</h3>
    <div class="chart-wrap"><canvas id="plChart"></canvas></div>
  </div>
</section>

<!-- ══ PRODUCT & CATEGORY ════════════════════════════════════════════════ -->
<section>
  <h2><span class="dot"></span> Product &amp; Category Performance</h2>
  <div class="chart-grid-3">
    <div class="chart-card">
      <h3>Top Products by Annual Revenue</h3>
      <div class="chart-wrap-tall"><canvas id="productBarChart"></canvas></div>
    </div>
    <div class="chart-card">
      <h3>Revenue by Category</h3>
      <div class="chart-wrap-tall"><canvas id="catDoughnut"></canvas></div>
    </div>
  </div>
</section>

<!-- ══ MARGIN ANALYSIS ═══════════════════════════════════════════════════ -->
<section>
  <h2><span class="dot"></span> Gross Profit Margin by Product</h2>
  <div class="chart-card">
    <h3>GP Margin % — Higher is Better</h3>
    <div id="margin-bars"></div>
  </div>
</section>

<!-- ══ UNITS SOLD ════════════════════════════════════════════════════════ -->
<section>
  <h2><span class="dot"></span> Units Sold — Annual Ranking</h2>
  <div class="chart-card">
    <h3>Total Units Sold per Product (Full Year)</h3>
    <div class="chart-wrap"><canvas id="unitsChart"></canvas></div>
  </div>
</section>

<!-- ══ MONTHLY DRILL-DOWN ════════════════════════════════════════════════ -->
<section>
  <h2><span class="dot"></span> Monthly Drill-Down</h2>
  <div class="month-nav" id="month-nav"></div>
  <div class="chart-grid-2">
    <div class="chart-card">
      <h3 id="drill-title">Select a month above</h3>
      <div class="chart-wrap"><canvas id="drillChart"></canvas></div>
    </div>
    <div class="table-card">
      <h3>Top Products This Month</h3>
      <table id="drill-table">
        <thead><tr><th>#</th><th>Product</th><th>Units</th><th>Revenue</th><th>GP</th><th>Margin</th></tr></thead>
        <tbody id="drill-tbody"></tbody>
      </table>
    </div>
  </div>
</section>

<!-- ══ FULL MONTHLY SUMMARY TABLE ═══════════════════════════════════════ -->
<section>
  <h2><span class="dot"></span> Full Monthly P&amp;L Summary</h2>
  <div class="table-card">
    <h3>January – December 2025</h3>
    <table id="pl-table">
      <thead>
        <tr>
          <th>Month</th><th>Revenue</th><th>COGS</th><th>Gross Profit</th>
          <th>Overhead</th><th>Net Profit</th><th>Net Margin</th><th>Status</th>
        </tr>
      </thead>
      <tbody id="pl-tbody"></tbody>
    </table>
  </div>
</section>

<!-- ══ PRODUCT ANNUAL TABLE ══════════════════════════════════════════════ -->
<section>
  <h2><span class="dot"></span> Product Annual Leaderboard</h2>
  <div class="table-card">
    <h3>All Products Ranked by Revenue</h3>
    <table>
      <thead>
        <tr><th>Rank</th><th>Product</th><th>Category</th><th>Units</th>
            <th>Revenue</th><th>COGS</th><th>Gross Profit</th><th>GP Margin</th></tr>
      </thead>
      <tbody id="prod-tbody"></tbody>
    </table>
  </div>
</section>

</main>

<footer>
  &copy; 2025 Bloom &amp; Glam Events Decor &nbsp;|&nbsp; Analytics Dashboard &nbsp;|&nbsp;
  Data period: January – December 2025
</footer>

<script>
// ═══════════════════════════════════════════════════════════════════════════
// DATA
// ═══════════════════════════════════════════════════════════════════════════
const DATA = {data_js};
const MS   = DATA.monthly_summary;
const PA   = DATA.product_annual;
const CA   = DATA.category_annual;
const ANN  = DATA.annual;

Chart.register(ChartDataLabels);

// ── helpers ────────────────────────────────────────────────────────────────
const fmt  = v => '$' + v.toLocaleString('en-US',{{minimumFractionDigits:0,maximumFractionDigits:0}});
const fmtD = v => '$' + v.toLocaleString('en-US',{{minimumFractionDigits:2,maximumFractionDigits:2}});
const pct  = v => v.toFixed(1) + '%';

const COLORS = [
  '#c084fc','#f472b6','#38bdf8','#4ade80','#fb923c',
  '#facc15','#a78bfa','#34d399','#f87171','#60a5fa',
  '#e879f9','#2dd4bf','#fbbf24','#818cf8','#86efac'
];

// ═══════════════════════════════════════════════════════════════════════════
// KPI CARDS
// ═══════════════════════════════════════════════════════════════════════════
const kpis = [
  {{label:'Annual Revenue',   value:fmt(ANN.revenue),       sub:'Total sales 2025',          cls:'kpi-blue'}},
  {{label:'Gross Profit',     value:fmt(ANN.gross_profit),  sub:`GP Margin ${{pct(ANN.gross_profit/ANN.revenue*100)}}`, cls:'kpi-green'}},
  {{label:'Net Profit',       value:fmt(ANN.net_profit),    sub:`Net Margin ${{pct(ANN.net_margin_pct)}}`, cls:'kpi-purple'}},
  {{label:'Total Overhead',   value:fmt(ANN.total_overhead),sub:'Fixed + Variable',           cls:'kpi-pink'}},
  {{label:'Best Month',       value:'December',             sub:fmt(MS[11].net_profit)+' net', cls:'kpi-green'}},
  {{label:'Weakest Month',    value:'January',              sub:fmt(MS[0].net_profit)+' net',  cls:'kpi-red'}},
  {{label:'#1 Product',       value:'Full Event Setup',     sub:fmt(PA[0].revenue)+' revenue', cls:'kpi-purple'}},
  {{label:'#1 Category',      value:CA[0].category,         sub:fmt(CA[0].revenue)+' revenue', cls:'kpi-blue'}},
];
const grid = document.getElementById('kpi-grid');
kpis.forEach(k=>{{
  grid.innerHTML += `
  <div class="kpi-card">
    <div class="kpi-label">${{k.label}}</div>
    <div class="kpi-value ${{k.cls}}">${{k.value}}</div>
    <div class="kpi-sub">${{k.sub}}</div>
  </div>`;
}});

// ═══════════════════════════════════════════════════════════════════════════
// TREND CHART
// ═══════════════════════════════════════════════════════════════════════════
new Chart(document.getElementById('trendChart'),{{
  type:'line',
  data:{{
    labels: MS.map(m=>m.month.slice(0,3)),
    datasets:[
      {{label:'Revenue',      data:MS.map(m=>m.total_revenue),
        borderColor:'#38bdf8',backgroundColor:'rgba(56,189,248,.08)',
        tension:.4,fill:true,pointRadius:5,pointHoverRadius:7,borderWidth:2}},
      {{label:'Gross Profit', data:MS.map(m=>m.gross_profit),
        borderColor:'#4ade80',backgroundColor:'rgba(74,222,128,.06)',
        tension:.4,fill:true,pointRadius:5,pointHoverRadius:7,borderWidth:2}},
      {{label:'Net Profit',   data:MS.map(m=>m.net_profit),
        borderColor:'#c084fc',backgroundColor:'rgba(192,132,252,.06)',
        tension:.4,fill:true,pointRadius:5,pointHoverRadius:7,borderWidth:2}},
    ]
  }},
  options:{{
    responsive:true,maintainAspectRatio:false,
    plugins:{{
      legend:{{labels:{{color:'#94a3b8',font:{{size:12}}}}}},
      datalabels:{{display:false}},
      tooltip:{{
        backgroundColor:'#1a1d27',borderColor:'#2d3148',borderWidth:1,
        callbacks:{{label:ctx=>` ${{ctx.dataset.label}}: ${{fmt(ctx.parsed.y)}}`}}
      }}
    }},
    scales:{{
      x:{{grid:{{color:'#2d3148'}},ticks:{{color:'#94a3b8'}}}},
      y:{{grid:{{color:'#2d3148'}},ticks:{{color:'#94a3b8',callback:v=>fmt(v)}}}}
    }}
  }}
}});

// ═══════════════════════════════════════════════════════════════════════════
// P/L BAR CHART
// ═══════════════════════════════════════════════════════════════════════════
new Chart(document.getElementById('plChart'),{{
  type:'bar',
  data:{{
    labels: MS.map(m=>m.month.slice(0,3)),
    datasets:[{{
      label:'Net Profit / Loss',
      data: MS.map(m=>m.net_profit),
      backgroundColor: MS.map(m=>m.net_profit>=0?'rgba(74,222,128,.75)':'rgba(248,113,113,.75)'),
      borderColor:     MS.map(m=>m.net_profit>=0?'#4ade80':'#f87171'),
      borderWidth:1.5,borderRadius:6,
    }}]
  }},
  options:{{
    responsive:true,maintainAspectRatio:false,
    plugins:{{
      legend:{{display:false}},
      datalabels:{{
        color:ctx=>ctx.dataset.data[ctx.dataIndex]>=0?'#4ade80':'#f87171',
        anchor:'end',align:'top',font:{{size:10,weight:'600'}},
        formatter:v=>fmt(v)
      }},
      tooltip:{{
        backgroundColor:'#1a1d27',borderColor:'#2d3148',borderWidth:1,
        callbacks:{{label:ctx=>` Net P&L: ${{fmt(ctx.parsed.y)}}`}}
      }}
    }},
    scales:{{
      x:{{grid:{{color:'#2d3148'}},ticks:{{color:'#94a3b8'}}}},
      y:{{grid:{{color:'#2d3148'}},ticks:{{color:'#94a3b8',callback:v=>fmt(v)}}}}
    }}
  }}
}});

// ═══════════════════════════════════════════════════════════════════════════
// PRODUCT BAR
// ═══════════════════════════════════════════════════════════════════════════
new Chart(document.getElementById('productBarChart'),{{
  type:'bar',
  data:{{
    labels: PA.map(p=>p.name.length>22?p.name.slice(0,22)+'…':p.name),
    datasets:[
      {{label:'Revenue',      data:PA.map(p=>p.revenue),
        backgroundColor:'rgba(56,189,248,.7)',borderRadius:4}},
      {{label:'Gross Profit', data:PA.map(p=>p.gross_profit),
        backgroundColor:'rgba(74,222,128,.7)',borderRadius:4}},
    ]
  }},
  options:{{
    indexAxis:'y',responsive:true,maintainAspectRatio:false,
    plugins:{{
      legend:{{labels:{{color:'#94a3b8',font:{{size:11}}}}}},
      datalabels:{{display:false}},
      tooltip:{{
        backgroundColor:'#1a1d27',borderColor:'#2d3148',borderWidth:1,
        callbacks:{{label:ctx=>` ${{ctx.dataset.label}}: ${{fmt(ctx.parsed.x)}}`}}
      }}
    }},
    scales:{{
      x:{{grid:{{color:'#2d3148'}},ticks:{{color:'#94a3b8',callback:v=>fmt(v)}}}},
      y:{{grid:{{color:'#2d3148'}},ticks:{{color:'#94a3b8',font:{{size:11}}}}}}
    }}
  }}
}});

// ═══════════════════════════════════════════════════════════════════════════
// CATEGORY DOUGHNUT
// ═══════════════════════════════════════════════════════════════════════════
new Chart(document.getElementById('catDoughnut'),{{
  type:'doughnut',
  data:{{
    labels: CA.map(c=>c.category),
    datasets:[{{
      data: CA.map(c=>c.revenue),
      backgroundColor: COLORS.slice(0,CA.length),
      borderColor:'#0f1117',borderWidth:3,hoverOffset:8,
    }}]
  }},
  options:{{
    responsive:true,maintainAspectRatio:false,cutout:'62%',
    plugins:{{
      legend:{{position:'bottom',labels:{{color:'#94a3b8',font:{{size:11}},padding:12}}}},
      datalabels:{{
        color:'#fff',font:{{size:10,weight:'700'}},
        formatter:(v,ctx)=>{{
          const total = ctx.dataset.data.reduce((a,b)=>a+b,0);
          return (v/total*100).toFixed(1)+'%';
        }}
      }},
      tooltip:{{
        backgroundColor:'#1a1d27',borderColor:'#2d3148',borderWidth:1,
        callbacks:{{label:ctx=>` ${{ctx.label}}: ${{fmt(ctx.parsed)}}`}}
      }}
    }}
  }}
}});

// ═══════════════════════════════════════════════════════════════════════════
// MARGIN PROGRESS BARS
// ═══════════════════════════════════════════════════════════════════════════
const maxMargin = Math.max(...PA.map(p=>p.gp_margin_pct));
const marginDiv = document.getElementById('margin-bars');
PA.forEach((p,i)=>{{
  const w = (p.gp_margin_pct/maxMargin*100).toFixed(1);
  marginDiv.innerHTML += `
  <div class="prog-row">
    <div class="prog-label" title="${{p.name}}">${{p.name}}</div>
    <div class="prog-bar-bg"><div class="prog-bar" style="width:${{w}}%;background:${{COLORS[i%COLORS.length]}}"></div></div>
    <div class="prog-val">${{pct(p.gp_margin_pct)}}</div>
  </div>`;
}});

// ═══════════════════════════════════════════════════════════════════════════
// UNITS SOLD CHART
// ═══════════════════════════════════════════════════════════════════════════
const unitsSorted = [...PA].sort((a,b)=>b.units-a.units);
new Chart(document.getElementById('unitsChart'),{{
  type:'bar',
  data:{{
    labels: unitsSorted.map(p=>p.name.length>20?p.name.slice(0,20)+'…':p.name),
    datasets:[{{
      label:'Units Sold',
      data: unitsSorted.map(p=>p.units),
      backgroundColor: unitsSorted.map((_,i)=>COLORS[i%COLORS.length]),
      borderRadius:6,
    }}]
  }},
  options:{{
    responsive:true,maintainAspectRatio:false,
    plugins:{{
      legend:{{display:false}},
      datalabels:{{
        color:'#fff',anchor:'end',align:'top',font:{{size:10,weight:'600'}},
        formatter:v=>v.toLocaleString()
      }},
      tooltip:{{
        backgroundColor:'#1a1d27',borderColor:'#2d3148',borderWidth:1,
        callbacks:{{label:ctx=>` Units: ${{ctx.parsed.y.toLocaleString()}}`}}
      }}
    }},
    scales:{{
      x:{{grid:{{color:'#2d3148'}},ticks:{{color:'#94a3b8',font:{{size:10}},maxRotation:30}}}},
      y:{{grid:{{color:'#2d3148'}},ticks:{{color:'#94a3b8'}}}}
    }}
  }}
}});

// ═══════════════════════════════════════════════════════════════════════════
// MONTHLY DRILL-DOWN
// ═══════════════════════════════════════════════════════════════════════════
let drillChart = null;
const nav = document.getElementById('month-nav');
MS.forEach((m,i)=>{{
  const btn = document.createElement('button');
  btn.className='month-btn';
  btn.textContent=m.month.slice(0,3);
  btn.onclick=()=>loadDrill(i,btn);
  nav.appendChild(btn);
}});

function loadDrill(idx,btn){{
  document.querySelectorAll('.month-btn').forEach(b=>b.classList.remove('active'));
  btn.classList.add('active');
  const m = MS[idx];
  document.getElementById('drill-title').textContent=`${{m.month}} 2025 — Product Revenue Breakdown`;

  const ps = [...m.product_sales].sort((a,b)=>b.revenue-a.revenue);

  if(drillChart) drillChart.destroy();
  drillChart = new Chart(document.getElementById('drillChart'),{{
    type:'bar',
    data:{{
      labels: ps.map(p=>p.product_name.length>18?p.product_name.slice(0,18)+'…':p.product_name),
      datasets:[
        {{label:'Revenue',      data:ps.map(p=>p.revenue),
          backgroundColor:'rgba(56,189,248,.7)',borderRadius:4}},
        {{label:'Gross Profit', data:ps.map(p=>p.gross_profit),
          backgroundColor:'rgba(74,222,128,.7)',borderRadius:4}},
      ]
    }},
    options:{{
      responsive:true,maintainAspectRatio:false,
      plugins:{{
        legend:{{labels:{{color:'#94a3b8',font:{{size:11}}}}}},
        datalabels:{{display:false}},
        tooltip:{{
          backgroundColor:'#1a1d27',borderColor:'#2d3148',borderWidth:1,
          callbacks:{{label:ctx=>` ${{ctx.dataset.label}}: ${{fmt(ctx.parsed.y)}}`}}
        }}
      }},
      scales:{{
        x:{{grid:{{color:'#2d3148'}},ticks:{{color:'#94a3b8',font:{{size:10}},maxRotation:30}}}},
        y:{{grid:{{color:'#2d3148'}},ticks:{{color:'#94a3b8',callback:v=>fmt(v)}}}}
      }}
    }}
  }});

  const tbody = document.getElementById('drill-tbody');
  tbody.innerHTML='';
  ps.slice(0,8).forEach((p,i)=>{{
    const rankCls = i===0?'rank-1':i===1?'rank-2':i===2?'rank-3':'';
    tbody.innerHTML+=`<tr>
      <td class="${{rankCls}}">${{i+1}}</td>
      <td>${{p.product_name}}</td>
      <td>${{p.units_sold.toLocaleString()}}</td>
      <td>${{fmtD(p.revenue)}}</td>
      <td>${{fmtD(p.gross_profit)}}</td>
      <td><span class="badge badge-purple">${{pct(p.gp_margin_pct)}}</span></td>
    </tr>`;
  }});
}}
// auto-load December (best month)
nav.children[11].click();

// ═══════════════════════════════════════════════════════════════════════════
// P&L TABLE
// ═══════════════════════════════════════════════════════════════════════════
const plTbody = document.getElementById('pl-tbody');
MS.forEach(m=>{{
  const cls = m.net_profit>=0?'kpi-green':'kpi-red';
  const badge = m.net_profit>=0?'badge-green':'badge-red';
  const status = m.net_profit>=0?'Profit':'Loss';
  plTbody.innerHTML+=`<tr>
    <td><strong>${{m.month}}</strong></td>
    <td>${{fmtD(m.total_revenue)}}</td>
    <td>${{fmtD(m.total_cogs)}}</td>
    <td class="kpi-green">${{fmtD(m.gross_profit)}}</td>
    <td>${{fmtD(m.total_overhead)}}</td>
    <td class="${{cls}}"><strong>${{fmtD(m.net_profit)}}</strong></td>
    <td>${{pct(m.net_margin_pct)}}</td>
    <td><span class="badge ${{badge}}">${{status}}</span></td>
  </tr>`;
}});
// Totals row
plTbody.innerHTML+=`<tr style="background:rgba(192,132,252,.08);font-weight:700">
  <td>TOTAL</td>
  <td class="kpi-blue">${{fmtD(ANN.revenue)}}</td>
  <td>${{fmtD(ANN.cogs)}}</td>
  <td class="kpi-green">${{fmtD(ANN.gross_profit)}}</td>
  <td>${{fmtD(ANN.total_overhead)}}</td>
  <td class="kpi-purple">${{fmtD(ANN.net_profit)}}</td>
  <td class="kpi-purple">${{pct(ANN.net_margin_pct)}}</td>
  <td><span class="badge badge-green">Profit</span></td>
</tr>`;

// ═══════════════════════════════════════════════════════════════════════════
// PRODUCT TABLE
// ═══════════════════════════════════════════════════════════════════════════
const prodTbody = document.getElementById('prod-tbody');
PA.forEach((p,i)=>{{
  const rankCls = i===0?'rank-1':i===1?'rank-2':i===2?'rank-3':'';
  const medal   = i===0?'🥇':i===1?'🥈':i===2?'🥉':'';
  prodTbody.innerHTML+=`<tr>
    <td class="${{rankCls}}">${{medal}} ${{i+1}}</td>
    <td><strong>${{p.name}}</strong></td>
    <td><span class="badge badge-purple">${{p.category}}</span></td>
    <td>${{p.units.toLocaleString()}}</td>
    <td class="kpi-blue">${{fmtD(p.revenue)}}</td>
    <td>${{fmtD(p.cogs)}}</td>
    <td class="kpi-green">${{fmtD(p.gross_profit)}}</td>
    <td><span class="badge badge-green">${{pct(p.gp_margin_pct)}}</span></td>
  </tr>`;
}});
</script>
</body>
</html>
"""

with open(HERE / "index.html","w") as f:
    f.write(html)

print("HTML built successfully!")
print("File size:", os.path.getsize(HERE / "index.html"), "bytes")
