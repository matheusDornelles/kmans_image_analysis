# HOW TO USE - K-Means Image Segmentation Program

## Team Information
**Authors**: Gabriel Fernandes and Matheus Dornelles  
**Project**: K-Means Image Segmentation for Image Analysis Course

---

## Quick Start Guide

### Step 1: Install Dependencies
```bash
pip install numpy Pillow
```

Or use the provided requirements file:
```bash
pip install -r requirements.txt
```

### Step 2: Run the Program
```bash
python kmeans_segmentation.py
```

### Step 3: Follow the Prompts

The program will guide you through:
1. **Image Selection**: Enter the filename (e.g., "star.png")
2. **Image Type**: Confirm if grayscale or color
3. **Cluster Count**: Choose number of segments (recommended: 3-7)
4. **Feature Type**: Select clustering method (1-4)

---

## Feature Options Explained

### 1. Color Only
- Uses RGB values for each pixel
- Best for: Images with distinct color regions
- Example: Separating different colored objects

### 2. Color + Coordinates  
- Combines RGB values with pixel positions
- Best for: Creating spatially coherent segments
- Example: Separating regions that are both color and location based

### 3. Grayscale Only
- Uses intensity values only
- Best for: Texture-based segmentation
- Example: Separating light/dark regions

### 4. Grayscale + Coordinates
- Combines intensity with pixel positions  
- Best for: Spatial texture segmentation
- Example: Separating textured regions by location

---

## Example Session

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
Starting K-means clustering with 5 clusters...
Iteration 1: Centroid shift = 45.234567
Iteration 2: Centroid shift = 12.345678
...
Converged after 8 iterations!

Segmented image saved as: segmented_star_k5_feat2.png
```

---

## File Outputs

### Naming Convention
Generated files follow this pattern:
`segmented_[originalname]_k[clusters]_feat[feature].png`

Examples:
- `segmented_star_k5_feat2.png` - 5 clusters, color+coordinates
- `segmented_star_k3_feat1.png` - 3 clusters, color only

### Output Analysis
Each run provides:
- **Cluster Statistics**: Size and percentage of each cluster
- **Final Centroids**: Feature values for each cluster center  
- **Convergence Info**: How many iterations to converge

---

## Demo Mode

For automated testing with multiple parameters:

```bash
python demo_segmentation.py
```

This will:
- Test different cluster numbers (3, 5, 7)
- Try all feature options (1-4)  
- Generate comparison results
- Create analysis summary

---

## Tips for Best Results

### Choosing Cluster Number
- Start with 3-5 clusters
- Increase if image has many distinct regions
- Decrease if over-segmented

### Choosing Features
- **Simple images**: Use color only (option 1)
- **Complex layouts**: Add coordinates (option 2)
- **Black & white photos**: Use grayscale (option 3)
- **Textured images**: Try grayscale + coordinates (option 4)

### Performance Notes
- Larger images take longer to process
- More clusters = longer computation time
- Coordinate features = more complex clustering

---

## Troubleshooting

### "File not found"
- Check filename spelling
- Ensure image is in same directory
- Use full path if needed

### "Import Error"
- Install dependencies: `pip install numpy Pillow`
- Check Python version (3.6+ recommended)

### Poor Segmentation Quality  
- Try different cluster numbers
- Experiment with feature options
- Check image contrast/quality

### Slow Performance
- Reduce image size first
- Use fewer clusters initially
- Monitor memory usage

---

## Understanding Results

### Good Segmentation Signs
- Clear boundaries between regions
- Consistent colors within segments
- Meaningful object separation

### Poor Segmentation Signs
- Mixed colors in single regions  
- Fragmented objects
- Over/under-segmentation

### Improvement Strategies
- Adjust cluster number up/down
- Try different feature combinations
- Consider image preprocessing

---

## Files Included

```
image analysis 4/
├── kmeans_segmentation.py     # Main program
├── demo_segmentation.py       # Automated demo  
├── README.md                  # Detailed documentation
├── HOW_TO_USE.md             # This guide
├── requirements.txt           # Python dependencies
├── setup.bat                 # Windows setup script
└── star.png                  # Sample image
```

---

## Technical Notes

### Algorithm Details
- **K-means**: Implemented from scratch
- **Initialization**: Random centroids from data
- **Convergence**: Centroid movement < 1e-4
- **Max Iterations**: 100

### Image Processing  
- **Formats Supported**: PNG, JPG, PGM, PPM, BMP
- **Color Conversion**: Standard RGB to grayscale weights
- **Coordinate Normalization**: Scaled to [0,1] range
- **Output Colors**: HSV-based for distinction

---

## Contact & Support

For questions about this implementation:
- Review the detailed README.md
- Check source code comments
- Verify input image format and size

This implementation fulfills all course requirements:
✓ Custom K-means algorithm (no external ML libraries)
✓ Interactive user interface with clear prompts
✓ Multiple feature extraction options
✓ Color-coded output visualization  
✓ Comprehensive documentation
✓ Team identification and authorship