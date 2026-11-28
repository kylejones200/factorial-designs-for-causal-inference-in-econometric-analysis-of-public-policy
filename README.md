# Factorial Designs for Causal Inference in Econometric Analysis of Public Policy

Companion code for the Medium article. A 2×2 factorial ANOVA tests whether US rail employment differs by season (Winter, Summer) and economic period (Pre-, Post-Recession), and whether the seasonal pattern changed after the recession.

```bash
pip install -r requirements.txt
python main.py      # prints cell means and the ANOVA table, writes figures/rail_interaction_plot.png
pytest
```

Data: `data/rail_factorial_data.csv`, 24 monthly observations (6 per cell). The same file is served at `https://raw.githubusercontent.com/kylejones200/time_series/main/rail_factorial_data.csv`.

Result: Period F = 1,096 (p < 0.001); Season F = 0.40 (p = 0.54); interaction F = 4.15 (p = 0.055).
