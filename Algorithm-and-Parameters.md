# DPI Algorithm and Parameters

## Foreword

This section only contains a description of the dDPI algorithm used in this project. Take a look at [Introduction to dDPI](Introduction-to-dDPI) for an explanation of the optical principles and benefits of using DPI.

## DPI Algorithm

### Configuration Parameters
* 

### 1. Preprocessing
1) Crop image
2) Blur with gaussian kernel

### 2. Find rough pupil center
1) Apply Pupil threshold to image
2) Downsample Image
3) Compute center of mass, which is roughly pupil center

### 3. Fit the pupil accurately
1) Extract just a circle pupil search area around the roughly localized pupil center (this is indicated by the white circle)
    * Note: At this point, only the pupil should exist within the 
2) Threshold the image using the pupil threshold
3) Find all points which lie on the edge of the thresholded region by first taking the laplace operator, then finding all nonzero pixels
4) Find the points which lie on the edge of the pupil by 

### 4. Localize the Corneal Reflection

### 5. Localize the 4th Purkinje Reflection

## Notes

We do not use a fitting algorithm to find the 

Whenever you see downsample, then do something, it's with the goal of improving performance