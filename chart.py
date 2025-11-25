# chart.py
# Author: 24f1002781@ds.study.iitm.ac.in

import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Set Seaborn style for professional look
sns.set_style("whitegrid")
sns.set_context("talk")

# Generate synthetic, realistic customer engagement data
np.random.seed(42)
n_samples = 200
data = {
    'Website_Visits': np.random.poisson(120, n_samples),
    'Email_Clicks': np.random.poisson(40, n_samples) + np.random.randint(-10, 10, n_samples),
    'App_Opens': np.random.poisson(60, n_samples) + np.random.randint(-15, 20, n_samples),
    'In_Store_Visits': np.random.poisson(20, n_samples),
    'Loyalty_Activations': np.random.binomial(1, 0.25, n_samples) + np.random.poisson(3, n_samples),
    'Support_Interactions': np.random.poisson(5, n_samples) + np.random.randint(-2, 3, n_samples)
}
df = pd.DataFrame(data)

# Compute correlation matrix
corr = df.corr()

# Create a Seaborn heatmap with professional settings
plt.figure(figsize=(8, 8))  # 8 inches x 64 dpi = 512px
ax = sns.heatmap(
    corr, 
    annot=True, 
    fmt=".2f", 
    cmap="RdYlGn", 
    linewidths=0.7, 
    linecolor='gray', 
    cbar_kws={"shrink": 0.8, "label": "Correlation"}
)
plt.title("Customer Engagement Metrics Correlation", fontsize=18, pad=18)
plt.xticks(rotation=30, fontsize=12)
plt.yticks(rotation=0, fontsize=12)
plt.tight_layout()

# Save the chart as 512x512 PNG, publication-ready
plt.savefig("chart.png", dpi=64, bbox_inches="tight")
plt.close()
