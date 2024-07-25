# Introduction

At this point you should have an assembled camera system for either oblique or paraxial DPI eye tracking. This sections will cover how to integrate OpenIris into a neurophysiological experimental setup, which is assumed to comprise a control computer for monitoring eye position and displaying visual stimuli as well as a neural recording system for collecting and storing neural signals and trial metadata. OpenIris requires an additional computer, which can interface with the stimulus computer over either ethernet-based UDP or a USB analog ouput module ([ACCESIO USB-AO16-8E](https://accesio.com/product/usb-ao16-16a/#tab-order_tab)). This interface allows for realtime (latency <10ms) monitoring of gaze during experiments for control of potentially complex experimental paradigms. See the section "Incorporating Openiris Into Gaze-Monitored Experiments" for detailed instructions. After an experiment is complete, data collected by OpenIris can be temporally aligned with experimental data using a shared digital synchronization line for lossless, zero latency data analysis. See the page 'Synchronizing OpenIris With Neural Recording Systems' for a tutorial on how to perform this offline synchronization.

# Installing the Eye Tracker

<img src="assets/OpenIrisDPIExperiment.svg" width="80%">

The first task is to install the assembled eye tracker and ensure there is a clear view of the subject's eyes. The SpinnakerSDK comes with software called SpinView, which makes it easy to visualize the images captured by the camera. The left and right eyes should be centered in the frames of the left and right cameras, respectively. Do not point the cameras across the bridge of the nose. The goal then is to make sure the images captured by the cameras 1) have P4 visible within the pupil and in focus, 2) have the corneal reflection close to or within the pupil, and 3) have no other bright reflections in or near the pupil. Note that it is possible to track the purkinje reflections through polarizers or lenses. However, care must to be taken to ensure no glints or bright reflections fall within the pupil. Below is an example of the SpinView images from a functional ohDPI system:

<img src="assets/SpinViewohDPI.png" width="80%">

Both high and low magnification oblique systems have been tested with the cameras looking up at a 30 degree angle 18" from the eyes. Other angles and distances may be appropriate for DPI eye tracking as well, so experimentation is encouraged. Moving the cameras closer to the eyes increases magnification, which will reduce the frame-to-frame noise in the system since the Purkinje reflections become larger. Reducing the oblique angle may improve linearity and increase the range of eye orientations for which P4 is visible (i.e. not obscured behind the iris).

For the paraxial system, the hot mirror holders will need to be positioned along the rails to center the eyes vertically. The cameras themselves can then be swiveled to adjust the horizontal position of the pupil on the sensors. Finally, the illuminator must be angled such that the direct ray from the flashlight is blocked by the shroud, but the ray bouncing off the hot mirror clearly illuminates the eyes and surrounding area.

At this point you should be able to start OpenIris and track both eyes simultaneously once the tracking parameters have been dialed in. Instructions for how to set the parameters as well as a description of the eye tracking algorithm can be found on the [Algorithm and Parameters](Algorithm-and-Parameters) page. Congratulations, you now have a working dual-purkinje image eye tracker!

<img src="assets/OpenIrisSimulation.png" width = "80%">

# Incorporating Openiris Into Gaze-Monitored Experiments

The next task is to establish a connection between the OpenIris and stimulus computers to enable low-latency, gaze-contingent experimental paradigms. This can be achieved using either an ethernet connection or via analog voltage signals. To communicate over ethernet, first connect both computers on the same local network. OpenIris exposes port 9003 for UDP communication, and will return a json-formated string containing the pupil center, pupil diameter, the corneal reflection center, and 4th Purinje image center upon receiving the command "WAITFORDATA". Take a look at the provided [python example script](https://github.com/ryan-ressmeyer/OpenIrisDPI/blob/master/PythonUDP/openiris_udp_client.py) for implementation details.

To communicate using analog voltage signals, first make sure the USB output module is connected to the computer running OpenIris and powered on. First start OpenIris, then start OpenIrisDAC. It should automatically detect the USB module and assign the analog output channels as follows:

|Channel|Data|
|---|---|
|DAC 0|Left Eye X (P-CR / DPI)|
|DAC 1|Left Eye Y (P-CR / DPI)|
|DAC 2|Right Eye X (P-CR / DPI)|
|DAC 3|Right Eye Y (P-CR / DPI)|
|DAC 4|Left Eye Pupil|
|DAC 5|Right Eye Pupil|

You can then connect those channels to your system as necessary. OpenIrisDAC will persist state (i.e. gains, biases, and rotations) across sessions, and configurations can be saved to empty folders using File > Save Config. These configurations can then be loaded using File > Load Config and selecting the folder you saved the configuration files to.
