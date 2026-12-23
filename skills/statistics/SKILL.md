---
name: statistics
description: Use when choosing or running statistical tests, computing p-values, FDR, q-values or effect sizes, comparing groups, interpreting analysis results, or writing CONCLUSIONS.txt
---

# SKILL: Statistical Analysis

## Overview
Guidelines for rigorous, transparent, and reproducible statistical analysis.

## Scientific Rigor Principles

### Critical Evaluation
- Be fair and critical in all conclusions
- Only make claims supported by sufficient evidence
- Clearly distinguish between:
  - Observed patterns
  - Statistical significance
  - Causal relationships
  - Speculative interpretations
- Flag assumptions and limitations

### Quality Standards
- Highlight uncertainties
- Document edge cases
- Question preliminary findings
- Suggest validation approaches

## Statistical Testing

### Test Selection
1. **Choose appropriate tests** based on:
   - Data distribution
   - Sample size
   - Independence assumptions
   - Type of comparison

2. **Default to non-parametric tests** when:
   - Distribution is unknown or non-normal
   - Sample size is small
   - Data contains outliers
   - Examples: Mann-Whitney U instead of t-test, Kruskal-Wallis instead of ANOVA

3. **Document your choice**:
   - Explain why a specific test was selected
   - State assumptions being made
   - Reference statistical literature if needed

### Multiple Testing Correction

**Always apply correction when performing multiple hypothesis tests:**

1. **Choose correction method**:
   - Bonferroni: Conservative, use for small number of tests
   - Benjamini-Hochberg (FDR): Less conservative, controls false discovery rate
   - Holm-Bonferroni: Step-down procedure, more powerful than Bonferroni

2. **Report both p-values**:
   - Raw p-values in one column
   - Corrected p-values in separate column
   - Clearly label which is which

3. **Filter on corrected p-values**:
   - Use corrected p-values for significance calls
   - Default threshold: 0.05
   - Document if using different threshold

### Effect Sizes
- Always report effect sizes alongside p-values
- Use appropriate measures (Cohen's d, odds ratio, correlation coefficient, etc.)
- Interpret both statistical and practical significance

## Data Validation

### Data Integrity Checks
- Check for missing values and document handling strategy
- Identify and investigate outliers
- Verify data types are correct
- Check for duplicates
- Validate ranges and distributions

### Assumption Validation
- **Normality**: Test with Shapiro-Wilk or Q-Q plots
- **Independence**: Verify samples are independent
- **Homoscedasticity**: Check equal variances (Levene's test)
- **Sample size**: Ensure adequate power
- Document when assumptions are violated

### Cross-Validation
- Validate results with alternative methods when possible
- Compare with baseline or published results
- Use bootstrapping for uncertainty estimation
- Perform sensitivity analyses

## Analysis Documentation

### Statistical Assumptions
Document in README or `docs/`:
- Distribution assumptions for each test
- Independence requirements
- Sample size considerations
- Any violated assumptions and mitigation strategies

### Parameter Justification
Explain choices for:
- Significance thresholds (why 0.05 or other)
- Correction methods
- Outlier definitions
- Binning or discretization strategies
- Transformations applied

### Methodological Transparency
For complex analyses, document:
- Step-by-step procedure
- Rationale for each step
- Alternative approaches considered
- Known limitations

## Data Transparency

### Save All Statistical Results
- Raw p-values
- Corrected p-values
- Effect sizes
- Confidence intervals
- Test statistics
- Sample sizes

### Supplementary Tables
For complex transformations beyond log, sqrt, or simple linear scaling:
- Save transformed values as `analysis/<name>/tables/<stem>_supp_table.tsv`
- Include clear column headers
- Document transformations in README

### Comparison Data
When comparing groups:
- Save summary statistics for each group
- Include all test results
- Document which groups were compared

## Analysis Workflow

### 1. Exploratory Data Analysis
- Visualize distributions
- Identify patterns and outliers
- Check assumptions
- Generate hypotheses

### 2. Statistical Testing
- Select appropriate tests
- Apply corrections for multiple testing
- Calculate effect sizes
- Check robustness

### 3. Validation
- Cross-validate findings
- Test sensitivity to parameters
- Compare alternative methods
- Check for confounders

### 4. Documentation
- Summarize key findings
- Document all statistical choices
- Save all results as tables
- Create conclusions file

## Conclusions & Reporting

### Analysis Conclusions File
At the end of each analysis, create `CONCLUSIONS.txt` with:

1. **Summary of Findings**:
   - Key statistical results
   - Effect sizes and confidence intervals
   - Biological interpretation

2. **Limitations**:
   - Violated assumptions
   - Potential confounders
   - Sample size limitations
   - Caveats in interpretation

3. **Suggested Hypotheses**:
   - New questions raised
   - Patterns requiring explanation
   - Unexpected findings

4. **Potential Next Steps**:
   - Additional analyses needed
   - Validation experiments
   - Alternative approaches to try

### Claims & Evidence
**Only make claims when evidence supports them:**
- Avoid overinterpreting trends
- Don't claim causation from correlation
- Distinguish "significant" from "meaningful"
- Acknowledge uncertainty
- Present alternative explanations

## Testing Strategy

### Unit Tests for Statistical Functions
- Test statistical functions with known outcomes
- Verify calculations against reference implementations
- Check edge cases (empty data, single value, ties, etc.)

### Integration Tests
- Test full analysis pipeline
- Verify results are reproducible
- Check that outputs match expected format

### Validation Against Known Results
- Compare with published results when available
- Use simulation data with known properties
- Validate against alternative software

## Checkpoints for Verification

Before finalizing statistical analysis:
- [ ] Test selection justified and documented
- [ ] Assumptions checked and violations noted
- [ ] Multiple testing correction applied where needed
- [ ] Both raw and corrected p-values reported
- [ ] Effect sizes calculated and reported
- [ ] Sample sizes documented
- [ ] Results validated with alternative methods
- [ ] All statistical tables saved
- [ ] Conclusions clearly state limitations
- [ ] Claims are supported by evidence
- [ ] Next steps identified

## Common Pitfalls to Avoid

- P-hacking (trying multiple tests until one is significant)
- Cherry-picking significant results
- Ignoring multiple testing correction
- Confusing correlation with causation
- Over-interpreting marginal p-values (p ≈ 0.05)
- Ignoring effect sizes
- Not checking assumptions
- Claiming "no difference" from non-significant result (absence of evidence ≠ evidence of absence)

## Key Principles

- **Rigor**: Follow statistical best practices
- **Transparency**: Document all choices
- **Reproducibility**: Enable verification
- **Honesty**: Report limitations and uncertainties
- **Skepticism**: Question findings and seek validation