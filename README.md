Droplet Size Analysis from Spray Images

A Python-based image processing and data analysis pipeline for quantifying droplet size distributions from spray images.
This repository provides tools to detect droplets, compute geometric properties, and generate statistically meaningful spray metrics such as Sauter Mean Diameter (D32) and volume-based distributions.

Features
  📷 Image-based droplet detection using OpenCV
  🔍 Contour-based segmentation and filtering
  📏 Diameter and area computation
  📊 Statistical analysis:  D10, D30, D32 (SMD), D43
  Droplet size histograms (number-based)
  Volume-weighted distributions
  Cumulative distribution (CDF)
  📁 Export results to CSV


Installation
  Clone the repository:
    git clone https://github.com/your-username/droplet-analysis.git
    cd droplet-analysis

Install dependencies:
  pip install -r requirements.txt
  
Required packages:
  numpy
  opencv-python
  pandas
  matplotlib
