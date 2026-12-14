import os
import json
import joblib
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
from train_model import generate_synthetic_data

def evaluate_per_material():
    out_dir = "model/per_material_evaluation"
    os.makedirs(out_dir, exist_ok=True)
    
    print("Loading model...")
    try:
        model = joblib.load('model/deformation_model.pkl')
    except Exception as e:
        print(f"Model not found. Run train_model.py first. Error: {e}")
        return

    # Generate an evaluation dataset
    # IMPORTANT: generate_synthetic_data() used to hard-code seed=42, which is
    # the exact seed train_model.py trains on. Calling it again with the same
    # seed reproduces most of the same rows (same per-material loop, same
    # draw order) — i.e. this was scoring the model on memorized training
    # data, not a held-out set. Using a different seed here guarantees a
    # genuinely unseen evaluation set.
    print("Generating evaluation dataset...")
    df = generate_synthetic_data(num_samples_per_mat=50, noise_level=0.05, seed=20260823)
    
    target_cols = [f'deformation_year_{i}' for i in range(1, 11)]
    feature_cols = [c for c in df.columns if c not in target_cols and c not in ['Material_Type', 'Category']]
    
    X = df[feature_cols]
    y = df[target_cols]
    
    print("Predicting...")
    y_pred = model.predict(X)
    # Match production: app.py/compare_materials.py enforce that deformation
    # cannot decrease year-over-year. Apply the same correction here so the
    # reported R2/RMSE/MAE reflect the curves users actually see, not the
    # model's raw (occasionally non-monotonic) output.
    y_pred = np.maximum.accumulate(y_pred, axis=1)
    
    materials = df['Material_Type'].unique()
    results = []
    
    print("Computing metrics per material...")
    for mat in materials:
        idx = df['Material_Type'] == mat
        y_true_mat = y[idx].values
        y_pred_mat = y_pred[idx]
        
        rmse = np.sqrt(mean_squared_error(y_true_mat, y_pred_mat))
        mae = mean_absolute_error(y_true_mat, y_pred_mat)
        
        # R2 can be undefined if variance is 0, handle gracefully
        try:
            r2 = r2_score(y_true_mat, y_pred_mat)
        except:
            r2 = np.nan
            
        results.append({
            'Material': mat,
            'Category': df[idx]['Category'].iloc[0],
            'RMSE': rmse,
            'MAE': mae,
            'R2': r2
        })
        
        # Plot predicted vs actual for year 10 for a visual check
        plt.figure(figsize=(6, 4))
        plt.scatter(y_true_mat[:, 9], y_pred_mat[:, 9], alpha=0.5, label='Predictions')
        
        # Uncertainty bands (95% CI pseudo-bound based on RMSE)
        min_val = min(y_true_mat[:, 9].min(), y_pred_mat[:, 9].min())
        max_val = max(y_true_mat[:, 9].max(), y_pred_mat[:, 9].max())
        plt.plot([min_val, max_val], [min_val, max_val], 'r--', label='Perfect Fit')
        plt.fill_between([min_val, max_val], [min_val - 1.96*rmse, max_val - 1.96*rmse], 
                         [min_val + 1.96*rmse, max_val + 1.96*rmse], color='red', alpha=0.1, label='95% Error Bound')
        
        plt.title(f"{mat} - Year 10 Deformation")
        plt.xlabel("Actual Deformation (%)")
        plt.ylabel("Predicted Deformation (%)")
        plt.legend()
        plt.tight_layout()
        plt.savefig(os.path.join(out_dir, f"{mat}_yr10.png"))
        plt.close()

    results_df = pd.DataFrame(results)
    results_df.to_csv(os.path.join(out_dir, 'per_material_metrics.csv'), index=False)
    
    print("Done! Check model/per_material_evaluation/ for results.")
    
if __name__ == "__main__":
    evaluate_per_material()
