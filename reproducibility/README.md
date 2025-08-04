# Tripartite Convergence to k=3: Reproducibility Package

This directory contains complete reproducibility materials for the paper "Tripartite Convergence to k=3: Mathematical Necessity from Independent Frameworks".

## File Structure

```
reproducibility/
├── README.md                    # This documentation
├── run_all.py                  # One-click execution of all analyses
├── requirements.txt            # Python dependencies
├── data/                       # Authentic lattice QCD data
│   ├── su3_glueballs_authentic.csv
│   ├── su4_spectrum_authentic.csv
│   ├── su5_spectrum_authentic.csv
│   └── DATA_SOURCE_README.md
├── scripts/                    # Analysis scripts
│   ├── plot_glueball_authentic.py      # Main figure generation
│   ├── generate_tripartite_figure.py   # Tripartite convergence visualization
│   ├── extract_authentic_data.py       # Data extraction utilities
│   ├── enhanced_prediction_validation.py  # Prediction validation
│   ├── verify_figures.py               # Figure verification
│   ├── integration_analysis.py         # Integration analysis
│   └── script_distribution_analysis.py # Distribution analysis
└── outputs/                    # Generated results
    ├── *.pdf                   # Generated figures
    └── *.png                   # Generated figures
```

## Data Sources

All data comes from peer-reviewed research:
- **SU(3) Glueball Masses**: Athenodorou & Teper (2020), arXiv:2007.06422v2
- **Supporting Data**: Morningstar & Peardon (1999), arXiv:hep-lat/9901004v2
- **Large-Nc Extrapolation**: Chen et al. (2005), arXiv:hep-lat/0510074v1

## Quick Start

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run All Analyses**:
   ```bash
   python run_all.py
   ```

3. **Run Individual Analysis**:
   ```bash
   cd scripts
   python plot_glueball_authentic.py
   ```

## Output Files

After execution, the `outputs/` directory will contain:
- `authentic_glueball_scaling.pdf` - Authentic glueball mass scaling analysis
- `glueball_compare_authentic.pdf` - Theory vs experimental data comparison
- `tripartite_convergence.png` - Tripartite convergence demonstration

## Validation Results

Key validation outcomes:
1. k=3 theoretical predictions agree with authentic lattice QCD data within 1σ
2. Three independent mathematical frameworks converge to identical results
3. Glueball mass scaling follows theoretical expectations

## Academic Integrity Statement

- All data sources are explicitly cited and attributed
- Uses authentic lattice QCD calculation results
- Includes complete error analysis and confidence assessments
- Provides fully reproducible computational code

## Contact Information

For questions, please refer to the main paper or contact the authors.

---
Generated for: "Tripartite Convergence to k=3: Mathematical Necessity from Independent Frameworks"
Date: August 4, 2025
