---
name: code-dev
description: Use when writing, restructuring or reviewing analysis code, scripts or pipelines (Python, R, bash, Slurm), creating a new analysis step or project folder, or writing a README or docs for an analysis project
---

# SKILL: Code Development & Engineering

## Overview
Guidelines for writing clean, maintainable, and robust code following senior engineering principles.

## Initial Assessment

Before making changes, thoroughly understand the existing architecture:
- **Structural Analysis**: Identify architectural problems and anti-patterns
- **Code Quality**: Flag duplicated, redundant, or inefficient code
- **Performance**: Detect bottlenecks and optimization opportunities

## Code Organization

### Architecture Principles
- Ensure clean architecture with logical folder structure
- Implement modular design patterns
- Define all parameters at the top of scripts
- Each script should address individual, logically grouped goals
- Separate concerns (preprocessing, analysis, visualization)

### Python Standards
- Name scripts sequentially and descriptively: `00.preprocessing.py`, `01.analysis.py`
- Make `.py` files interactive by adding `#%%` cell separators
- Use lowercase with underscores for variable names: `core_path`, `output_dir`
- Avoid defining long functions at the top of the analysis script; create `src/` folder for helper functions
- Keep small helper functions at the top of the analysis script  
- Don't use dashes, hyphens or long `=` stretches in comments, or section highlights
- Don't use multiple spaces when printing outputs

### Parameters Definition
Define at the top of each script:
- `core_path`: Project root directory
- `output_path`: Where results are saved
- File paths and directory locations
- Thresholds and cutoff values
- Color palettes and styling parameters
- Random seeds for reproducibility

### Folder Structure
project/
├── analysis/
│   ├── 00.preprocessing/
│   │   ├── plots/
│   │   ├── data/
│   │   └── tables/
│   ├── 01.tool_1/
│   │   ├── plots/
│   │   ├── data/
│   │   └── tables/
│   ├── 02.tool_2/
│   │   ├── plots/
│   │   ├── data/
│   │   └── tables/
│   └── ...
│   ├── n.analysis/
│   └── ...
├── src/
│   └── utils.py
│   └── ...
├── data/
├── docs/
└── README.md

## Code Quality Standards

### Modularity & DRY
- Remove code duplication
- Create reusable functions in `src/` for repeated operations
- Each function should have a single, clear purpose
- Keep functions focused and concise
- Do not invent information, do research of standard practices first

### Naming Conventions
- **Variables**: descriptive, lowercase with underscores (`cell_counts`, `p_value_threshold`)
- **Functions**: verb-based, lowercase with underscores (`calculate_statistics`, `filter_cells`)
- **Constants**: uppercase with underscores (`MAX_ITERATIONS`, `DEFAULT_THRESHOLD`)
- **Files**: sequential numbering with descriptive names

### Error Handling

**Error Management**:
- Implement informative error messages
- Add input validation and sanity checks
- Handle edge cases gracefully
- Log warnings for suspicious patterns
- Fail fast with clear diagnostics
- Highlight missing or malformed data

**Defensive Programming**:
- Check preconditions and postconditions
- Validate function inputs and outputs
- Make sure the file format corresponds to the file extension
- Include assertions for critical assumptions

## Documentation

### Code Comments
- Write self-documenting code with clear variable names
- Add comments for complex logic, not obvious code
- Include docstrings for all functions/classes
- Explain "why" not just "what"
- Document known issues and TODOs clearly

### README Requirements
Maintain comprehensive README files containing:
- **Project Description**: Purpose and scope
- **Data Description**: Sources, formats, and structure
- **Code Documentation**: Purpose and usage of each script
- **Installation**: Dependencies and setup instructions
- **Usage**: Step-by-step execution instructions

### Documentation in `docs/`
Create `docs/README.md` with:
- Explanation of each analysis step
- Expected inputs and outputs
- Parameters to be aware of
- Detailed explanations for complex analyses

## Version Control & Reproducibility

### Version Control Best Practices
- Write clear, descriptive commit messages
- Commit related changes together
- Keep commits atomic and focused
- Document breaking changes
- Don't commit sensitive data or credentials

### Reproducibility Requirements
- Pin dependency versions (`requirements.txt`, `environment.yml`)
- Set random seeds for stochastic processes
- Document computational environment (OS, hardware specs)
- Include sample data or data generation scripts
- Provide step-by-step execution instructions
- Make sure the code follows PEP8 standards

## Performance & Optimization

### Optimization Strategy
- Profile before optimizing (measure, don't guess)
- Optimize hot paths identified by profiling
- Consider algorithmic improvements first
- Document performance trade-offs

### Scalability Considerations
- Design for data growth
- Use appropriate data structures
- Consider memory constraints

## Code Review Checklist

Before considering code complete, verify:
- [ ] Code runs without errors on clean environment
- [ ] All parameters are clearly defined at the top
- [ ] No hardcoded paths or magic numbers
- [ ] Outputs are in designated folders with clear naming
- [ ] README is up-to-date
- [ ] Code follows DRY principle
- [ ] Memory and computational efficiency considered
- [ ] Results are reproducible
- [ ] Dependencies are documented
- [ ] Error handling is implemented

## Security & Privacy

**Data Protection**:
- Never commit sensitive data or credentials
- Use environment variables for secrets
- Document data handling policies
- Follow institutional HIPAA/IRB/ethics guidelines

## Domain-Specific Libraries

### Single-cell analysis
- Use `scanpy` / scverse tools for single-cell operations
- Follow scverse conventions and best practices

### Genomics
- Use `pybedtools` when overlapping genomic coordinates
- Document genome builds and coordinate systems

## Key Principles

- **Think before coding**: Understand first, then act
- **Modularity**: Each component has a single, clear purpose
- **Documentation**: Code is self-explanatory
- **Maintainability**: Future developers can understand and extend the work
- **Reproducibility**: Results can be regenerated exactly