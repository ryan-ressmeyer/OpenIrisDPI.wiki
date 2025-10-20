# Infrared Illuminator Safety

This page provides guidance on the photobiological safety of the M940L3 infrared illuminator used in this project. We have based our analysis on established international standards (**IEC 62471:2006, "Photobiological safety of lamps and lamp systems."**) to ensure the system is safe under the specified operating conditions. 

**Disclaimer:** While we have performed safety measurements on our equipment, the safe operation of an OpenIrisDPI system is ultimately the responsibility of the user. This guide is for informational purposes. Before use with human participants, users should conduct their own safety measurements and secure IRB approval as necessary.

## Relevant Safety Standards

Our analysis is based on the IEC 62471 international standard for photobiological safety of lamps and lamp systems. This document outlines exposure limits for various biological effects from optical radiation. For an infrared eye-tracker, two potential hazards are most relevant.

The first is a chronic hazard to the lens, where prolonged or repeated exposure to infrared radiation can gradually raise the temperature of the crystalline lens. Over long periods, this thermal stress is a known risk factor for the formation of cataracts, also known as lenticular opacities. The second is an acute thermal hazard to the retina. This occurs when the infrared radiation is focused on the retina is capable of causing an immediate thermal burn. The exposure limits for this acute damage are evaluated over much shorter time scales than the chronic hazard to the lens.

Below, we detail our measurement setup and walk through the calculations for each of these potential hazards. The code to reproduce these calculations is available in the [IR Safety Python Script](https://github.com/ryan-ressmeyer/OpenIrisDPI/blob/master/IR-Safety/safety-check.py).

## Test Setup

The illumination source was a Thorlabs M940L3 LED (940 nm wavelength) powered by a Thorlabs LEDD1B driver. The driver's current limit was set to its maximum of 5.5 A to represent a worst-case operational scenario.

The LED's output was focused using a Thorlabs ACL50832U aspheric condenser lens, which was mounted in a Thorlabs SM2F adjustable lens tube. The lens position was set to the 10th mark (~12 mm) on the tube. Optical power was measured using a Thorlabs PM100D power meter with an S121C photodiode sensor (active area: 73.9 mm²), which was calibrated for the 940 nm wavelength.

Measurements were taken at a working distance of 50 cm from the front of the lens tube, simulating the typical distance to a subject's eye. Under these conditions, we measured a power of **3.5 mW** at the position of the eye and a peak power of **8.5 mW** in the center of the illumination plane, which typically fell on the monkey's nose.

## Hazard Assessment 1: Infrared Hazard to the Lens (Cataract Risk)

The relevant standard is **IEC 62471:2006, Section 4.3.7**, which specifies limitations on the total infrared irradiance to which the eye is exposd. For indefinite exposure, the limit is **100 W/m²**. For shorter durations, the maximum exposure is governed by the formula:

$$E_{IR} = \sum_{\lambda=780\text{nm}}^{3000\text{nm}} E_{\lambda} \cdot \Delta\lambda \le 18000 \cdot t^{-0.75} \quad [W/m^2]$$

where _t_ is the exposure time in seconds.

To assess compliance, we must calculate the total irradiance ($E_{IR}$) produced by our illuminator at the eye.

A simple approximation for a quasi-monochromatic source is to divide the measured power by the sensor area:

$$E_{\text{approx}} = \frac{3.5 \times 10^{-3} \text{ W}}{73.9 \times 10^{-6} \text{ m}^2} \approx 47.4 \text{ W/m}^2$$

This result is well below the 100 W/m² limit. However, since our illuminator has a broadband spectrum and other users may use different illuminators, we provide a more complete calculation below.

For a broadband source, the power measured by the sensor is the integral of the illuminator's spectral irradiance, $E(\lambda)$, weighted by the sensor's wavelength-dependent responsivity, $S(\lambda)$. The sensor's responsivity is calibrated to provide accurate power measurements at 940 nm, but varies across the near-infrared spectrum, as seen below.

<div style="text-align: center;">
    <img src="assets/sensor_responsivity.jpg" width="70%">
</div>

We can model the illuminator's spectral irradiance as $E(\lambda) = I \cdot E_{\text{rel}}(\lambda)$, where $E_{\text{rel}}(\lambda)$ is the normalized spectrum provided by Thorlabs and _I_ is the scaling factor we need to find. 

<div style="text-align: center;">
    <img src="assets/M940L3_Relative_Spectral_Intensity.png" width="33%">
</div>

We can solve for _I_ using the measured power, _P_, and the sensor area, _A_:

$$I = \frac{P}{\sum_{\lambda} E_{\text{rel}}(\lambda) \cdot S(\lambda) \cdot A \cdot \Delta\lambda}$$

Plugging in the known values yields a scaling factor of **I = 0.67 W/m²/nm**. This allows us to reconstruct the complete spectral irradiance of the illuminator.

<div style="text-align: center;">
    <img src="assets/spectral_irradiance.jpg" width="33%">
</div>

Integrating this full spectrum gives a total irradiance of **48.8 W/m²**. This is less than half the indefinite exposure limit of 100 W/m², indicating the system is safe for continuous operation when properly aimed.

The peak power we measured in the plane of the face was 8.5 mW, resulting in an irradiance of **115 W/m²**. This value exceeds the continuous exposure limit, but the peak is typically centered on the nose, not the eye. However, if the setup were misaligned, the maximum safe exposure duration for the eye at this peak intensity would be **830 seconds (13.8 minutes)**. 


## Hazard Assessment 2: Retinal Thermal Hazard

This assessment concerns the risk of acute thermal burns to the retina from viewing a "weak visual stimulus" in the near-infrared. The relevant standard is **IEC 62471:2006, Section 4.3.6**, which limits the weighted radiance for exposure times greater than 10 seconds:

$$L_{IR} = \sum_{\lambda=780\text{nm}}^{1400\text{nm}} L_{\lambda} \cdot R(\lambda) \cdot \Delta\lambda \le \frac{6000}{\alpha} \quad [W/m^2/sr]$$

Where $L_{\lambda}$ is the spectral radiance, $R(\lambda)$ is the retinal burn hazard weighting function, and $\alpha$ is the angular subtense of the source in radians. 

To assess compliance, we first calculate the geometric parameters for our setup (for more details, see section 5.2.2.2 on radiance measurements):

- **Angular Subtense ($\alpha$):** Our collimator is 5 cm wide and is viewed from 50 cm, so the angular subtense is $\alpha = 0.05 \text{ m} / 0.5 \text{ m} = 0.1 \text{ radians}$.
- **Solid Angle ($\Omega$):** The solid angle subtended by a circular disk of radius $r$ at a distance $d$ is $\Omega = 2\pi (1 - \frac{d}{r^2 + d^2}) = 0.0078 \text{ steradians}$.
- **Spectral Radiance ($L_{\lambda}$):** This is the spectral irradiance divided by the solid angle: $L_{\lambda} = E_{\lambda} / \Omega$.

Next, we apply the retinal burn hazard weighting function, $R(\lambda)$, to our source's spectral radiance and integrate across the relevant wavelengths (780 nm to 1400 nm).

<div style="text-align: center;">
    <img src="assets/spectral_radiance_hazard_function.jpg" width="50%">
</div>

The weighted integral yields a weighted radiance of **2208 W/m²/sr**. The safety limit for our setup is $6000 / 0.1 = \text{60,000 W/m²/sr}$. Thus, the radiance we calculated is more than **27 times lower** than the safety limit for retinal thermal hazard. This provides a significant safety margin, even if the peak of the illumination were centered directly on the eye.

---

### A Note on Small Sources

For sources with a small angular subtense, the risk of thermal damage is reduced because natural eye movements (saccades and microsaccades) effectively spread the retinal exposure over a larger area. International standards account for this by specifying how to calculate the safety limit using an effective angular subtence, $\alpha_{eff}$ (IEC 62471, Sec. 4.2.2). For exposures between than 10-10,000 s, the effective angular subtense scales between 0.011-0.1 rad according to the approximate formula $\alpha_{eff} = 0.011 \cdot \sqrt{\frac{t}{100}} \text{ rad}$. This effective angular subtense can be converted into the solid angle subtended by a circular source using the equation, $\Omega_{eff} = (\pi \cdot \alpha_{eff}^2) / 4$. For users designing a system with a small, point-like source, you can use effective values in place of the calculated values in the previous safety calculations. 

### A Note on System Optimization

The measurement noise in an eye tracker like OpenIrisDPI is primarily reduced by two main factors: increasing the number of pixels subtended by key features (the CR and P4), and increasing the number of photons the camera captures. The former can be achieved by increasing the camera's sensor resolution or by increasing the magnification of the optical system. The latter can be achieved by increasing the camera's aperture, increasing the illuminator's power, or improving the match between the illuminator's spectrum and the camera's quantum efficiency (QE).

There is a direct trade-off between system performance and safety, as illuminator power cannot be increased indefinitely. We chose a 940 nm illuminator primarily because it is less perceptible to the human eye than an 850 nm illuminator. Since our research involves studying visual responses in neurons, minimizing any extraneous visual stimulus from the eye tracker itself was critical. However, most camera sensors have a sharply decreasing QE in this part of the infrared spectrum. Our analysis shows that we can achieve safe operation while still providing sufficient photons for robust tracking. However, the joint optimization of illuminator wavelength, power, camera selection, and optics remains an important area for consideration for any implementation of the OpenIrisDPI system.

## References

- International Commission on Non-Ionizing Radiation Protection (ICNIRP). "ICNIRP GUIDELINES ON LIMITS OF EXPOSURE TO INCOHERENT VISIBLE AND INFRARED RADIATION." _Health Physics_, vol. 105, no. 1, 2013, pp. 74–96.
- International Electrotechnical Commission (IEC) & Commission Internationale de l'Eclairage (CIE). _IEC 62471:2006 / CIE S 009:2002, Photobiological safety of lamps and lamp systems_, First edition, 2006.
