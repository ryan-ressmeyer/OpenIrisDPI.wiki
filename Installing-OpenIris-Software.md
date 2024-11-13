**All downloads are hosted in this Google Drive folder: [link]**(https://drive.google.com/drive/folders/1_FvEztKJajYbMAfjA-fZi6L3wr1QvoW3?usp=drive_link).

## Hardware Requirements

We have found that OpenIris running the OpenIrisDPI plugin can stably process images at a sampling rate of 500 Hz when running on a Windows 10 or 11 computer with an i9-12900K 12th generation Intel CPU and 16GB of DDR4 RAM memory (3600MHz). CPUs with more cores and higher clock speeds or RAM with higher speeds (DDR5) may further improve performance. A minimum of 512 GB of solid state drive storage is recommended to save video data from recording sessions if needed. Additionally, 2 USB 3.1 Gen ports are required to interface with the FLIR cameras. Most motherboards typically meet this specification.

## Installing OpenIrisDPI

1) Download SpinnakerSDK_FULL_3.2.0.57_x64.exe.
2) Install the SpinnakerSDK 3.2.0.57, using defaults except for selecting "Application Development" and unchecking "I will use GigE Cameras". 
3) Download OpenIrisDPI.zip from the latest release. Unzip onto the desktop or wherever you'd like to keep the folder.
4) Go into the "Plugins" folder and unblock each .dll file.
    * Right click a .dll file.
    * Select "Properties".
    * Click Unblock at the bottom.
    * Click apply.
    * TIP: This can also be done faster by sorting by file type, selecting a .dll, pressing alt+enter, then "k", then finally "a".
5) Download SampleVideos-ohDPI.zip and move the .avi files into the OpenIrisDPI folder (which contains the OpenIris.exe file).
6) (Optional) Make a shortcut to the OpenIris.exe file in the folder and put it on the desktop.

OpenIris with the OpenIrisDPI plugin is now installed! To test that everything is working properly, run the OpenIris.exe program, make sure "Simulation" is selected for the Eye Tracking System, and press the "Start Tracking" button. You should be greeted by the OpenIris GUI showing a sample video of a macaque fixating recorded using the ohDPI hardware configuration.

<p align="center">
    <img src="assets/OpenIrisSimulation-ohDPI.png" width="100%">
</p>

## Upgrading FLIR Camera Firmware

A recent firmware version is required for OpenIris to be able to retrieve the level of the digital input line from the FLIR cameras. Legacy firmware versions may result in the digital inputs (Int0 and Int1) being stuck low even if synchronization signals are being sent correctly. BFS-U3-16S2M-CS cameras often ship without this firmware version, so you probably have to install a new version. To do this, complete the folling steps:

1) If using BFS-U3-16S2M-CS cameras, download the 2307.0.177.0 firmware ([download link](assets/BFS-U3-16S2_2307.0.177.0.ez2)). Otherwise contact Teledyne for the most recent firmware version of your camera.
2) Connect a camera via usb to a computer with both the firmware and SpinView downloaded. Note that SpinView is automatically installed with the SpinnakerSDK.
3) Open SpinView. You should see a single camera detected in the "Devices" panel.
4) Right-click on the camera and select "Update Device Firmware".

<p align="center">
    <img src="assets/Firmware-menu.png" width="60%">
</p>

5) If the firmware version of the camera out of date (< 2306.0.653.0 for BFS-U3-16S2M-CS cameras), click on “Browse”, then select the downloaded firmware file, then press "Start".

<p align="center">
    <img src="assets/Firmware-update.png" width="60%">
</p>

6) Wait for the firmware update to complete, then check to be sure the device is running the correct firmware version.

<p align="center">
    <img src="assets/Firmware-version.png" width="60%">
</p>

7) Repeat steps 2-6 with the second FLIR camera.

## Installing OpenIrisDAC

OpenIrisDAC is a Python interface used to capture samples from OpenIris and export them as analog voltage signals using an ACCES USB-AO16-8E 8 Channel Analog Output [link](https://accesio.com/product/usb-ao16-16a/?attribute_pa_outputs=8&attribute_pa_res=16&attribute_pa_inputs=0). Note that this process has a frame to voltage lag of ~10ms, which is longer than some commercial eye trackers, but is sufficient for most online experimental paradigms. Using OpenIris' UDP or TCP interface will reduce this latency ([Python example code](https://github.com/ryan-ressmeyer/OpenIrisDPI/blob/master/PythonUDP/openiris_udp_client.py)). For analysis, it is recommended to synchronize OpenIris data with other experimental data post-hoc. See [Synchronizing OpenIris Data](Synchronizing-OpenIris-Data) for an overview and instructions.

To install OpenIrisDAC, follow these instructions:

1) Download and install "USB-AO16-16A Install.exe" to get the drivers for the ACCES USB-AO16-8E.
2) Download OpenIrisDAC.zip from the latest release and unzip it onto the desktop or wherever you like.
3) (Optional) Make a shortcut to OpenIrisDAC.exe and put it on the desktop.

When you open OpenIrisDAC, you should see the following GUI. OpenIrisDAC automatically detects any ACCES IO boards and assigns left eye gaze, right eye gaze, and pupil radius to its analog output channels automatically. You can manually adjust the algorithm (DPI vs. Pupil-Corneal Reflection), bias, gain, and rotation for each eye independently. The bias and gain of the pupil signal can be manually adjusted as well.

<p align="center">
    <img src="assets/OpenIrisDAC.png" width="80%">
</p>
