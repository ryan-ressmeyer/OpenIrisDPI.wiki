<img src="assets/olDPI-complete.jpg" width="30%">
<img src="assets/final-7.jpg" width="30%">
<img src="assets/ohDPI-final.jpg" width="30%">

# Welcome to the OpenIrisDPI wiki!

The goal of this project is to provide visual neuroscientists with a low-cost, easy-to-use digital dual-Purkinje-Image (dDPI) eye tracker. To this end, we have developed a plugin for the open source eye tracking framework, [OpenIris](https://github.com/ocular-motor-lab/OpenIris), along with a method for easily and cheaply imaging the Purkinje reflections in head-fixed primates. dDPI eye trackers are more accurate than other video eye trackers which use the pupil and corneal reflection. Read [Introduction to dDPI](Introduction-to-dDPI) for a review of why that is.

As a part of this project, we provide two hardware configurations for imaging the Purkinje reflections. The first utilizes the optical path outlined by the initial DPI eye tracking paper (Cornsweet & Crane 1973). We dub this method *Paraxial DPI* (pDPI), as it uses a hot mirror to align the camera and eye's optical axes. The second method follows the design of many desktop mounted commercial eye trackers, and instead places the camera and illuminator off-axis--typically below the optical axis of the eye. We term this method *Oblique DPI* (oDPI). In general, oDPI is easier to setup and gives valid signals over a larger range of eye orientations, so we recommend the low magnification oblique DPI as a starting place for most applications. You can then upgrade to higher magnification oblique or paraxial DPI as needed. pDPI may be preferred if maximizing system linearity is desired.

For information on how to build each of the systems, see:

* Oblique Low Magnification DPI (olDPI): [olDPI Assembly Introduction](olDPI-Assembly-Introduction)
* Oblique High Magnification DPI (ohDPI): [ohDPI Assembly Introduction](ohDPI-Assembly-Introduction)
* Paraxial DPI (pDPI): [pDPI Assembly Introduction](pDPI-Assembly-Introduction)

If your existing experimental setup uses an analog eye tracking signal, you should purchase an [ACCESIO USB-AO16-8E](https://accesio.com/product/usb-ao16-16a/?attribute_pa_outputs=8&attribute_pa_res=16&attribute_pa_inputs=0) analog output module. We provide software named OpenIrisDAC which can output the left and right eyes' position and pupil diameter as analog voltage signals using this module. Otherwise, it is easy to communicate with OpenIris over an ethernet connection.

Once you've assembled the hardware, follow the instructions on [Installing OpenIris Software](Installing-OpenIris-Software) to install and setup the software on your eye tracking computer. Downloads for installation are hosted in this [Google Drive folder](https://drive.google.com/drive/folders/1_FvEztKJajYbMAfjA-fZi6L3wr1QvoW3?usp=drive_link). After installation, take a look at [Integrating OpenIris System](Integrating-OpenIris-System) for notes on how to integrate the eye tracker and OpenIris system into your experimental setup.

Finally, to gain an understanding of how the DPI algorithm works, which will help you to set parameters during experiments, check out [Algorithm and Parameters](Algorithm-and-Parameters). After that you should be ready to collect dDPI data for your experiments!

We also provide a guide for precise offline synchronization of data produced by OpenIris (see [Synchronizing OpenIris Data](Synchronizing-OpenIris-Data)), and a Jupyter Notebook which walks through a few common analyses including synchronization, calibration, saccade detection, and noise estimation. [You can find the notebook here](https://drive.google.com/file/d/129-Uc7kWyuYvQJ6NkhJwqvTwVW9s2U0k/view?usp=drive_link).

For a guide on infrared safety, which is relevant if you plan to use OpenIris with human participants, see [IR Safety](IR-Safety).

Finally, check out the debugging tips on the [FAQ](FAQ) page.

If you find issues with the documentation or software or figure out ways to improve the system please let us know so that we can integrate your feedback into the repository (well-documented pull requests welcome)!

The OpenIrisDPI has been used by:

* Horwitz Lab (University of Washington - *Developed*)
* Ocular-Motor Lab (UC Berkeley)
* Nienborg Lab & Conway Lab (Laboratory of Sensorimotor Research, NEI)
* Huk Lab (UCLA)
* Roelfsema Group (Netherlands Institute for Neuroscience)

If you setup the system yourself, please let us know to be added to the list!

This wiki was written by Ryan Ressmeyer. You can reach me by email at [ryanress@uw.edu](ryanress@uw.edu).
