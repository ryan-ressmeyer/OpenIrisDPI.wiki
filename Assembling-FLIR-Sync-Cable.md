# Assembling the FLIR Synchronization Cable

### Background : 
It is straightforward, no extra circuitry or resistors or anything is required, and ALL cameras are wired the same (no "special wiring" for the "Master" camera -- because of the way things are wired, the software is free to pick _any_ camera as the master). I'm including the wire color/function table here for the GPIO cable. Note that the numbers are the internal "Line"/bit numbers as used by the software. These are NOT the physical connector pin numbers (which we don't care about, since we have the nice colored wires to work with).

|Color|I/O Line|Function|Description|
|---|---|---|---|
|Black|0|OPTO-IN|Opto-isolated Input|
|White|1|OPTO-OUT|Opto-isolated Output|
|Red|2|GPIO (or VOUT)|Non-isolated Input/Output (or power Output)|
|Green|3|GPI (or VAUX)|Non-isolated Input (or power input)|
|Blue|N/A|Opto GND|Opto-isolated Ground|
|Brown|N/A|GND|Camera Power Ground|

The wires should be connected together like this:

- **GROUND:** ALL the **Blue**  and  **Brown**  wires from ALL cameras should be connected together as a single circuit. This will connect the isolated and non-isolated grounds together. We don't need the isolation, and for the Strobe signal, we need to use an isolated I/O line together with a non-isolated one, so the grounds must be together.
- **TRIGGER:** The  **Red**  wires of all cameras should be connected together. This will be the shared Trigger line. It is nice that the RED line can be either an Input or an Output, so that the software can arbitrarily pick one camera to be the Master, and set its line to Output, and set all the other cameras to Input. The Master does not require special/different wiring from the rest of the cameras. Keeps things simple and flexible.
- **STROBE:** ALL of the **White** and  **Green** wires from ALL cameras should be connected together as a single circuit. The Green line is a non-isolated input, which conveniently has an internal "pull up" resistor, so that it will normally "float high" at 3.3V. This works perfectly with the White "isolated" Output line, which is not capable of driving a voltage high, but it _can_ pull a voltage low (it has a so-called "**[Open Collector](https://en.wikipedia.org/wiki/Open_collector)**" output). The software then picks any camera to be the Master, to use its White output line to drive the Strobe signal low on all of the Green lines.
- **Synchronized Digital Input:** Both of the **Black** wires from both cameras should be connected to form a single digital input line for both cameras. This line can be used to synchronize the eye tracker data with other data screams offline.

### Parts: 
1) 2x FLIR GPIO cables
2) 2x 5 port wire lever wire connectors (note that you can also solder)
3) 1x 2 port wire lever connector
4) 1x 3 port wire lever connectors

### Tools:
1) Wire strippers

<img src="assets/sync-1.jpg" width="600">

### Instruction:
1) Cut the GPIO wires down to 8" in total length. Remove the outer shielding to reveal 1.5" of the thin colored cables inside. Finally, strip ~1/4" off of the end of each of the colored wires.

<img src="assets/sync-2.jpg" width="400">

2) Connect all of the **Red** wires together using a 2 wire connector. 
3) Connect all of the **White** and **Green** wires together using a 5 wire connector. There will be one unused wire port because there are no 4 wire connectors included in the recommended kit.
4) Connect all of the **Blue**  and  **Brown** wires together using a 5 wire connector. The spare wire port on this connector should be used for the ground of the digital input line. 
5) Finally, connect all of the **Black** wires together using a 3 wire connector. The spare wire port on this connector should be used for the signal wire of the digital input line.

<img src="assets/sync-3.jpg" width="400">

### Next page: [Assembling the Illuminator](Assembling-the-Illuminator)
### Previous page: [Assembling the FLIR Cameras](Assembling-the-Cameras)