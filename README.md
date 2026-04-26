# Lockdown Recovery Matrix Source Code

This repository contains the source code and selected data table used to reproduce the matrix heatmap in COMP4037 Research Methods Coursework 2.

## Files

* `plot\_recovery\_matrix.py` — Python script for generating the heatmap.
* `selected\_recovery\_categories.csv` — selected diagnosis categories and calculated percentage changes used in the figure.
* `requirements.txt` — Python packages required to run the script.

## How to run

```bash
pip install -r requirements.txt
python plot\_recovery\_matrix.py
```

The script outputs:

```text
lockdown\_recovery\_matrix.png
```

## AI assistance statement

AI assistance was used to support Python code drafting, debugging, and visual layout refinement. 

## Data preparation summary

The selected CSV was prepared from the Primary Diagnosis Summary sheets for 2019–20, 2020–21, 2021–22, and 2023–24. Percentage changes were calculated relative to the 2019–20 baseline.

