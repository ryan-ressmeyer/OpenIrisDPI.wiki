# DPI Algorithm and Parameters

This section provides a detailed description of the dDPI algorithm used in this project. If you'd like to learn more about the underlying optical principles and benefits of dDPI, refer to the [Introduction to dDPI](Introduction-to-dDPI) section.

## Configuration Quick-Start Guide

This section is intended to get you started using the dDPI algorithm quickly. It provides a brief overview of the configurable parameters and their roles in the algorithm.

### Relevant OpenIris Parameters:

* **EyeTrackerSystem:** This dropdown defines which camera interface OpenIris uses. It should be set to "Spinnaker Dual Camera" to use two FLIR cameras simultaneously.
* **EyeTrackingPipeline:** This dropdown defines which eye tracking algorithm will be applied to images captured by the camera. Set this to "DPI".
* **BufferSize:** This parameter defines the size of the image buffer. If minimal latency is preferred over lossless acquisition, set this to 1. Maximum system latency is `BufferSize/FrameRate`, so adjust accordingly. Usually can be left at 100.
* **Debug:** If this flag is "True" then OpenIris creates two new tabs to see the intermediate steps of the algorithm and timing information. Make sure it is set to "False" during data collection or else you will experience increased latency.
* **RecordVideo:** If this flag is "True" then OpenIris will record the frames captured by the cameras to an uncompressed video. Make sure it is off for long recordings or else you may run out of disk space.
* **Left/RightEyeCameraSerial:** These parameters let OpenIris know which camera is pointed at which eye. If the eyes appear flipped in the GUI, then switch these two numbers so that the eyes appear as they would if you were looking at the subject's face.
* **FrameRate:** This parameter defines the frame rate and exposure time (inverse of frame rate) of the cameras. We recommend setting this to 500Hz, but this can be lowered if your machine cannot keep up at that frame rate.

### OpenIrisDPI Parameters:

* **Cropping:** This parameter defines a rectangular region of interest (ROI) within the input image to focus on for eye tracking.
* **BlurRadius:** This parameter controls the amount of Gaussian blur applied during preprocessing to reduce noise in the image.
* **PupilThreshold:** This threshold value is used to binarize the image after blurring, separating the dark pupil region from the brighter background.
* **DsFactor:** This downsampling factor reduces the image resolution for faster processing during some steps of the algorithm. Increase this value to improve processing speed but potentially reduce precision. Usually can be left at 1.
* **PupilSearchRadius:** This parameter defines the radius of a circular region around the roughly estimated pupil center used for accurate pupil fitting.
* **PupilAlgorithm:** This parameter specifies the algorithm used to fit the pupil ellipse: 
    * **Moments (default):** Uses binarized image moments to find best fitting ellipse.
    * **Ellipse Fitting:** Directly fits an ellipse to the pupil edges.
* **P1Threshold:** This threshold value is used to binarize the image after masking and downsampling during P1 localization.
* **P1RoiRadius:** This parameter defines the radius of a circular ROI used for refining the estimated P1 location.
* **P1MinDiameter:** This parameter sets the minimum diameter for P1. If the diamter is below this threshold, P1 is marked as not found by setting the X and Y coordinates to -100. Set to 0 to disable.
* **PupilMaskErodeRadius**: This parameter controls the number of pixels eroded from the perimeter of the pupil mask during P4 localization. Bright pixels from the iris can often intrude into the pupil mask and be mistaken for P4. Eroding the pupil mask excludes bright pixels that are close to the pupil border.
* **P4RoiRadius:** This parameter defines the radius of a rectangular ROI used for refining the estimated P4 location.
* **P4MinDiameter:** This parameter sets the minimum diameter for P4. If the diamter is below this threshold, P4 is marked as not found by setting the X coordinate to -100 and Y coordinate to +100 greater than the image width. Set to 0 to disable.

## Quick Setup

Note: This section assumes you've setup the optics such that P4 is visible in the pupil and that the eye and surrounding area are properly illuminated.

1. Set the `EyeTrackerSystem` to "Spinnaker Dual Camera" and click "Start tracking"
2. Have the subject fixate a neutral location and press the "Center eyes" button on the GUI to center the area of the camera sensors being used on the pupil.
3. Adjust the `PupilThreshold` such that the pupil is below the threshold, but P4, the iris, and surrounding area are above it. The pupil should be blue in the GUI.
4. Adjust the `PupilSearchRadius` such that it is larger than the most dilated you expect the pupil to become, but small enough to exclude any dark patches outside the pupil (like eyelashes or tear line). The pupil search radius can be seen in the GUI as a white circle. Any blue inside the circle is considered to be part of the pupil. The center of the pupil search circle is the centroid of all blue pixels. If the pupil search circle is not centered on the actual pupil, then you may need to lower the `PupilThreshold` or adjust the `Cropping` parameter to remove dark regions that are below the pupil threshold but not the pupil.
5. Adjust the `P1RoiRadius` such that it is 1.5x larger than the extent of P1. You shouldn't need to adjust `P1Threshold`, and 245 is a good rule of thumb. The P1 ROI is displayed as a yellow square by the GUI.
6. Adjust the `P4RoiRadius` such that it is 1.5x larger than P4. The P4 ROI is displayed as a red square by the GUI.
7. If the algorithm is misinterpreting pixels on the edge of the pupil as P4, you can increase the `PupilMaskErodeRadius` to exclude these pixels from the P4 tracking algorithm. `PupilMaskErodeRadius` can be found in the configuration tab File > Configuration > P4 settings.
8. Click "Start Recording" when you are ready to record data.

When you're done, the images displayed by the OpenIris GUI should look like the example below. The pupil contour is shown in green, and should follow the edge of the pupil. Note that the example was captured using pDPI, so if you're using an oDPI system the relative position of P1 and P4 will be flipped. Continue reading this section for a detailed description of the algorithm used to track the pupil and Purkinje reflections.

<img src="assets/OpenIrisSimulation-ohDPI.png" width="100%">

# DPI Algorithm In Depth

The dDPI algorithm processes an eye image to find the locations of specific features, namely the pupil center, corneal reflection (P1), and reflection from the posterior lens surface (P4).  These features are then used to estimate gaze direction. Here's a breakdown of the algorithm steps:

## 1. Preprocessing

### OpenIris Parameters

* **Cropping:** The input image is cropped to a specified rectangular ROI defined by the `Cropping` parameter. This helps focus on the eye region and exclude irrelevant background information.
* **BlurRadius:** A Gaussian blur is applied to the cropped image using the `BlurRadius` parameter. This helps reduce noise and smooth the image, making it easier to identify features like the pupil.

### Algorithm

1. **Crop the image:** The input image is cropped based on the `Cropping` parameter.
2. **Blur the image:** A Gaussian blur with a kernel size determined by `BlurRadius` is applied to the cropped image.

## 2. Find Approximate Pupil Center

### OpenIris Parameters

* **PupilThreshold:** This parameter determines the threshold used to binarize the image after blurring. Pixels darker than the threshold are considered part of the pupil.
* **DsFactor:** This parameter controls the amount of downsampling applied to the image before computing the center of mass.

### Algorithm

1. **Threshold the image:** The blurred image is thresholded using the `PupilThreshold` to create a binary image where dark pixels represent the pupil and brighter pixels represent the background.
2. **Downsample the image:** The thresholded image is downsampled by a factor of `DsFactor` to reduce computational cost.
3. **Compute center of mass:** The center of mass of the dark pixels in the downsampled, thresholded image is calculated. This provides an approximate location of the pupil center.

## 3. Fit the pupil accurately

### OpenIris Parameters

* **PupilSearchRadius:** This parameter defines the radius of a circular region around the roughly estimated pupil center used for accurate pupil fitting.
* **PupilAlgorithm:** This parameter specifies the algorithm used to fit the pupil ellipse.

### Algorithm

  * Mask out all pixels of the thresholded image that are outside of the `PupilSearchRadius`
  * identify points on the edge of the pupil by first computing the laplacian of the binarized image, then taking the convex hull of all non-zero points in the resulting image
  * Depending on the chosen algorithm (`PupilAlgorithm`), either:
      * **Moments (default):**
          * Fit an ellipse by computing the 1st and 2nd moments of a binary image defined by the filled in pupil contour. These moments uniquely define the ellipse of best fit. This approach benefits from having stable computational demand and gives a low-noise estimation even when the pupil is cropped.
      * **Ellipse Fitting:**
          * If there are at least 5 edge points, use OpenCV's `FitEllipse` function to find the pupil ellipse parameters directly. This approach has the benefit of approximating the pupil center location even when the pupil is cropped. However it is non-deterministic in its computational cost (requires an iterative fitting algorithm) and may be noisy when parts of the pupil are cropped.

## 4. Localize the Corneal Reflection (P1)

**OpenIris Parameters**

* **P1Threshold:** This threshold value is used to binarize the image after masking and downsampling during P1 localization.
* **P1RoiRadius:** This parameter defines the half-width of a square ROI used for refining the estimated P1 location.
* **P1MinDiameter:** The minimum diameter for P1.

**Algorithm**

1. Create an elliptical mask of the same dimensions and location as the initial pupil search region.
2. Apply the mask to the blurred image to get an image containing only the area around the pupil (where P1 is likely to be located).
3. Downsample the masked image using the `DsFactor` parameter.
4. Apply the `P1Threshold` to create a binary image where bright pixels represent potential P1 locations.
5. Find the center of mass of the thresholded, downsampled image. This is an estimate of P1's location.
6. Refine the estimate of the P1 center by finding the center of mass of a native-resolution, thresholded (using `P1Threshold` to remove background pixels) region of interest (of half-width `P1RoiRadius`).
7. If the diamter of the P1 found in the previous step is less than `P1MinDiameter`, set X and Y coordinates to -100 to signal P1 was not found.

## 5. Localize the 4th Purkinje Reflection (P4)

**OpenIris Parameters**

* **PupilMaskErodeRadius:** This parameter controls the number of pixels by which the pupil mask is eroded in order to exclude bright pixels which may be mistaken for P4.
* **P4RoiRadius:** This parameter defines the radius of a rectangular ROI used for refining the estimated P4 location.
* **P4MinDiameter:** The minimum diameter for P4.

**Algorithm**

1. Block out P1 by setting all pixels in `P1RoiRadius` from the computed P1 location to 0.
2. Create a mask of the pupil. The border of this mask is defined by the pupil edge points found during the `Find Approximate Pupil Center` step. Optionally erode the mask by a specified radius (`PupilMaskErodeRadius`) to exclude bright pixels which may be mistakenly included in the pupil.
3. Apply the eroded pupil mask to the image to set all pixels outside of the pupil to 0.
4. Find the maximum intensity pixel in the masked image. This is an estimate of P4's location.
5. Refine the estimate of the P4 center by finding the center of mass of a native-resolution, thresholded (using `PupilThreshold` to remove background pixels) region of interest (of half-width `P4RoiRadius`).
7. If the diamter of the P4 found in the previous step is less than `P4MinDiameter`, or P1 was not found during he previous section, set P4's Y coordinates to -100 and X coordinate to +100 greater than the width of the image to signal P4 was not found.

**Note:** Unlike P1, P4 must be located within the pupil, so the pupil mask is used during P4 localization. Localizing P4 is the most brittle step of this algorithm. If any pixel is brighter than P4 in the mask then that pixel will be mistaken for P4. This is commonly occurs when the `P1RoiRadius` is too small and bright pixels peek out around the edges of the mask, pixels from the iris are mistakenly included in the pupil mask because `PupilMaskErodeRadius` is too low, or there are other specular reflections from the eye.
