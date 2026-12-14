"""
compare_materials.py
Runs all 46 material types through the trained model under IDENTICAL standard
conditions and produces a ranked comparison CSV + color-coded bar chart PNG.
"""

import os
import json
import numpy as np
import pandas as pd
import joblib
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.lines

# ── Import the shared material property table and feature-builder ──────────────
from train_model import MATERIAL_PROPERTIES, MATERIAL_COMPOSITION

HP_MAP_CMP = {'BCC': 1.2, 'FCC': 1.0, 'HCP': 1.15, 'mixed': 1.1, 'BCC+FCC': 1.1, 'amorphous': 1.0}

# Weights for Deformation Score (later years weigh more)
WEIGHTS = np.array([0.05, 0.07, 0.09, 0.09, 0.10, 0.10, 0.12, 0.13, 0.12, 0.13])

CATEGORY_COLORS = {
    "pure_metals":       "#1f77b4",   # blue
    "steel_alloys":      "#7f7f7f",   # gray
    "aluminum_alloys":   "#c0c0c0",   # silver
    "titanium_alloys":   "#17202a",   # dark blue
    "nickel_alloys":     "#2ca02c",   # green
    "copper_alloys":     "#d2691e",   # copper/orange
    "magnesium_alloys":  "#98fb98",   # light green
    "high_entropy_alloys": "#9467bd", # purple
    "composites":        "#d62728",   # red
}

# Standard test conditions (identical for all materials)
STD_LOAD_KN      = 100.0
STD_TEMP_MIN     = -10.0
STD_TEMP_MAX     = 60.0
STD_HUMIDITY     = 60.0
STD_ENV          = "outdoor"

ENV_ENCODE = {'indoor': 0, 'outdoor': 1, 'underground': 2, 'marine': 3}


def build_input_row(mat_name: str, props: dict) -> dict:
    """Return a single-row dict with all model features for a material."""
    ts  = (props['ts'][0]  + props['ts'][1])  / 2.0
    e   = (props['e'][0]   + props['e'][1])   / 2.0
    cte = (props['cte'][0] + props['cte'][1]) / 2.0
    den = (props['den'][0] + props['den'][1]) / 2.0
    dt  = STD_TEMP_MAX - STD_TEMP_MIN

    env_sev = ENV_ENCODE[STD_ENV]

    # Physics features from composition dict
    comp      = MATERIAL_COMPOSITION.get(mat_name, {})
    poisson   = float(comp.get('poisson_ratio', 0.30))
    hv        = float(comp.get('hardness_vickers', 150))
    kic       = float(comp.get('fracture_toughness_MPa_m05', 50.0))
    cs        = comp.get('crystal_structure', 'FCC')
    hp_factor = HP_MAP_CMP.get(cs, 1.0)
    hv_safe   = max(hv, 1.0)
    cte_e     = cte * e

    row = {
        'Environmental_Exposure':        STD_ENV,
        'Tensile_Strength_MPa':          ts,
        'Elastic_Modulus_GPa':           e,
        'Thermal_Expansion_Coefficient': cte,
        'Density_g_cm3':                 den,
        'Load_Applied_kN':               STD_LOAD_KN,
        'Temperature_Min_C':             STD_TEMP_MIN,
        'Temperature_Max_C':             STD_TEMP_MAX,
        'Humidity_Level_Percent':        STD_HUMIDITY,
        # Derived features (same as training)
        'Specific_Stiffness':            e / den,
        'Specific_Strength':             ts / den,
        'Thermal_Mechanical_Index':      cte * dt / e * 1000.0,
        'Load_to_Strength_Ratio':        (STD_LOAD_KN * 10.0) / ts,
        'Normalized_Temperature':        (STD_TEMP_MAX - 20.0) / props['melt'],
        'Creep_Vulnerability_Index':     ((STD_TEMP_MAX - 20.0) / props['melt']) ** 3 * ((STD_LOAD_KN * 10.0) / ts),
        'Environmental_Severity':        float(env_sev),
        'Environmental_Severity_Squared': float(env_sev ** 2),
        'Log_Youngs_Modulus':            np.log1p(e),
        'Log_Tensile_Strength':          np.log1p(ts),
        'Log_Load_Applied':              np.log1p(STD_LOAD_KN),
        # New physics-derived features
        'Poisson_Ratio':                 poisson,
        'Hardness_HV':                   hv,
        'Fracture_Toughness':            kic,
        'Corrosion_Rate_Proxy':          (STD_HUMIDITY / 100.0) * env_sev * (1.0 / hv_safe) * 10.0,
        'Fatigue_Index':                 ts / (2.0 * e),
        'Thermal_Shock_Resistance':      kic / cte_e if cte_e > 0 else 0.0,
        'Hall_Petch_Factor':             hp_factor,
    }
    return row


def compare_materials():
    os.makedirs('model', exist_ok=True)

    # ── Load model & feature list ──────────────────────────────────────────────
    print("Loading model...")
    model = joblib.load('model/deformation_model.pkl')
    with open('model/feature_names.json', 'r') as f:
        feature_names = json.load(f)['features']

    records = []
    for mat_name, props in MATERIAL_PROPERTIES.items():
        row_dict = build_input_row(mat_name, props)
        df_row = pd.DataFrame([row_dict])

        # Ensure correct column ordering expected by pipeline
        df_row = df_row[feature_names]

        preds = model.predict(df_row)[0]   # shape (10,)
        # Deformation cannot decrease year-over-year — enforce physically.
        preds = np.maximum.accumulate(np.asarray(preds, dtype=float))

        score = float(np.dot(preds, WEIGHTS))

        records.append({
            'material_name':    mat_name,
            'category':         props['cat'],
            'year_1_pct':       round(float(preds[0]),  4),
            'year_5_pct':       round(float(preds[4]),  4),
            'year_10_pct':      round(float(preds[9]),  4),
            'deformation_score': round(score, 4),
            # keep full predictions for chart
            '_preds': preds.tolist(),
        })

    # Sort by deformation_score ascending (best = lowest deformation)
    records.sort(key=lambda r: r['deformation_score'])

    # Assign rank
    for i, r in enumerate(records):
        r['rank'] = i + 1

    # ── Save CSV ──────────────────────────────────────────────────────────────
    csv_rows = [
        {k: v for k, v in r.items() if k != '_preds'}
        for r in records
    ]
    df_out = pd.DataFrame(csv_rows, columns=[
        'rank', 'material_name', 'category',
        'year_1_pct', 'year_5_pct', 'year_10_pct', 'deformation_score'
    ])
    df_out.to_csv('model/material_comparison.csv', index=False)
    print(f"Saved model/material_comparison.csv  ({len(records)} materials)")

    # ── Build chart ───────────────────────────────────────────────────────────
    fig, ax = plt.subplots(figsize=(14, max(10, len(records) * 0.38)))

    scores  = [r['deformation_score']  for r in records]
    labels  = [r['material_name'].replace('_', ' ').title() for r in records]
    colors  = [CATEGORY_COLORS.get(r['category'], '#333333')  for r in records]

    y_pos = np.arange(len(records))
    bars  = ax.barh(y_pos, scores, color=colors, edgecolor='white', linewidth=0.5)

    # Engineering threshold line
    ax.axvline(x=0.5, color='red', linestyle='--', linewidth=1.5, label='Engineering threshold (0.5%)')

    ax.set_yticks(y_pos)
    ax.set_yticklabels(labels, fontsize=8)
    ax.invert_yaxis()   # best (lowest) at top
    ax.set_xlabel('Weighted Deformation Score (%)', fontsize=11)
    ax.set_title('Material Deformation Score Comparison\n(Standard Conditions: 100 kN, −10 to 60 °C, 60 % RH, Outdoor)',
                 fontsize=12, fontweight='bold')

    # Legend for categories
    legend_patches = [
        mpatches.Patch(color=col, label=cat.replace('_', ' ').title())
        for cat, col in CATEGORY_COLORS.items()
    ]
    legend_patches.append(
        matplotlib.lines.Line2D([0], [0], color='red', linestyle='--', label='Threshold 0.5%')
    )
    ax.legend(handles=legend_patches, loc='lower right', fontsize=8, framealpha=0.8)

    ax.grid(axis='x', linestyle='--', alpha=0.4)
    plt.tight_layout()
    plt.savefig('model/material_comparison_chart.png', dpi=150)
    plt.close()
    print("Saved model/material_comparison_chart.png")

    # ── Print summary ─────────────────────────────────────────────────────────
    print("\n" + "="*70)
    print(f"{'Rank':<5} {'Material':<30} {'Category':<22} {'Score':>8}")
    print("="*70)
    for r in records:
        print(f"{r['rank']:<5} {r['material_name'].replace('_',' ').title():<30} "
              f"{r['category'].replace('_',' ').title():<22} {r['deformation_score']:>8.4f}%")
    print("="*70)

    # ── Generate HTML comparison table (Upgrade 3) ──────────────────────────
    generate_html_table(records)


def generate_html_table(records: list) -> None:
    """Generate a self-contained styled HTML comparison table."""

    CRYSTAL_COLORS = {
        'BCC':      ('#1e40af', '#3b82f6'),   # blue
        'FCC':      ('#166534', '#22c55e'),   # green
        'HCP':      ('#92400e', '#f59e0b'),   # amber
        'mixed':    ('#581c87', '#a855f7'),   # purple
        'BCC+FCC':  ('#3730a3', '#818cf8'),   # indigo
        'amorphous':('#374151', '#9ca3af'),   # gray
    }

    def score_color(s):
        if s < 0.2:  return ('#14532d', '#4ade80')   # green bg/text
        if s < 0.5:  return ('#713f12', '#fbbf24')   # yellow
        return ('#7f1d1d', '#f87171')                  # red

    rows_html = ''
    for r in records:
        comp      = MATERIAL_COMPOSITION.get(r['material_name'], {})
        crystal   = comp.get('crystal_structure', '—')
        c_bg, c_fg = CRYSTAL_COLORS.get(crystal, ('#374151', '#9ca3af'))
        s_bg, s_fg = score_color(r['deformation_score'])

        # Composition summary: top 3 elements by weight pct
        composition = comp.get('composition', {})
        top3 = sorted(composition.items(), key=lambda x: x[1], reverse=True)[:3]
        comp_str = ', '.join(f'{el} {pct:.0f}%' for el, pct in top3)

        rows_html += f"""
        <tr>
          <td style="color:#9ca3af;font-size:.8rem;">{r['rank']}</td>
          <td style="font-weight:600;">{r['material_name'].replace('_',' ').title()}</td>
          <td style="color:#9ca3af;font-size:.8rem;">{r['category'].replace('_',' ').title()}</td>
          <td style="font-size:.75rem;color:#d1d5db;">{comp_str}</td>
          <td><span style="background:{c_bg};color:{c_fg};padding:2px 8px;border-radius:10px;
                          font-size:.72rem;font-weight:700;">{crystal}</span></td>
          <td style="color:#d1d5db;">{r['year_1_pct']:.4f}</td>
          <td style="color:#d1d5db;">{r['year_5_pct']:.4f}</td>
          <td style="color:#d1d5db;">{r['year_10_pct']:.4f}</td>
          <td><span style="background:{s_bg};color:{s_fg};padding:3px 10px;border-radius:10px;
                          font-size:.8rem;font-weight:700;">{r['deformation_score']:.4f}</span></td>
        </tr>"""

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Material Deformation Comparison</title>
  <style>
    body  {{ margin:0; padding:2rem; background:#0d1117; color:#e6edf3;
             font-family:'Segoe UI',system-ui,sans-serif; }}
    h1    {{ font-size:1.4rem; font-weight:700; margin-bottom:.25rem;
             background:linear-gradient(90deg,#58a6ff,#3fb950);
             -webkit-background-clip:text; -webkit-text-fill-color:transparent; }}
    .sub  {{ color:#8b949e; font-size:.82rem; margin-bottom:1.5rem; }}
    table {{ width:100%; border-collapse:collapse; font-size:.83rem; }}
    th    {{ background:#161b22; color:#8b949e; font-weight:500; padding:.6rem .9rem;
             border-bottom:2px solid #30363d; text-align:left; }}
    td    {{ padding:.55rem .9rem; border-bottom:1px solid rgba(48,54,61,.6);
             vertical-align:middle; }}
    tr:hover td {{ background:rgba(88,166,255,.04); }}
    .legend {{ display:flex; gap:1.5rem; flex-wrap:wrap; margin-top:1rem;
               font-size:.75rem; color:#8b949e; }}
    .leg-dot {{ width:10px;height:10px;border-radius:50%;display:inline-block;
                margin-right:4px;vertical-align:middle; }}
  </style>
</head>
<body>
  <h1>Material Deformation Score Comparison</h1>
  <div class="sub">Standard conditions: {STD_LOAD_KN} kN load &middot;
    {STD_TEMP_MIN} to {STD_TEMP_MAX}&nbsp;&deg;C &middot;
    {STD_HUMIDITY}% RH &middot; {STD_ENV.title()} &middot;
    Generated {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M')}</div>
  <table>
    <thead>
      <tr>
        <th>#</th><th>Material</th><th>Category</th>
        <th>Composition (top 3)</th><th>Crystal</th>
        <th>Year 1 %</th><th>Year 5 %</th><th>Year 10 %</th>
        <th>Deformation Score</th>
      </tr>
    </thead>
    <tbody>{rows_html}</tbody>
  </table>
  <div class="legend">
    <span><span class="leg-dot" style="background:#4ade80;"></span>Score &lt; 0.2 — Low</span>
    <span><span class="leg-dot" style="background:#fbbf24;"></span>0.2 – 0.5 — Moderate</span>
    <span><span class="leg-dot" style="background:#f87171;"></span>&gt; 0.5 — High</span>
  </div>
</body>
</html>"""

    html_path = 'model/material_comparison_table.html'
    with open(html_path, 'w', encoding='utf-8') as fh:
        fh.write(html)
    print(f"Saved {html_path}")


if __name__ == '__main__':
    compare_materials()
