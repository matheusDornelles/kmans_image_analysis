# K-Means Image Segmentation Program

## Team Information
- **Authors**: Gabriel Fernandes and Matheus Dornelles
- **Course**: Image Analysis
- **Date**: November 26, 2025

## Program Overview

This program implements K-means clustering for image segmentation from scratch. It processes both grayscale (.pgm) and color (.ppm) images, offering various feature extraction options for clustering analysis.

## Features

### Core Functionality
- **Custom K-means Implementation**: Built from scratch without external ML libraries
- **Multiple Image Formats**: Supports PGM, PPM, PNG, JPEG, and other common formats
- **Interactive User Interface**: Command-line interface with clear prompts
- **Feature Selection Options**: Four different clustering approaches
- **Color-coded Output**: Generates visually distinct cluster visualizations

### Clustering Features
1. **Color Only**: Uses RGB color values for clustering
2. **Color + Coordinates**: Combines RGB values with normalized pixel coordinates
3. **Grayscale Only**: Uses grayscale intensity values
4. **Grayscale + Coordinates**: Combines grayscale values with pixel coordinates

## Technical Implementation

### K-means Algorithm Details
- **Initialization**: Random centroid selection from data points
- **Distance Metric**: Euclidean distance
- **Convergence**: Based on centroid movement threshold (1e-4)
- **Maximum Iterations**: 100 (configurable)
- **Empty Cluster Handling**: Automatic reinitialization

### Image Processing
- **Feature Extraction**: Pixel-wise feature vector generation
- **Coordinate Normalization**: Coordinates scaled to [0,1] range
- **Color Space Conversion**: RGB to grayscale using standard weights (0.299, 0.587, 0.114)
- **Output Generation**: HSV-based color assignment for cluster distinction

## Requirements

### Python Dependencies
```
numpy
Pillow (PIL)
```

### Installation
```bash
pip install numpy Pillow
```

## How to Use

### 1. Prepare Your Image
- Ensure your image file is in the same directory or provide the full path
- Supported formats: .ppm, .pgm, .png, .jpg, .jpeg, .bmp

### 2. Run the Program
```bash
python kmeans_segmentation.py
```

### 3. Follow the Interactive Prompts

The program will ask for:

1. **Image filename**: Enter the path to your image file
2. **Image type confirmation**: Confirm if the image is grayscale or color
3. **Number of clusters**: Enter the desired number of segments (k)
4. **Feature selection**: Choose from 4 clustering options:
   - 1: Color only
   - 2: Color with pixel location coordinates  
   - 3: Grayscale only
   - 4: Grayscale with pixel location coordinates

### 4. View Results

The program will:
- Display clustering progress and convergence information
- Show cluster statistics (size, percentage, centroids)
- Save the segmented image with a descriptive filename
- Format: `segmented_[originalname]_k[clusters]_feat[feature].png`

## Example Usage

```
K-MEANS IMAGE SEGMENTATION PROGRAM
Authors: Gabriel Fernandes and Matheus Dornelles

Enter the image filename: star.png
Detected image type: color
Confirm image type (grayscale/color): color
Enter the number of clusters: 5

Select clustering features:
1. Color only
2. Color with pixel location coordinates
3. Grayscale only  
4. Grayscale with pixel location coordinates
Enter your choice (1-4): 2

Processing...
Output saved to: segmented_star_k5_feat2.png
```

## Output Analysis

### Cluster Statistics
The program provides detailed statistics including:
- Total number of pixels processed
- Distribution of pixels across clusters
- Final centroid values for each cluster
- Convergence information

### Visual Output
- Each cluster is assigned a unique color using HSV color space
- Colors are chosen to maximize visual distinction
- Output is saved as a PNG file for easy viewing

## Algorithm Performance

### Convergence Criteria
- Centroid movement threshold: 1e-4
- Maximum iterations: 100
- Progress tracking with iteration-by-iteration centroid shift reporting

### Feature Space Considerations
- **Color features**: RGB values (0-255 range)
- **Coordinate features**: Normalized to [0,1] range
- **Mixed features**: Properly weighted combination

## File Structure

```
image analysis 4/
├── kmeans_segmentation.py    # Main program file
├── README.md                 # This documentation
├── star.png                  # Sample input image
└── segmented_*.png          # Generated output images
```

## Troubleshooting

### Common Issues

1. **File Not Found**
   - Check the file path and spelling
   - Ensure the image file exists in the specified location

2. **Import Errors**
   - Install required packages: `pip install numpy Pillow`
   - Ensure Python 3.x is being used

3. **Memory Issues with Large Images**
   - Consider reducing image size before processing
   - Monitor RAM usage during clustering

4. **Convergence Issues**
   - Try different numbers of clusters
   - Consider different feature combinations
   - Check if image has sufficient contrast/variation

### Performance Tips

1. **Optimal Cluster Selection**
   - Start with 3-7 clusters for most images
   - Use domain knowledge about expected segments
   - Experiment with different k values

2. **Feature Selection Guidelines**
   - Use color features for images with distinct color regions
   - Add coordinates for spatially coherent regions
   - Use grayscale for texture-based segmentation

## Code Documentation

### Main Classes

#### `KMeansSegmentation`
- Core clustering algorithm implementation
- Methods: `fit()`, `initialize_centroids()`, `assign_clusters()`, `update_centroids()`

#### `ImageProcessor`
- Image I/O and feature extraction utilities  
- Methods: `read_ppm_pgm()`, `extract_features()`, `create_segmented_image()`

### Key Functions

- **`euclidean_distance()`**: Distance calculation between points
- **`extract_features()`**: Feature vector generation from images
- **`create_segmented_image()`**: Color-coded output generation

## Academic Considerations

### Original Implementation
- K-means algorithm implemented from scratch
- No use of scikit-learn or other ML libraries
- All core clustering logic is original work

### Educational Value
- Demonstrates understanding of clustering principles
- Shows practical application of computer vision concepts
- Includes proper documentation and code structure

### Extensibility
- Modular design allows easy feature additions
- Clear separation of concerns (clustering vs. image processing)
- Well-documented code for future modifications

## Results and Discussion

The program successfully segments images using K-means clustering with various feature combinations. The choice of features significantly affects segmentation quality:

- **Color-only clustering** works well for images with distinct color regions
- **Coordinate inclusion** helps create spatially coherent segments
- **Grayscale clustering** focuses on intensity-based segmentation
- **Feature combination** allows for more sophisticated segmentation strategies

The visual output with distinct colors makes it easy to evaluate segmentation quality and adjust parameters as needed.

---

For questions or issues, please refer to the source code comments or contact the development team.