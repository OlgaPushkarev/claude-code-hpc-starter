---
name: visualization
description: Use when writing any plotting code (matplotlib, seaborn, scanpy.pl), making heatmaps, clustermaps, box, violin, bar or scatter plots, choosing colors or palettes, or saving figures
---

# SKILL: Data Visualization

## Overview
Guidelines for creating publication-quality, informative, and reproducible visualizations.

## Core Principles

### Transparency Requirements
**Every plot must be accompanied by:**
1. The code that produced it. Use if statement for saving plots: `if save_plots:`. Save both .pdf and .png for every figure.
2. A `.tsv` of the plotted values saved alongside: `analysis/<name>/plots/<stem>_data.tsv`
3. Clear labels and legends
4. Appropriate statistical annotations


### Quality Standards
- Publication-quality figures
- Consistent styling across project
- Accessible color schemes
- Appropriate plot types for data
- Clear, informative labels

## Python Visualization Setup

### Library Usage
- Use `matplotlib` / `seaborn` for custom figures
- Use `scanpy.pl` for standard single-cell plots
- Create heatmaps and clustermaps with seaborn

### Default Style Configuration
```python
import matplotlib.pyplot as plt
import matplotlib as mpl

# Remove top and right spines
mpl.rcParams["axes.spines.top"] = False
mpl.rcParams["axes.spines.right"] = False

# Font sizes (minimum 14 for every text element, including annotations)
mpl.rcParams["font.size"] = 14
mpl.rcParams["axes.labelsize"] = 14
mpl.rcParams["axes.titlesize"] = 14
mpl.rcParams["xtick.labelsize"] = 14
mpl.rcParams["ytick.labelsize"] = 14
mpl.rcParams["legend.fontsize"] = 14

# Figure quality
mpl.rcParams["figure.dpi"] = 100
mpl.rcParams["savefig.dpi"] = 300
mpl.rcParams["savefig.bbox"] = "tight"
mpl.rcParams["savefig.transparent"] = True
```

## Figure Creation Pattern

### Preferred style
- For box plots, violing plots, or other visualizations where x range in smaller than y axis range, use figsize=(3, 5) or similar. Otherwise prefer square plots. Use the following style when plotting: `fig, axes = plt.subplots(n, m, figsize=(width, height))`.
- Add number of observations as n=X, preferably in the upper right corner (if no everlap with the points), or add to the title

### Axis Labels
- Use descriptive labels with units: "Gene expression (log2 TPM)"
- Don't rotate the x labels unless they are long
- Don't use dashes or pipes in axis labels or figure titles, use "," or ";" instead
- Capitalize appropriately
- Avoid abbreviations unless standard

### Titles
- Informative but concise
- Include key context
- Can be omitted if figure caption is sufficient
- Don't use fig.close() or any closing of figures to maintain intereactive functionality

### Define color palettes at the top of script:
For categories, if only two, use light gray and dark gray: `category_colors = {"group1": "#CCCCCC", "group2": "#404040"}` (e.g. not significant / significant, control / test)
For single colored plots, use "gray" or "lightgray" colors.

### For continuous data
cmap_positive = "Blues"  # or "Blues_r"
cmap_diverging = "bwr"

For ranges of same sign (all ≥0 or all ≤0):
- Use Blues or Blues_r
- Use Reds for intensity/heat

For ranges spanning negative and positive values:
- Use bwr (blue-white-red)
- Blue for negative values
- Red for positive values
- Ensure white corresponds to zero
- Set center=0 in seaborn heatmaps

Color accessibility:
- Avoid red-green combinations
- Consider colorblind-friendly palettes

## Plot-Specific Guidelines
Create heatmaps and clustermaps with `import seaborn as sns`

### Clustermaps
```python
sns.clustermap(
    data,
    method="ward",  # Always use ward linkage
    cmap="Blues",   # Or appropriate colormap
    center=0,       # If diverging
    # ... other params
)
```

### Heatmaps
```python
sns.heatmap(
    data,
    cmap="Blues",
    center=0,  # If diverging
    square=True,
    # ... other params
)
```

### Scatter Plots
- Label axes clearly
- Include legend when showing groups
- Consider alpha transparency for overlapping points
- Add regression lines if showing correlation, add text showing appropriate stats on the plot

### Bar Plots
- Include error bars when showing means
- Sort bars logically (by decreasing/increasing value, alphabetically, or custom order)
- Use horizontal bars for long labels
- Add value labels if helpful

### Box/Violin Plots
- Show individual points, and jitter them
- make sure both points and the box/violin shape is visible
- Include statistical annotations (p-values)
- Show median as a black line
- At the top of each element, add text specifying the median value alongside the number of points