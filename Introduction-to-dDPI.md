# Work In Progress

## What is digital dual Purkinje image eye tracking?

![Methods2(3)](https://github.com/ryan-ressmeyer/OpenIrisDPI/assets/17727748/e3341250-b721-4c4f-bc0f-8d2c183bdac4)

## Why use dDPI over other methods?

For any eye-tracking technique, it is important to distinguish between accuracy and precision. Precision relates to the certainty you have in a single measurement relating to the. A useful way to quantify the precision of an eye-tracking system is with the sample-to-sample variance. This kind of noise can be modeled easily as Gaussian white noise added to an input signal. Accuracy, on the other hand, describes how closely a reported signal tracks the actual signal of interest. In digital eye tracking, we measure the displacement between landmarks in captured images of the eye. We may perfectly track these landmarks and thus have perfect precision. However, the distance between these landmarks may be impacted by biological phenomena not related to the rotation of the eye.

One example of this is in the fact that the pupil is not a perfect ellipse, and it asymmetrically contracts during dilation and contraction (harry wyatt paper). Thus, the pupil may have very little sample-to-sample noise but is still an inaccurate reporter of the orientation of the eye. 


## References
