
# Solar Suitability Assessment Platform (GIS Module)

This repository contains the GIS-based solar suitability analysis module, which is part of an integrated project that combines Geographic Information Systems (GIS) and IoT for optimized solar energy deployment.

## 📌 Overview

The GIS module evaluates the solar energy potential of a location by processing environmental raster datasets and computing a Solar Suitability Index (SSI). It uses Multi-Criteria Decision Analysis (MCDA) techniques with weights derived from Analytical Hierarchy Process (AHP).

## 🗂️ Features

- Load and process GeoTIFF raster files (GHI, DNI, DIF, Temperature, Elevation, PVOUT)
- Normalize and resample raster layers
- Compute weighted Solar Suitability Index
- Export raster map and generate heatmap image
- Streamlit-based web interface for location-based SSI querying

## 🛠️ Technologies Used

- Python 3.10+
- Rasterio
- NumPy
- Pandas
- Streamlit
- PIL
- Geopy

## 🚀 Getting Started

1. Clone this repository.
2. Ensure Python and all dependencies are installed:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the Streamlit web app:
   ```bash
   streamlit run app.py
   ```

## 📍 Functionality

- Enter a city or coordinates in the web UI
- System geocodes the input and extracts SSI from the processed raster
- Displays categorized result with heatmap overlay

## 📁 File Structure

- `app.py` - Streamlit web interface for querying SSI
- `Suitability_Map.ipynb` - Jupyter notebook for raster processing
- `data/` - Folder for storing raster GeoTIFFs (not included due to size)
- `outputs/` - Folder containing generated heatmap images

## 👨‍💻 Authors

- Likith K R
- Chirag S
- Dhanush R A
- Kruthika K

## 📝 License

This project is part of an academic submission and patent pending.
