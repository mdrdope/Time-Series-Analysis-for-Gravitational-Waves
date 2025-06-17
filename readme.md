# Gravitational Wave Analysis and Bayesian Parameter Estimation  
This project performs Bayesian parameter estimation for gravitational wave signals detected by LIGO-Virgo interferometers. The analysis includes likelihood computation, multiprocessing-enabled sampling, and comprehensive visualization of posterior distributions and sky localization.

✅ `gw_likelihood.py`: Custom gravitational wave likelihood module for bilby framework  
✅ Jupyter notebooks for complete analysis pipeline and data visualization  
✅ Multi-detector analysis support (H1, L1, V1)  
✅ Advanced sky localization and distance measurement capabilities  
✅ Reproducible results with comprehensive output visualization  


# Folder and File Structure
Below is the tree structure of the project:

## Whole structure
```plaintext
ym432/
├── data/
├── GW_DistFit/
├── GW_DistFit_HLV/
├── report/
├── .gitignore
├── A5_GRW_Coursework.pdf
├── a5_pipeline.ipynb
├── gw_likelihood.py
├── plot_raw_data.ipynb
├── readme.md
└── requirements.txt
```

Description:
- `a5_pipeline.ipynb`: Main coursework notebook containing the complete gravitational wave analysis workflow
- `plot_raw_data.ipynb`: Data visualization notebook for strain and PSD plotting  
- `gw_likelihood.py`: Custom likelihood implementation with multiprocessing support for bilby
- `A5_GRW_Coursework.pdf`: Course specification and assignment requirements
- `requirements.txt`: Python package dependencies


## Data Directory
```plaintext
data/
├── H1_psd.txt
├── H1_strain.txt
├── L1_psd.txt
├── L1_strain.txt
├── V1_psd.txt
├── V1_strain.txt
├── mock_galaxy_catalog.txt
└── waveform.txt
```

Description:
- `H1_strain.txt`, `L1_strain.txt`, `V1_strain.txt`: Frequency-domain strain data for Hanford H1, Livingston L1, and Virgo V1 detectors
- `H1_psd.txt`, `L1_psd.txt`, `V1_psd.txt`: Power spectral density data for noise characterization
- `waveform.txt`: Theoretical gravitational waveform template (h+ and hx polarizations)
- `mock_galaxy_catalog.txt`: Mock galaxy catalog with positions (RA/Dec) and redshifts for host galaxy analysis


## Report
```plaintext
report/
└── A5_Gravitational_Wave_Coursework_ym432.pdf
```

Description:
- `A5_Gravitational_Wave_Coursework_ym432.pdf`: Final coursework report


## Analysis Results - Two-Detector (H1L1)
```plaintext
GW_DistFit/
├── H1L1_5D_checkpoint_run.png
├── H1L1_5D_checkpoint_stats.png
├── H1L1_5D_checkpoint_trace.png
├── H1L1_5D_checkpoint_trace_unit.png
├── H1L1_5D_corner.png
├── H1L1_5D_DL_posterior_enhanced.png
├── H1L1_5D_dynesty.pickle
├── H1L1_5D.log
├── H1L1_5D_result.json
├── H1L1_5D_resume.pickle
└── H1L1_5D_skymap_posterior.png
```

Description:
- `H1L1_5D_corner.png`: Corner plot showing 5D posterior distributions
- `H1L1_5D_DL_posterior_enhanced.png`: Enhanced luminosity distance posterior distribution
- `H1L1_5D_skymap_posterior.png`: Sky localization probability map
- `H1L1_5D_checkpoint_*.png`: Nested sampling convergence diagnostics and run statistics
- `H1L1_5D_result.json`: Complete Bayesian analysis results including posterior samples
- `H1L1_5D_dynesty.pickle`: Pickled dynesty sampler state for analysis resumption
- `H1L1_5D_resume.pickle`: Resume file for interrupted sampling runs
- `H1L1_5D.log`: Detailed analysis log file


## Analysis Results - Three-Detector (H1L1V1)
```plaintext
GW_DistFit_HLV/
├── H1L1V1_5D_checkpoint_run.png
├── H1L1V1_5D_checkpoint_stats.png
├── H1L1V1_5D_checkpoint_trace.png
├── H1L1V1_5D_checkpoint_trace_unit.png
├── H1L1V1_5D_corner.png
├── H1L1V1_5D_DL_posterior_HLV.png
├── H1L1V1_5D_dynesty.pickle
├── H1L1V1_5D_result.json
├── H1L1V1_5D_resume.pickle
└── H1L1V1_5D_skymap_HLV.png
```

Description:
- `H1L1V1_5D_corner.png`: Three-detector corner plot with improved parameter constraints
- `H1L1V1_5D_DL_posterior_HLV.png`: Luminosity distance posterior for H1L1V1 network
- `H1L1V1_5D_skymap_HLV.png`: Enhanced sky localization using three-detector network
- `H1L1V1_5D_checkpoint_*.png`: Convergence diagnostics for three-detector analysis
- `H1L1V1_5D_result.json`: Complete three-detector Bayesian inference results
- `H1L1V1_5D_dynesty.pickle`: Three-detector sampler state
- `H1L1V1_5D_resume.pickle`: Resume capability for three-detector runs


## Core Module
```plaintext
gw_likelihood.py
├── GWSimpleLikelihood class
├── GWNoiseLikelihood class  
└── compute_lnZ0 function
```

Description:
- `GWSimpleLikelihood`: Custom bilby likelihood class supporting multi-detector gravitational wave analysis
- `compute_lnZ0`: Utility function for computing noise evidence


## Dependencies
```plaintext
requirements.txt
├── bilby (Bayesian inference library)

├── gwpy (Gravitational Wave Python)
├── ipywidgets (Jupyter notebook widgets)
├── cartopy (Cartographic projections)
└── PyWavelets (Wavelet transforms)
```


# Environment Setup

1. **Using Conda**:

   - Navigate to the project directory:
     ```bash
     cd ym432
     ```

   - Create a virtual environment:
     ```bash
     conda create -n gw_analysis python=3.10 -y
     ```

   - Activate the virtual environment:
     ```bash
     conda activate gw_analysis
     ```


   - Install Python dependencies:
     ```bash
     pip install bilby gwpy ipywidgets PyWavelets cartopy jupyter
     ```

2. **Select the Environment in Your Notebook**:
   - In your Jupyter Notebook interface, ensure that you select `gw_analysis` as the active kernel


# Analysis Pipeline

## Data Visualization (`plot_raw_data.ipynb`)
1. **Strain Data Plots**: Visualize frequency-domain strain for all detectors
2. **PSD Analysis**: Plot power spectral density curves  
3. **Waveform Templates**: Display theoretical h+ and hx polarizations
4. **Galaxy Catalog**: Visualize mock galaxy distribution for host identification

## Main Workflow (`a5_pipeline.ipynb`)
1. **Data Loading**: Import strain and PSD data for H1, L1, V1 detectors
2. **Waveform Template**: Load theoretical gravitational wave template  
3. **Likelihood Setup**: Initialize custom GWSimpleLikelihood with detector configurations
4. **Prior Definition**: Set up prior distributions for physical parameters
5. **Bayesian Sampling**: Perform nested sampling using dynesty
6. **Results Analysis**: Generate corner plots, sky maps, and posterior summaries
7. **Multi-detector Comparison**: Compare H1L1 vs H1L1V1 network performance


# Notes
- Some analysis cells may require significant computational time (marked with warnings in notebooks)


# License
This project is part of academic coursework for gravitational wave data analysis. All code and analysis methods follow standard practices in the gravitational wave astronomy community.
