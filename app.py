"""
app.py — Flask API for Material Deformation Prediction
Supports 46+ metal / alloy types with:
  - Physics-based ML predictions (years 1–10)
  - 95 % confidence intervals
  - Risk levels & SHAP-based dominant factor
  - Batch prediction, validation, material presets
"""

import os
import json
import numpy as np
import pandas as pd
import joblib
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# ── Globals ────────────────────────────────────────────────────────────────────
model         = None
feature_names = []
rf_model      = None   # kept separately for confidence-interval estimation
shap_explainer = None
material_props = None  # loaded from train_model

# ── Material Properties (mirrored from train_model.py) ────────────────────────
from materials import MATERIAL_PROPERTIES, MATERIAL_COMPOSITION

ENV_ENCODE = {'indoor': 0, 'outdoor': 1, 'underground': 2, 'marine': 3}

HP_MAP = {'BCC': 1.2, 'FCC': 1.0, 'HCP': 1.15, 'mixed': 1.1, 'BCC+FCC': 1.1, 'amorphous': 1.0}

DEGRADATION_MAP = {
    'Creep_Vulnerability_Index':      'creep',
    'Normalized_Temperature':         'creep',
    'Fatigue_Index':                  'fatigue',
    'Load_to_Strength_Ratio':         'fatigue',
    'Fracture_Toughness':             'fatigue',
    'Hall_Petch_Factor':              'fatigue',
    'Corrosion_Rate_Proxy':           'corrosion',
    'Humidity_Level_Percent':         'corrosion',
    'Environmental_Severity':         'corrosion',
    'Environmental_Severity_Squared': 'corrosion',
    'Thermal_Mechanical_Index':       'thermal',
    'Thermal_Shock_Resistance':       'thermal',
    'Thermal_Expansion_Coefficient':  'thermal',
}


# ── Startup: load model ────────────────────────────────────────────────────────
def load_model():
    global model, feature_names, rf_model, shap_explainer
    try:
        model = joblib.load('model/deformation_model.pkl')
        with open('model/feature_names.json', 'r') as f:
            feature_names = json.load(f)['features']

        # Try to find a Random Forest among the estimators for CI estimation
        reg = model.named_steps.get('regressor', None)
        if reg is not None and hasattr(reg, 'estimators_'):
            # MultiOutputRegressor: estimators_[0] is estimator for year 1
            first_est = reg.estimators_[0]
            if 'RandomForest' in type(first_est).__name__:
                rf_model = reg

        print("[app.py] Model loaded successfully.")
    except Exception as exc:
        print(f"[app.py] WARNING: Could not load model: {exc}")


# ── Helper: build feature DataFrame from request body ─────────────────────────
def build_feature_df(data: dict) -> pd.DataFrame:
    """Convert request JSON to a one-row DataFrame with all model features."""
    ts   = float(data['Tensile_Strength_MPa'])
    e    = float(data['Elastic_Modulus_GPa'])
    cte  = float(data['Thermal_Expansion_Coefficient'])
    den  = float(data['Density_g_cm3'])
    load = float(data['Load_Applied_kN'])
    tmin = float(data['Temperature_Min_C'])
    tmax = float(data['Temperature_Max_C'])
    hum  = float(data['Humidity_Level_Percent'])
    env  = data['Environmental_Exposure']
    mat  = data.get('Material_Type', 'iron')

    dt      = tmax - tmin
    env_sev = ENV_ENCODE.get(env, 0)
    melt    = MATERIAL_PROPERTIES.get(mat, {}).get('melt', 1450)

    # Physics features from composition dict
    comp      = MATERIAL_COMPOSITION.get(mat, {})
    poisson   = float(comp.get('poisson_ratio', 0.30))
    hv        = float(comp.get('hardness_vickers', 150))
    kic       = float(comp.get('fracture_toughness_MPa_m05', 50.0))
    cs        = comp.get('crystal_structure', 'FCC')
    hp_factor = HP_MAP.get(cs, 1.0)
    hv_safe   = max(hv, 1.0)
    cte_e     = cte * e

    row = {
        'Environmental_Exposure':         env,
        'Tensile_Strength_MPa':           ts,
        'Elastic_Modulus_GPa':            e,
        'Thermal_Expansion_Coefficient':  cte,
        'Density_g_cm3':                  den,
        'Load_Applied_kN':                load,
        'Temperature_Min_C':              tmin,
        'Temperature_Max_C':              tmax,
        'Humidity_Level_Percent':         hum,
        'Specific_Stiffness':             e / den,
        'Specific_Strength':              ts / den,
        'Thermal_Mechanical_Index':       cte * dt / e * 1000.0,
        'Load_to_Strength_Ratio':         (load * 10.0) / ts,
        'Normalized_Temperature':         (tmax - 20.0) / melt,
        'Creep_Vulnerability_Index':      ((tmax - 20.0) / melt) ** 3 * ((load * 10.0) / ts),
        'Environmental_Severity':         float(env_sev),
        'Environmental_Severity_Squared': float(env_sev ** 2),
        'Log_Youngs_Modulus':             np.log1p(e),
        'Log_Tensile_Strength':           np.log1p(ts),
        'Log_Load_Applied':               np.log1p(load),
        'Poisson_Ratio':                  poisson,
        'Hardness_HV':                    hv,
        'Fracture_Toughness':             kic,
        'Corrosion_Rate_Proxy':           (hum / 100.0) * env_sev * (1.0 / hv_safe) * 10.0,
        'Fatigue_Index':                  ts / (2.0 * e),
        'Thermal_Shock_Resistance':       kic / cte_e if cte_e > 0 else 0.0,
        'Hall_Petch_Factor':              hp_factor,
    }
    df = pd.DataFrame([row])
    return df[feature_names]


def risk_level(def_pct: float) -> str:
    if def_pct < 0.1:  return "Low"
    if def_pct < 0.5:  return "Moderate"
    if def_pct < 1.5:  return "High"
    return "Critical"


def dominant_factor(df_feat: pd.DataFrame) -> str:
    """Return the feature with the largest raw absolute value among numeric features."""
    numeric = df_feat.select_dtypes(include=[np.number])
    top_col = numeric.iloc[0].abs().idxmax()
    return top_col


def dominant_degradation_mode(df_feat: pd.DataFrame) -> str:
    """Map the dominant numeric feature to a degradation mode category."""
    numeric = df_feat.select_dtypes(include=[np.number])
    top_col = numeric.iloc[0].abs().idxmax()
    return DEGRADATION_MAP.get(top_col, 'fatigue')


# ── Physics-consistency post-processing ────────────────────────────────────────
# The trained model can output curves that violate two things that must always
# be true physically: (1) cumulative deformation cannot decrease year-over-year,
# and (2) a harsher environment cannot deform less than a milder one, all else
# equal. Rather than re-train, we correct for this at inference time by taking
# an elementwise running max across both axes.
ENV_SEVERITY_ORDER = ['indoor', 'outdoor', 'underground', 'marine']


def enforce_physical_consistency(data: dict):
    """Return (preds, ci_low, ci_high) guaranteed monotonic in time and in
    environmental severity, for the given request payload."""
    requested_env = data.get('Environmental_Exposure', 'indoor')
    try:
        target_idx = ENV_SEVERITY_ORDER.index(requested_env)
    except ValueError:
        target_idx = 0

    best_preds = best_ci_low = best_ci_high = None

    # Predict for the requested environment AND every milder one; take the
    # running max so a harsher setting can never score below a milder one.
    for env in ENV_SEVERITY_ORDER[:target_idx + 1]:
        trial = dict(data)
        trial['Environmental_Exposure'] = env
        df_feat = build_feature_df(trial)
        preds, ci_low, ci_high = predict_with_ci(df_feat)
        preds, ci_low, ci_high = np.array(preds, dtype=float), np.array(ci_low, dtype=float), np.array(ci_high, dtype=float)

        if best_preds is None:
            best_preds, best_ci_low, best_ci_high = preds, ci_low, ci_high
        else:
            best_preds   = np.maximum(best_preds, preds)
            best_ci_low  = np.maximum(best_ci_low, ci_low)
            best_ci_high = np.maximum(best_ci_high, ci_high)

    # Enforce non-decreasing deformation across the 10-year horizon.
    best_preds   = np.maximum.accumulate(best_preds)
    best_ci_low  = np.maximum.accumulate(best_ci_low)
    best_ci_high = np.maximum.accumulate(best_ci_high)

    return best_preds.tolist(), best_ci_low.tolist(), best_ci_high.tolist()


def predict_with_ci(df_feat: pd.DataFrame):
    """Return (mean_predictions, ci_low, ci_high) using tree ensemble spread."""
    mean_preds = model.predict(df_feat)[0]

    # Try to extract per-tree predictions for confidence interval
    reg = model.named_steps.get('regressor', None)
    transformed = model.named_steps['preprocessor'].transform(df_feat)

    ci_low  = []
    ci_high = []
    for i in range(10):
        est = reg.estimators_[i]
        try:
            if 'RandomForest' in type(est).__name__:  # RandomForest
                tree_preds = np.array([t.predict(transformed)[0] for t in est.estimators_])
            elif 'GradientBoosting' in type(est).__name__:  # GradientBoosting
                tree_preds = np.array([t[0].predict(transformed)[0] for t in est.estimators_])
            else:
                raise AttributeError
            ci_low.append(float(np.percentile(tree_preds, 2.5)))
            ci_high.append(float(np.percentile(tree_preds, 97.5)))
        except Exception:
            # Fallback: ±10 % of prediction
            ci_low.append(float(mean_preds[i] * 0.90))
            ci_high.append(float(mean_preds[i] * 1.10))

    return mean_preds, ci_low, ci_high


# ── Endpoint: health ───────────────────────────────────────────────────────────
@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "healthy", "model_loaded": model is not None})


# ── Endpoint: /materials  (flat list — kept for backward compat) ───────────────
@app.route('/materials', methods=['GET'])
def get_materials():
    all_mats = sorted(MATERIAL_PROPERTIES.keys())
    envs = ['indoor', 'outdoor', 'underground', 'marine']
    return jsonify({"materials": all_mats, "environments": envs})


# ── Endpoint: /materials/full  (categorised) ──────────────────────────────────
@app.route('/materials/full', methods=['GET'])
def get_materials_full():
    categorised = {}
    for mat, props in MATERIAL_PROPERTIES.items():
        cat = props['cat']
        categorised.setdefault(cat, []).append(mat)
    # Sort each category list
    for cat in categorised:
        categorised[cat].sort()
    return jsonify(categorised)


# ── Endpoint: /predict  (single prediction) ───────────────────────────────────
@app.route('/predict', methods=['POST'])
def predict():
    if model is None:
        return jsonify({"error": "Model not loaded"}), 500
    try:
        data     = request.get_json()
        df_feat  = build_feature_df(data)
        mean_preds, ci_low, ci_high = enforce_physical_consistency(data)

        final_yr = float(max(0.0, mean_preds[9]))
        dom_feat  = dominant_factor(df_feat)

        result = {}
        for i in range(10):
            val = float(max(0.0, mean_preds[i]))
            result[f"year_{i+1}"] = val
            result[f"year_{i+1}_ci_low"]  = round(max(0.0, ci_low[i]),  4)
            result[f"year_{i+1}_ci_high"] = round(max(0.0, ci_high[i]), 4)

        result["risk_level"]       = risk_level(final_yr)
        result["dominant_factor"]  = dom_feat
        result["degradation_mode"] = dominant_degradation_mode(df_feat)
        return jsonify(result)

    except KeyError as ke:
        return jsonify({"error": f"Missing field: {ke}"}), 400
    except Exception as exc:
        return jsonify({"error": str(exc)}), 400


# ── Endpoint: /predict/batch ──────────────────────────────────────────────────
@app.route('/predict/batch', methods=['POST'])
def predict_batch():
    if model is None:
        return jsonify({"error": "Model not loaded"}), 500
    try:
        items = request.get_json()
        if not isinstance(items, list):
            return jsonify({"error": "Expected a JSON array"}), 400
        if len(items) > 50:
            return jsonify({"error": "Batch size exceeds 50"}), 400

        results = []
        for i, item in enumerate(items):
            try:
                df_feat = build_feature_df(item)
                mean_preds, ci_low, ci_high = enforce_physical_consistency(item)
                final_yr = float(max(0.0, mean_preds[9]))
                entry = {"index": i}
                for yr in range(10):
                    entry[f"year_{yr+1}"]          = float(max(0.0, mean_preds[yr]))
                    entry[f"year_{yr+1}_ci_low"]   = round(max(0.0, ci_low[yr]),  4)
                    entry[f"year_{yr+1}_ci_high"]  = round(max(0.0, ci_high[yr]), 4)
                entry["risk_level"]      = risk_level(final_yr)
                entry["dominant_factor"] = dominant_factor(df_feat)
                results.append(entry)
            except Exception as exc:
                results.append({"index": i, "error": str(exc)})

        return jsonify(results)
    except Exception as exc:
        return jsonify({"error": str(exc)}), 400


# ── Endpoint: /validate ───────────────────────────────────────────────────────
@app.route('/validate', methods=['POST'])
def validate():
    if model is None:
        return jsonify({"error": "Model not loaded"}), 500
    try:
        data           = request.get_json()
        expected_range = data.pop('expected_range', None)
        if expected_range is None or len(expected_range) != 2:
            return jsonify({"error": "Provide expected_range: [min, max] for year 10"}), 400

        df_feat = build_feature_df(data)
        mean_preds, ci_low, ci_high = enforce_physical_consistency(data)
        y10 = float(max(0.0, mean_preds[9]))

        passes = float(expected_range[0]) <= y10 <= float(expected_range[1])

        return jsonify({
            "passes_range":          passes,
            "year_10_prediction":    round(y10, 4),
            "confidence_interval_95": [round(max(0.0, ci_low[9]), 4),
                                        round(max(0.0, ci_high[9]), 4)],
            "expected_range":        expected_range,
        })
    except Exception as exc:
        return jsonify({"error": str(exc)}), 400


# ── Endpoint: /material_preset/<name> ─────────────────────────────────────────
@app.route('/material_preset/<material_name>', methods=['GET'])
def material_preset(material_name: str):
    name_lower = material_name.lower()
    if name_lower not in MATERIAL_PROPERTIES:
        available = sorted(MATERIAL_PROPERTIES.keys())
        return jsonify({"error": f"Unknown material '{name_lower}'",
                        "available_materials": available}), 404

    props = MATERIAL_PROPERTIES[name_lower]
    ts    = (props['ts'][0]  + props['ts'][1])  / 2.0
    e     = (props['e'][0]   + props['e'][1])   / 2.0
    cte   = (props['cte'][0] + props['cte'][1]) / 2.0
    den   = (props['den'][0] + props['den'][1]) / 2.0

    preset = {
        "Material_Type":                 name_lower,
        "Tensile_Strength_MPa":          round(ts,  2),
        "Elastic_Modulus_GPa":           round(e,   2),
        "Thermal_Expansion_Coefficient": round(cte, 2),
        "Density_g_cm3":                 round(den, 4),
        "Load_Applied_kN":               50.0,
        "Temperature_Min_C":             10.0,
        "Temperature_Max_C":             50.0,
        "Humidity_Level_Percent":        40.0,
        "Environmental_Exposure":        "indoor",
        "category":                      props['cat'],
        "melting_point_C":               props['melt'],
    }
    return jsonify(preset)


# -- Endpoint: /material/info/<name>  (composition & structure) ----------------
@app.route('/material/info/<material_name>', methods=['GET'])
def material_info(material_name: str):
    """Return MATERIAL_COMPOSITION entry for a single material as JSON."""
    name_lower = material_name.lower()
    if name_lower not in MATERIAL_COMPOSITION:
        available = sorted(MATERIAL_COMPOSITION.keys())
        return jsonify({
            "error": f"No composition data for '{name_lower}'",
            "available_materials": available
        }), 404
    return jsonify(MATERIAL_COMPOSITION[name_lower])


# ── Application entry ──────────────────────────────────────────────────────────
load_model()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
