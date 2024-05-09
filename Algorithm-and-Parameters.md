## DPI Algorithm and Parameters

This section provides a detailed description of the dDPI algorithm used in this project. If you'd like to learn more about the underlying optical principles and benefits of dDPI, refer to the [Introduction to dDPI](Introduction-to-dDPI) section.

## Configuration Quick-Start Guide

This section is intended to get you started using the dDPI algorithm quickly. It provides a brief overview of the configurable parameters and their roles in the algorithm. A more in-depth explanation of these parameters is provided in the  "DPI Algorithm In Depth" section.

### Parameters:

* **Cropping:** This parameter defines a rectangular region of interest (ROI) within the input image to focus on for eye tracking.
* **BlurRadius:** This parameter controls the amount of Gaussian blur applied during preprocessing to reduce noise in the image.
* **PupilThreshold:** This threshold value is used to binarize the image after blurring, separating the dark pupil region from the brighter background.
* **DsFactor:** This downsampling factor reduces the image resolution for faster processing during some steps of the algorithm. Values lower than 1 indicate downsampling.
* **PupilSearchRadius:** This parameter defines the radius of a circular region around the roughly estimated pupil center used for accurate pupil fitting.
* **PupilAlgorithm:** This parameter specifies the algorithm used to fit the pupil ellipse: 
    * **Moments:** Uses image moments to find pupil characteristics.
    * **Ellipse Fitting:** Directly fits an ellipse to the pupil edges.
* **P1Threshold:** This threshold value is used to binarize the image after masking and downsampling during P1 localization.
* **P1RoiRadius:** This parameter defines the radius of a circular ROI used for refining the estimated P1 location.
* **PupilMaskErodeRadius** (Optional): This parameter controls the amount of erosion applied to the pupil mask during P4 localization, potentially excluding some pupil pixels.
* **P4RoiRadius:** This parameter defines the radius of a rectangular ROI used for refining the estimated P4 location.

### Setup
Note: This section assumes you've setup the optics such that P4 is visible in the pupil and that the eye and surrounding area are properly illuminated.

1. Adjust the `PupilThreshold` such that the pupil is below the threshold, but P4 and the iris are above it. The pupil should be blue in the GUI.
2. Adjust the `PupilSearchRadius` such that it is larger than the largest diameter needed for tracking, but small enough to exclude any dark patches outside the pupil (like eyelashes or tear line). 
3. Adjust the `P1RoiRadius` such that it is 1.5x larger than the extent of P1. You shouldn't need to adjust `P1Threshold`, but 245 is a good rule of thumb.
4. Adjust the `P4RoiRadius` such that it is 1.5x larger than P4. 
5. If the algorithm is misinterpreting pixels on the edge of the pupil border as P4, you can increase the `PupilMaskErodeRadius` to exclude pixels close to the pupil border from the P4 tracking algorithm.

## DPI Algorithm In Depth

The dDPI algorithm processes an eye image to find the locations of specific features, namely the pupil center and two corneal reflections (P1 and P4).  These features are then used to estimate gaze direction. Here's a breakdown of the algorithm steps:

### 1. Preprocessing

#### OpenIris Parameters

* **Cropping:** The input image is cropped to a specified rectangular ROI defined by the `Cropping` parameter. This helps focus on the eye region and exclude irrelevant background information.
* **BlurRadius:** A Gaussian blur is applied to the cropped image using the `BlurRadius` parameter. This helps reduce noise and smoothen the image, making it easier to identify features like the pupil.

#### Algorithm

1. **Crop the image:** The input image is cropped based on the `Cropping` parameter.
2. **Blur the image:** A Gaussian blur with a kernel size determined by `BlurRadius` is applied to the cropped image.

### 2. Find Approximate Pupil Center

#### OpenIris Parameters

* **PupilThreshold:** This parameter determines the threshold used to binarize the image after blurring. Pixels darker than the threshold are considered part of the pupil.
* **DsFactor:** This parameter controls the amount of downsampling applied to the image before computing the center of mass.

#### Algorithm

1. **Threshold the image:** The blurred image is thresholded using the `PupilThreshold` to create a binary image where dark pixels represent the pupil and brighter pixels represent the background.
2. **Downsample the image:** The thresholded image is downsampled by a factor scaled by `DsFactor` to reduce computational cost.
3. **Compute center of mass:** The center of mass of the dark pixels in the downsampled, thresholded image is calculated. This provides an approximate location of the pupil center.

### 3. Fit the pupil accurately

#### OpenIris Parameters

#### Algorithm

  * Depending on the chosen algorithm (`PupilAlgorithm`), either:
      * **Moments:**
          * Create a temporary mask by drawing the convex hull around the edge points
          * Fit an ellipse to the mask using image moments to find the pupil center, size, and orientation.
      * **Ellipse Fitting:**
          * Create a temporary mask by drawing the convex hull around the edge points, but then erasing all pixels outside of the initial pupil search radius.
          * If there are at least 5 edge points, use OpenCV's `FitEllipse` function to find the pupil ellipse parameters.

### 4. Localize the Corneal Reflection (P1)

**OpenIris Parameters**

* P1Threshold
* P1RoiRadius
* DsFactor

**Algorithm**

1. Create a mask that's an ellipse with the same dimensions and location as the initial pupil search region.
2. Apply the mask to the blurred image to get an image containing only the area around the pupil (where P1 is likely to be located).
3. Downsample the masked image using the `DsFactor` parameter.
4. Apply the `P1Threshold` to create a binary image where bright pixels represent potential P1 locations.
5. Find the center of mass of the thresholded, downsampled image. This is an estimate of P1's location.
6. Use the `LocalizeSpot` function with the estimated P1 location, `P1RoiRadius`, `P1Threshold`, and set `block_out` to `true` to refine the P1 location and get an ellipse representing it.

**Note:** The `LocalizeSpot` function performs a similar process to step 3 for pupil fitting, but uses the provided `roi` argument to search within a specific region and performs additional steps like blocking out the pupil search area.

### 5. Localize the 4th Purkinje Reflection (P4)

**OpenIris Parameters**

* PupilMaskErodeRadius
* P4RoiRadius

**Algorithm**

1. If a pupil wasn't found (`pupilPtsRaw.Size < 3`), skip this step and use the masked image from step 2 of the P1 localization.
2. Otherwise, create a mask based on the pupil contour, potentially eroded by a specified radius (`PupilMaskErodeRadius`) to exclude some pupil pixels.
3. Apply the mask to the masked image from step 2 of the P1 localization to get an image containing only the pupil area (where P4 is located).
4. Find the maximum intensity location in the masked image. This is an estimate of P4's location.
5. Use the `LocalizeSpot` function with the estimated P4 location, `P4RoiRadius`, and `PupilThreshold` to refine the P4 location and get an ellipse representing it.

**Note:** Unlike P1, P4 is expected to be located within the pupil, so the pupil mask is used during P4 localization. 

*This section was written with significant help from Google Gemini.*