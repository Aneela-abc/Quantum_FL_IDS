from pathlib import Path
import json
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / 'results/metrics/provided_benchmark_results.csv')

clean_classical = df[(df['Mode']=='Classical') & (df['Attack Type']=='None (Clean)')].iloc[0]
clean_hybrid = df[(df['Mode']=='Hybrid') & (df['Attack Type']=='None (Clean)')].iloc[0]
scale_fedavg = df[(df['Mode']=='Hybrid') & (df['Aggregation']=='fedavg') & (df['Attack Type']=='Scale 10x')].iloc[0]
scale_median = df[(df['Mode']=='Hybrid') & (df['Aggregation']=='median') & (df['Attack Type']=='Scale 10x')].iloc[0]
scale_trimmed = df[(df['Mode']=='Hybrid') & (df['Aggregation']=='trimmed') & (df['Attack Type']=='Scale 10x')].iloc[0]
label_fedavg = df[(df['Mode']=='Hybrid') & (df['Aggregation']=='fedavg') & (df['Attack Type']=='Label Flip')].iloc[0]
label_median = df[(df['Mode']=='Hybrid') & (df['Aggregation']=='median') & (df['Attack Type']=='Label Flip')].iloc[0]
label_trimmed = df[(df['Mode']=='Hybrid') & (df['Aggregation']=='trimmed') & (df['Attack Type']=='Label Flip')].iloc[0]

attack_drop = float(clean_hybrid['Test Acc (%)'] - scale_fedavg['Test Acc (%)'])
median_recovery = float(scale_median['Test Acc (%)'] - scale_fedavg['Test Acc (%)'])
hybrid_acc_diff = float(clean_classical['Test Acc (%)'] - clean_hybrid['Test Acc (%)'])
handshake_overhead = int(clean_hybrid['HS Bytes'] - clean_classical['HS Bytes'])

rows = []
for _, r in df.iterrows():
    attack = r['Attack Type']
    badge = 'clean' if attack == 'None (Clean)' else ('danger' if r['Aggregation']=='fedavg' else 'safe')
    attack_label = 'Clean' if attack == 'None (Clean)' else attack
    mode_str = str(r['Mode']).lower()
    rows.append(f'''<tr>
      <td><span class="mode {mode_str}">{r['Mode']}</span></td>
      <td><b>{str(r['Aggregation']).title()}</b></td>
      <td><span class="status {badge}">{attack_label}</span></td>
      <td class="num"><b>{r['Test Acc (%)']:.1f}%</b></td>
      <td class="num">{r['F1-Score']:.4f}</td>
      <td class="num">{int(r['HS Bytes']):,}</td>
      <td class="num">{r['HS Latency (ms)']:.2f}</td>
      <td class="num">{r['Crypto Time (ms)']:.2f}</td>
    </tr>''')
rows_html = '\n'.join(rows)

scenario_labels = []
for _, r in df.iterrows():
    if r['Attack Type'] == 'None (Clean)':
        scenario_labels.append(f"{r['Mode']} Clean")
    else:
        scenario_labels.append(f"[{r['Mode']}] {str(r['Aggregation']).title()} • {r['Attack Type']}")

payload = {
    'labels': scenario_labels,
    'accuracy': df['Test Acc (%)'].round(2).tolist(),
    'f1': df['F1-Score'].round(4).tolist(),
    'latency': df['HS Latency (ms)'].round(2).tolist(),
    'bytes': df['HS Bytes'].tolist(),
    'crypto': df['Crypto Time (ms)'].round(2).tolist(),
}

html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Quantum FL IDS | Hybrid PQC Dashboard</title>
<script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
<style>
:root{{--bg:#f3f7fc;--card:#fff;--ink:#122033;--muted:#68778b;--line:#dfe8f2;--blue:#1769aa;--blue2:#0b4f82;--teal:#138a8a;--green:#138a5b;--red:#c53b4b;--purple:#7b2cbf;--softblue:#eaf4fd;--softgreen:#eaf8f2;--softred:#fff0f2;--softpurple:#f3e8ff;--shadow:0 12px 32px rgba(22,55,88,.09)}}
*{{box-sizing:border-box}} body{{margin:0;font-family:Inter,Segoe UI,Arial,sans-serif;background:linear-gradient(180deg,#edf5fc 0,#f7f9fc 260px,#f3f7fc 100%);color:var(--ink)}}
.top{{background:linear-gradient(120deg,#0b2b48,#0e4b77 50%,#138a8a);color:white;padding:34px 0 72px;position:relative;overflow:hidden}}
.top:after{{content:"";position:absolute;width:340px;height:340px;border-radius:50%;right:-90px;top:-160px;background:rgba(255,255,255,.08)}}
.wrap{{max-width:1240px;margin:auto;padding:0 24px}} .eyebrow{{font-size:12px;letter-spacing:.12em;text-transform:uppercase;font-weight:800;opacity:.85}}
h1{{font-size:32px;line-height:1.15;margin:8px 0 9px;max-width:980px}} .sub{{font-size:14.5px;opacity:.88;max-width:950px;line-height:1.6}}
.main{{margin-top:-46px;padding-bottom:46px;position:relative;z-index:2}} .cards{{display:grid;grid-template-columns:repeat(4,1fr);gap:15px}}
.card,.panel{{background:var(--card);border:1px solid rgba(210,224,238,.9);border-radius:18px;box-shadow:var(--shadow)}} .card{{padding:19px 20px;min-height:128px}}
.card .lab{{font-size:11.5px;color:var(--muted);font-weight:750;text-transform:uppercase;letter-spacing:.055em}} .k{{font-size:30px;font-weight:850;margin:9px 0 4px;letter-spacing:-.04em}} .meta{{font-size:12px;color:var(--muted);line-height:1.45}}
.k.green{{color:var(--green)}} .k.red{{color:var(--red)}} .k.blue{{color:var(--blue)}} .k.purple{{color:var(--purple)}}
.grid{{display:grid;grid-template-columns:1.45fr 1fr;gap:16px;margin-top:16px}} .panel{{padding:22px}} .panel h2{{font-size:18px;margin:0}} .panel .desc{{color:var(--muted);font-size:13px;margin:6px 0 17px;line-height:1.5}}
.result{{display:grid;grid-template-columns:46px 1fr;gap:12px;padding:13px;border-radius:14px;margin-bottom:10px;border:1px solid var(--line)}} .result:last-child{{margin-bottom:0}}
.ico{{width:46px;height:46px;border-radius:13px;display:grid;place-items:center;font-size:18px;font-weight:900}} .ico.red{{background:var(--softred);color:var(--red)}} .ico.green{{background:var(--softgreen);color:var(--green)}} .ico.blue{{background:var(--softblue);color:var(--blue)}} .ico.purple{{background:var(--softpurple);color:var(--purple)}}
.result b{{font-size:13.5px}} .result p{{font-size:12.5px;color:var(--muted);margin:4px 0 0;line-height:1.5}}
.charts{{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:16px}} .chartbox{{height:340px;position:relative}}
.full{{margin-top:16px}} .tablewrap{{overflow:auto;border:1px solid var(--line);border-radius:14px;margin-top:15px}} table{{width:100%;border-collapse:collapse;min-width:920px;font-size:13px}} th{{background:#f4f8fc;color:#53657b;font-size:11px;text-transform:uppercase;letter-spacing:.055em;padding:12px;text-align:left;white-space:nowrap}} td{{padding:12px;border-top:1px solid #e7edf4;white-space:nowrap}} tr:hover td{{background:#fbfdff}} .num{{font-variant-numeric:tabular-nums}}
.status,.mode{{display:inline-flex;padding:4px 9px;border-radius:999px;font-size:11px;font-weight:800}} .status.clean{{background:#edf5ff;color:#1769aa}} .status.safe{{background:#eaf8f2;color:#167451}} .status.danger{{background:#fff0f2;color:#b93042}}
.mode.hybrid{{background:#f3e8ff;color:#6b21a8}} .mode.pqc{{background:#e8f7f7;color:#087979}} .mode.classical{{background:#f1f2f4;color:#59616b}}
.footer-note{{margin-top:14px;padding:12px 14px;background:#f7fafc;border-left:4px solid var(--purple);border-radius:9px;color:#627286;font-size:12.5px;line-height:1.55}}
.pillrow{{display:flex;gap:8px;flex-wrap:wrap;margin-top:14px}} .pill{{background:rgba(255,255,255,.14);border:1px solid rgba(255,255,255,.22);padding:6px 10px;border-radius:999px;font-size:12px}}
@media(max-width:980px){{.cards{{grid-template-columns:1fr 1fr}}.grid,.charts{{grid-template-columns:1fr}}}} @media(max-width:620px){{.cards{{grid-template-columns:1fr}}h1{{font-size:26px}}.wrap{{padding:0 15px}}}}
</style>
</head>
<body>
<header class="top"><div class="wrap">
<div class="eyebrow">Interactive System Dashboard</div>
<h1>Quantum FL IDS with Hybrid Post-Quantum Cryptography</h1>
<div class="sub">Performance benchmark quantifying hybrid TLS overhead (Classical X25519 + Post-Quantum ML-KEM-768), dual authentication (Ed25519 + ML-DSA), and robust federated aggregation under adversarial poisoning.</div>
<div class="pillrow">
  <span class="pill">5 Simulated Clients</span>
  <span class="pill">4-Qubit QNN (24 Weights)</span>
  <span class="pill">Hybrid KEM: X25519 + ML-KEM-768</span>
  <span class="pill">Hybrid Auth: Ed25519 + ML-DSA-65</span>
  <span class="pill">AES-256-GCM (124B Payloads)</span>
  <span class="pill">8 Federated Rounds</span>
</div>
</div></header>

<main class="wrap main">
<section class="cards">
  <div class="card"><div class="lab">Clean Hybrid Accuracy</div><div class="k purple">{clean_hybrid['Test Acc (%)']:.1f}%</div><div class="meta">Diff of only {hybrid_acc_diff:.1f}% vs pure classical ECDH benchmark.</div></div>
  <div class="card"><div class="lab">FedAvg Under 10× Scaling</div><div class="k red">{scale_fedavg['Test Acc (%)']:.1f}%</div><div class="meta">Poisoned client update drops accuracy by {attack_drop:.1f} percentage points.</div></div>
  <div class="card"><div class="lab">Median Defense (10× Scaling)</div><div class="k green">{scale_median['Test Acc (%)']:.1f}%</div><div class="meta">Robust aggregation recovers +{median_recovery:.1f}% accuracy cleanly.</div></div>
  <div class="card"><div class="lab">Hybrid Handshake Overhead</div><div class="k blue">{int(clean_hybrid['HS Bytes']):,} B</div><div class="meta">+{handshake_overhead:,} B total exchange across 5 clients vs legacy X25519.</div></div>
</section>

<section class="grid">
  <div class="panel">
    <h2>Accuracy Across Scenarios</h2>
    <div class="desc">Evaluating Clean baseline vs. Label Flipping vs. 10× Weight Scaling attacks under FedAvg, Median, and Trimmed Mean.</div>
    <div class="chartbox"><canvas id="accChart"></canvas></div>
  </div>
  <div class="panel">
    <h2>Architecture & Security Insights</h2>
    <div class="desc">Key findings on hybrid post-quantum transport and defense mechanics.</div>
    <div class="result"><div class="ico purple">01</div><div><b>Hybrid PQC Zero Detection Degradation</b><p>Clean accuracy is maintained at {clean_hybrid['Test Acc (%)']:.1f}% with F1 of {clean_hybrid['F1-Score']:.4f}, demonstrating quantum-proofing without ML sacrifice.</p></div></div>
    <div class="result"><div class="ico red">02</div><div><b>FedAvg Catastrophic Vulnerability</b><p>A single malicious client multiplying weights by 10× pulls simple FedAvg down from 89.5% to {scale_fedavg['Test Acc (%)']:.1f}%.</p></div></div>
    <div class="result"><div class="ico green">03</div><div><b>Robust Byzantine Filtering</b><p>Both Coordinate-wise Median and Trimmed Mean completely nullify the 10× attack, achieving {scale_median['Test Acc (%)']:.1f}%.</p></div></div>
  </div>
</section>

<section class="charts">
  <div class="panel"><h2>F1-Score Balance</h2><div class="desc">Precision-recall harmonic mean across clean and poisoned communication rounds.</div><div class="chartbox"><canvas id="f1Chart"></canvas></div></div>
  <div class="panel"><h2>Handshake Communication Overhead (Bytes)</h2><div class="desc">Wire payload comparison across Classical (160 B), Pure PQC (5,440 B), and Hybrid (5,600 B).</div><div class="chartbox"><canvas id="bytesChart"></canvas></div></div>
</section>

<section class="panel full">
  <h2>Adversarial Attack Defense Comparison</h2>
  <div class="desc">Direct comparison of FedAvg vs. Median vs. Trimmed Mean under Label Flipping and 10× Weight Scaling poisoning.</div>
  <div class="chartbox" style="height:300px"><canvas id="defenseChart"></canvas></div>
</section>

<section class="panel full">
  <h2>Full Quantitative Benchmark Table</h2>
  <div class="desc">Empirical measurement data from <code>results/metrics/provided_benchmark_results.csv</code>.</div>
  <div class="tablewrap"><table>
    <thead><tr><th>Mode</th><th>Aggregation</th><th>Scenario</th><th>Accuracy</th><th>F1</th><th>Handshake Bytes</th><th>Handshake Latency (ms)</th><th>Crypto Time (ms)</th></tr></thead>
    <tbody>{rows_html}</tbody>
  </table></div>
  <div class="footer-note"><b>Protocol Note:</b> The Hybrid mode combines X25519 (classical elliptic curve) with ML-KEM-768 (NIST FIPS 203 lattice encapsulation) via HKDF-SHA256, protecting both Uplink (Local Update) and Downlink (Global Broadcast) with AES-256-GCM.</div>
</section>
</main>

<script>
const D = {json.dumps(payload)};
Chart.defaults.font.family = 'Inter, Segoe UI, Arial, sans-serif';
Chart.defaults.color = '#627286';
const grid = '#e7edf4';
const blue = '#1769aa', teal = '#138a8a', green = '#138a5b', red = '#c53b4b', purple = '#7b2cbf';

new Chart(document.getElementById('accChart'), {{
  type:'bar',
  data:{{
    labels: D.labels,
    datasets:[{{
      label:'Accuracy (%)',
      data: D.accuracy,
      backgroundColor: D.accuracy.map((v,i)=> D.labels[i].includes('FedAvg • Scale 10x') ? red : (D.labels[i].includes('Hybrid') ? purple : teal)),
      borderRadius:6,
      maxBarThickness:36
    }}]
  }},
  options:{{
    maintainAspectRatio:false,
    plugins:{{legend:{{display:false}},tooltip:{{callbacks:{{label:c=>` Accuracy: ${{c.raw}}%`}}}}}},
    scales:{{y:{{min:80,max:92,ticks:{{callback:v=>v+'%'}},grid:{{color:grid}}}},x:{{grid:{{display:false}},ticks:{{maxRotation:40,minRotation:25,font:{{size:10}}}}}}}}
  }}
}});

new Chart(document.getElementById('f1Chart'), {{
  type:'line',
  data:{{
    labels: D.labels,
    datasets:[{{
      label:'F1 Score',
      data: D.f1,
      borderColor: purple,
      backgroundColor:'rgba(123,44,191,0.12)',
      fill:true,
      tension:.25,
      pointRadius:4,
      pointHoverRadius:6
    }}]
  }},
  options:{{
    maintainAspectRatio:false,
    plugins:{{legend:{{display:false}}}},
    scales:{{y:{{min:.78,max:.90,grid:{{color:grid}}}},x:{{grid:{{display:false}},ticks:{{maxRotation:40,minRotation:25,font:{{size:10}}}}}}}}
  }}
}});

new Chart(document.getElementById('bytesChart'), {{
  type:'bar',
  data:{{
    labels: ['Classical (X25519)', 'Pure PQC (ML-KEM-768)', 'Hybrid (X25519 + ML-KEM-768)'],
    datasets:[{{
      label:'Handshake Bytes (5 clients)',
      data: [160, 5440, 5600],
      backgroundColor: ['#8d99a7', teal, purple],
      borderRadius:7,
      maxBarThickness:56
    }}]
  }},
  options:{{
    maintainAspectRatio:false,
    plugins:{{legend:{{display:false}},tooltip:{{callbacks:{{label:c=>` Wire Size: ${{c.raw.toLocaleString()}} Bytes`}}}}}},
    scales:{{y:{{beginAtZero:true,grid:{{color:grid}},ticks:{{callback:v=>v.toLocaleString()+' B'}}}},x:{{grid:{{display:false}}}}}}
  }}
}});

new Chart(document.getElementById('defenseChart'), {{
  type:'bar',
  data:{{
    labels:['Label Flipping Attack', '10× Weight Scaling Attack'],
    datasets:[
      {{label:'FedAvg', data:[{label_fedavg['Test Acc (%)']}, {scale_fedavg['Test Acc (%)']}], backgroundColor:red, borderRadius:6}},
      {{label:'Coordinate Median', data:[{label_median['Test Acc (%)']}, {scale_median['Test Acc (%)']}], backgroundColor:green, borderRadius:6}},
      {{label:'Trimmed Mean', data:[{label_trimmed['Test Acc (%)']}, {scale_trimmed['Test Acc (%)']}], backgroundColor:purple, borderRadius:6}}
    ]
  }},
  options:{{
    maintainAspectRatio:false,
    plugins:{{legend:{{position:'bottom'}}}},
    scales:{{y:{{min:80,max:91,ticks:{{callback:v=>v+'%'}},grid:{{color:grid}}}},x:{{grid:{{display:false}}}}}}
  }}
}});
</script>
</body></html>'''

out = ROOT / 'dashboard/index.html'
out.write_text(html, encoding='utf-8')
print('Successfully generated updated hybrid dashboard at', out)
