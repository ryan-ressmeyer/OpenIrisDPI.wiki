<img src="assets/olDPI-complete.jpg" width="200">
<img src="assets/ohDPI-final.jpg" width="200">
<img src="assets/final-7.jpg" width="200">

# Welcome to the OpenIrisDPI wiki!

The goal of this project is to provide visual neuroscientists with a low-cost, easy-to-use digital dual-Purkinje-Image (dDPI) eye tracker. To this end, we have developed a plugin for the open-source eye-tracking framework, OpenIris, along with a method for easily and cheaply imaging the Purkinje reflections in head-fixed primates. dDPI eye trackers are more accurate than other video eye trackers which use the pupil and corneal reflection. Read [Introduction to dDPI](Introduction-to-dDPI) for a review of why that is.

As a part of this project, we provide two hardware configurations for imaging the purkinje reflections. The first follows the optical path outlined by the initial DPI eye tracking paper (Cornsweet & Crane 1973). We dub this method *Paraxial DPI* (pDPI), as it uses a hot mirror to align the camera and eye's optical axes. The second method follows the design of many desktop mounted commercial eye trackers, and instead places the camera and illuminator off-axis--typically below the optical axis of the eye. We term this method *Oblique DPI* (oDPI). There are tradeoffs to using either method (see [pDPI-oDPI Comparison](pDPI-oDPI-Comparison) for a discussion). In general, oDPI is easier to setup and gives valid signals over a larger range of eye orientations, so we recommend the low magnification oblique DPI as a starting place for most applications. You can then upgrade to higher magnificaiton oblique or paraxial DPI as needed. pDPI can be prefered if highly precise tracking of fixation in NHPs is desired.

For information on how to build each of the systems, see:

* Oblique Low Magnification DPI (olDPI): [olDPI Assembly Introduction](olDPI-Assembly-Introduction)
* Oblique High Magnification DPI (ohDPI): [ohDPI Assembly Introduction](ohDPI-Assembly-Introduction)
* Paraxial DPI (pDPI): [pDPI Assembly Introduction](pDPI-Assembly-Introduction)

Once you've assembled the hardware, follow the instructions on [Installing OpenIris](Installing-OpenIris) to setup the software.

To gain an understanding of how the DPI algorithm works, which will help you to set parameters, check out [Algorithm and Parameters](Algorithm-and-Parameters)

For a quick guide on how to use OpenIris and run electrophysical or psychophysical experiments, see [Running OpenIris Experiments](Running-OpenIris-Experiments) (WIP). For some tips on how to synchronize, calibrate, and interpret OpenIrisDPI data, see [Analysing DPI Data](Analysing-DPI-Data) (WIP).

Finally, check out the debugging tips on the [Debugging](Debugging) page (WIP).

To contact the maintainer, email [ryanress@uw.edu](ryanress@uw.edu).

If you find issues with the documentation or software, or if you figure out ways to improve the system please let us know so that we can integrate your feedback into the repository (well-documented pull requests welcome)!

The OpenIrisDPI has been used by:

* Horwitz Lab (UW)
* Ocular-Motor Lab (Berkeley)
* Nienborg Lab (NIH)
* Conway Lab (NIH)
* Huk Lab (UCLA)

If you setup the system yourself, please let us know to be added to the list!
