#!/usr/bin/env python3
"""
K-Means Image Segmentation Program
Authors: Gabriel Fernandes and Matheus Dornelles

This program performs image segmentation using the K-means clustering algorithm.
It supports both grayscale and color images and offers various feature options
for clustering including pixel location coordinates.
"""

import numpy as np
import os
import sys
from PIL import Image
import random
import math


class KMeansSegmentation:

    
    def __init__(self, k, max_iters=100, tolerance=1e-4):
    
        self.k = k
        self.max_iters = max_iters
        self.tolerance = tolerance
        self.centroids = None
        self.labels = None
        
    def euclidean_distance(self, point1, point2):

        return math.sqrt(sum((a - b) ** 2 for a, b in zip(point1, point2)))
    
    def initialize_centroids(self, data):
        n_samples, n_features = data.shape
        centroids = np.zeros((self.k, n_features))
        
        # Use random data points as initial centroids
        random_indices = random.sample(range(n_samples), self.k)
        for i, idx in enumerate(random_indices):
            centroids[i] = data[idx]
            
        return centroids
    
    def assign_clusters(self, data, centroids):
        
        n_samples = data.shape[0]
        labels = np.zeros(n_samples, dtype=int)
        
        for i in range(n_samples):
            distances = [self.euclidean_distance(data[i], centroid) for centroid in centroids]
            labels[i] = distances.index(min(distances))
            
        return labels
    
    def update_centroids(self, data, labels):
        
        n_features = data.shape[1]
        centroids = np.zeros((self.k, n_features))
        
        for i in range(self.k):
            cluster_points = data[labels == i]
            if len(cluster_points) > 0:
                centroids[i] = np.mean(cluster_points, axis=0)
            else:
                # If cluster is empty, reinitialize randomly
                centroids[i] = data[random.randint(0, len(data) - 1)]
                
        return centroids
    
    def fit(self, data):
        
        self.centroids = self.initialize_centroids(data)
        
        print(f"Starting K-means clustering with {self.k} clusters...")
        
        for iteration in range(self.max_iters):
            # Assign points to clusters
            new_labels = self.assign_clusters(data, self.centroids)
            
            # Update centroids
            new_centroids = self.update_centroids(data, new_labels)
            
            # Check for convergence
            centroid_shift = np.mean([self.euclidean_distance(old, new) 
                                    for old, new in zip(self.centroids, new_centroids)])
            
            print(f"Iteration {iteration + 1}: Centroid shift = {centroid_shift:.6f}")
            
            if centroid_shift < self.tolerance:
                print(f"Converged after {iteration + 1} iterations!")
                break
                
            self.centroids = new_centroids
            self.labels = new_labels
        
        self.labels = new_labels
        return self.labels


class ImageProcessor:
    
    @staticmethod
    def read_ppm_pgm(filename):
        """
        Read PGM or PPM image files with proper grayscale detection.
        
        Args:
            filename (str): Path to image file
            
        Returns:
            tuple: (image_array, image_type) where image_type is 'grayscale' or 'color'
        """
        try:
            # Try to open with PIL first
            img = Image.open(filename)
            img_array = np.array(img)
            
            # Handle RGBA images by converting to RGB
            if len(img_array.shape) == 3 and img_array.shape[2] == 4:
                print(f"Converting RGBA to RGB: {img_array.shape} -> {img_array.shape[:2] + (3,)}")
                img_array = img_array[:, :, :3]  # Remove alpha channel
            
            # Proper grayscale detection
            if len(img_array.shape) == 2:
                return img_array, 'grayscale'
            elif len(img_array.shape) == 3:
                # Check if it's actually a grayscale image stored as RGB
                # (all three channels identical or nearly identical)
                if img_array.shape[2] == 3:
                    # Check if R, G, B channels are identical or nearly identical
                    # (allow small differences due to JPEG compression)
                    r_channel = img_array[:,:,0].astype(np.float32)
                    g_channel = img_array[:,:,1].astype(np.float32)
                    b_channel = img_array[:,:,2].astype(np.float32)
                    
                    # Calculate maximum difference between channels
                    max_rg_diff = np.max(np.abs(r_channel - g_channel))
                    max_rb_diff = np.max(np.abs(r_channel - b_channel))
                    max_gb_diff = np.max(np.abs(g_channel - b_channel))
                    max_diff = max(max_rg_diff, max_rb_diff, max_gb_diff)
                    
                    print(f"Max channel difference: {max_diff}")
                    
                    # If maximum difference is small (≤10), treat as grayscale
                    if max_diff <= 10:
                        print(f"Detected grayscale image stored as RGB (max diff: {max_diff}), converting...")
                        # Convert to actual grayscale using average
                        img_array = np.mean(img_array, axis=2).astype(np.uint8)
                        return img_array, 'grayscale'
                    else:
                        return img_array, 'color'
                else:
                    return img_array, 'color'
            else:
                raise ValueError(f"Unsupported image format: {img_array.shape}")
                
        except Exception as e:
            print(f"Error reading image: {e}")
            return None, None
    
    @staticmethod
    def extract_features(image, image_type, feature_option):
       
        # Ensure image has correct dimensions
        if len(image.shape) == 3 and image.shape[2] == 4:
            print(f"Warning: Image has 4 channels, using only first 3 (RGB)")
            image = image[:, :, :3]
        
        height, width = image.shape[:2]
        print(f"Processing image: {height}x{width}, channels: {image.shape[2] if len(image.shape)==3 else 1}")
        
        if feature_option == 1:  # Color only
            if image_type == 'color':
                if len(image.shape) == 3 and image.shape[2] >= 3:
                    features = image[:, :, :3].reshape(-1, 3)  # Ensure only RGB
                else:
                    raise ValueError(f"Expected 3 channels for color image, got {image.shape}")
            else:
                # Convert grayscale to RGB for consistency
                features = np.stack([image.flatten()] * 3, axis=1)
                
        elif feature_option == 2:  # Color with pixel coordinates
            if image_type == 'color':
                if len(image.shape) == 3 and image.shape[2] >= 3:
                    color_features = image[:, :, :3].reshape(-1, 3)  # Ensure only RGB
                else:
                    raise ValueError(f"Expected 3 channels for color image, got {image.shape}")
            else:
                color_features = np.stack([image.flatten()] * 3, axis=1)
            
            # Create coordinate features
            y_coords, x_coords = np.mgrid[0:height, 0:width]
            coord_features = np.column_stack([x_coords.flatten(), y_coords.flatten()])
            
            # Normalize coordinates to [0, 1] range
            coord_features = coord_features / np.array([width, height])
            
            # Combine color and coordinate features
            features = np.column_stack([color_features, coord_features])
            
        elif feature_option == 3:  # Grayscale only
            if image_type == 'color':
                # Convert RGB to grayscale
                if len(image.shape) == 3 and image.shape[2] >= 3:
                    gray = np.dot(image[:, :, :3], [0.2989, 0.5870, 0.1140])
                else:
                    gray = image.mean(axis=2) if len(image.shape) == 3 else image
            else:
                gray = image
            features = gray.reshape(-1, 1)
            
        elif feature_option == 4:  # Grayscale with pixel coordinates
            if image_type == 'color':
                gray = np.dot(image[...,:3], [0.2989, 0.5870, 0.1140])
            else:
                gray = image
                
            gray_features = gray.reshape(-1, 1)
            
            # Create coordinate features
            y_coords, x_coords = np.mgrid[0:height, 0:width]
            coord_features = np.column_stack([x_coords.flatten(), y_coords.flatten()])
            
            # Normalize coordinates to [0, 1] range
            coord_features = coord_features / np.array([width, height])
            
            # Combine grayscale and coordinate features
            features = np.column_stack([gray_features, coord_features])
        
        return features.astype(np.float32)
    
    @staticmethod
    def create_segmented_image(labels, original_shape, k):
        
        # Generate distinct colors for each cluster
        colors = []
        for i in range(k):
            # Generate colors using HSV space for better distinction
            hue = (i * 360 // k) % 360
            saturation = 0.7 + 0.3 * (i % 2)  # Alternate saturation
            value = 0.8 + 0.2 * ((i + 1) % 2)  # Alternate brightness
            
            # Convert HSV to RGB
            c = value * saturation
            x = c * (1 - abs((hue / 60) % 2 - 1))
            m = value - c
            
            if hue < 60:
                r, g, b = c, x, 0
            elif hue < 120:
                r, g, b = x, c, 0
            elif hue < 180:
                r, g, b = 0, c, x
            elif hue < 240:
                r, g, b = 0, x, c
            elif hue < 300:
                r, g, b = x, 0, c
            else:
                r, g, b = c, 0, x
                
            colors.append([(r + m) * 255, (g + m) * 255, (b + m) * 255])
        
        # Create segmented image
        height, width = original_shape[:2]
        segmented = np.zeros((height, width, 3), dtype=np.uint8)
        
        labels_2d = labels.reshape(height, width)
        
        for i in range(k):
            mask = labels_2d == i
            segmented[mask] = colors[i]
            
        return segmented


def main():
    """Main program function."""
    # Program greeting and purpose
    print("=" * 60)
    print("K-MEANS IMAGE SEGMENTATION PROGRAM")
    print("Authors: Gabriel Fernandes and Matheus Dornelles")
    print("=" * 60)
    print()
    print("Purpose: This program performs image segmentation using the K-means")
    print("clustering algorithm. It assigns each pixel a unique label corresponding")
    print("to its cluster and generates a color-coded output image.")
    print()
    
    # Get user inputs
    print("Please provide the following inputs:")
    print()
    
    # 1. Image filename
    while True:
        filename = input("Enter the image filename (.ppm, .pgm, or other formats): ").strip()
        if os.path.exists(filename):
            break
        else:
            print(f"File '{filename}' not found. Please enter a valid filename.")
    
    # 2. Image type (will be detected automatically but ask for confirmation)
    image, detected_type = ImageProcessor.read_ppm_pgm(filename)
    if image is None:
        print("Error: Could not read the image file.")
        return
    
    print(f"\nDetected image type: {detected_type}")
    while True:
        user_type = input("Confirm image type (grayscale/color): ").strip().lower()
        if user_type in ['grayscale', 'color']:
            image_type = user_type
            break
        else:
            print("Please enter 'grayscale' or 'color'.")
    
    # 3. Number of clusters
    while True:
        try:
            k = int(input("Enter the number of clusters: "))
            if k > 0:
                break
            else:
                print("Number of clusters must be positive.")
        except ValueError:
            print("Please enter a valid integer.")
    
    # 4. Feature selection
    print("\nSelect clustering features:")
    print("1. Color only")
    print("2. Color with pixel location coordinates")
    print("3. Grayscale only")
    print("4. Grayscale with pixel location coordinates")
    
    while True:
        try:
            feature_option = int(input("Enter your choice (1-4): "))
            if 1 <= feature_option <= 4:
                break
            else:
                print("Please enter a number between 1 and 4.")
        except ValueError:
            print("Please enter a valid integer.")
    
    # Process the image
    print("\n" + "=" * 60)
    print("PROCESSING IMAGE")
    print("=" * 60)
    
    print(f"Image shape: {image.shape}")
    print(f"Feature extraction method: {['Color only', 'Color + coordinates', 'Grayscale only', 'Grayscale + coordinates'][feature_option - 1]}")
    
    # Extract features
    print("\nExtracting features from image...")
    features = ImageProcessor.extract_features(image, image_type, feature_option)
    print(f"Feature vector shape: {features.shape}")
    print(f"Number of pixels: {features.shape[0]}")
    print(f"Features per pixel: {features.shape[1]}")
    
    # Apply K-means clustering
    print(f"\nApplying K-means clustering...")
    kmeans = KMeansSegmentation(k=k, max_iters=100, tolerance=1e-4)
    labels = kmeans.fit(features)
    
    # Generate output image
    print("\nGenerating segmented output image...")
    segmented_image = ImageProcessor.create_segmented_image(labels, image.shape, k)
    
    # Save output
    output_filename = f"segmented_{os.path.splitext(os.path.basename(filename))[0]}_k{k}_feat{feature_option}.png"
    output_path = os.path.join(os.path.dirname(filename), output_filename)
    
    output_img = Image.fromarray(segmented_image)
    output_img.save(output_path)
    
    print(f"Segmented image saved as: {output_path}")
    
    # Display cluster statistics
    print("\n" + "=" * 60)
    print("CLUSTERING RESULTS")
    print("=" * 60)
    
    unique_labels, counts = np.unique(labels, return_counts=True)
    total_pixels = len(labels)
    
    print(f"Total pixels: {total_pixels}")
    print(f"Number of clusters found: {len(unique_labels)}")
    print("\nCluster distribution:")
    
    for label, count in zip(unique_labels, counts):
        percentage = (count / total_pixels) * 100
        print(f"  Cluster {label}: {count} pixels ({percentage:.2f}%)")
    
    print(f"\nFinal centroids:")
    for i, centroid in enumerate(kmeans.centroids):
        print(f"  Cluster {i}: {centroid}")
    
    print("\nSegmentation completed successfully!")
    print(f"Output saved to: {output_path}")


if __name__ == "__main__":
    # Set random seed for reproducible results
    random.seed(42)
    np.random.seed(42)
    
    try:
        main()
    except KeyboardInterrupt:
        print("\nProgram interrupted by user.")
    except Exception as e:
        print(f"\nError: {e}")
        sys.exit(1)