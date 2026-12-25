# Facet 3010 for Atom N6

**[Atom N6](../../) · [Rev 14 mechanical drawings](../../docs/Atom-N6-Datasheet.pdf#page=47) · [Print files](../)**

The three parts below fit together around a 57 × 35 mm board. This revision moves the viewing window to the populated U17 RGB indicator. Use the matching lid and carrier. The case is still awaiting a physical fit test.

<p align="center"><img width="670" src="renders/assembled.png" alt="Graphite lid with flush diagonal air slots and an inset C+ mark above a red exhaust band and black tray"></p>

The 30 mm fan sits inside the shell. Four pins locate the frame on the red deck. The lid traps it vertically and isolates the intake from the board compartment. Four screws enter from the bottom. The grille, controls and C+ inlay stay within one flat top surface.

**[Tray](tray.step) · [Red carrier](face.step) · [Lid](lid.step)** · [Assembly STEP](assembly.step) · [Parametric source](facet.py) · [Fit report](fit.json)

| Property | Nominal design |
|---|---|
| Envelope | 64 × 43 × 28.6 mm with fan, excluding leads and feet |
| Fan | 30 × 30 × 10 mm, 25 mm square pitch, assumed 2.9 mm bores |
| Retention | Four Ø2.28 mm tapered pins, 2.6 mm insertion, 0.6 mm ceiling gap and 0.24 mm gap to intake lip |
| Intake | Seven diagonal vents, 352 mm² clear over the 26 mm outlet |
| Exhaust | Twenty slots of 2.8 × 5.38 mm, 301 mm² combined, plus lower grille and port openings |
| Case screws | Four M1.6 × 25 mm fully threaded machine screws, low heads up to 3.8 mm diameter and 1.5 mm high |
| Captive nuts | Four M1.6 hex nuts, 3.2 mm across flats, 1.3 mm thick |
| Optional sink | Six straight fins, 10 × 10 × 4 mm, 0.2 mm insulating thermal bond |

The STEP assembly uses a solid fan envelope, board fasteners and an optional cooler. The renders add the populated board and illustrative rotor. The rotor, wiring, connectors and tolerances must be checked physically. Fan screws supplied with the motor are unused.

## Fit on the Rev 14 prototype

The model includes the 185 first-stage placements and U2 after installation. LED1, U7, C50, U14, R21 and R23 remain empty. The renders show an illustrative black board. The prototype specifies green solder mask.

| Check | What to verify on the first print |
| --- | --- |
| U17 window | Look straight through the 1.9 mm opening. Confirm that the fan frame clears the window and that the indicator is visible at the intended angle. |
| SW1 and SW2 | One bar marks RESET. Two mark USER. Both flexures must return freely. |
| CN2 and USB-C | Test the actual plugs and cable bends. CN2 uses a JST-shaped CAD proxy for the ZX-PH2.0-WT2P housing. Verify battery polarity separately. |
| J1 and J2 | Latch the camera cable before closing the top. Reach the LCD latch through the bottom opening. |
| U28 and CN1 | Check underside clearance and debug access before fastening the case. Keep the PCB unpowered during mechanical work. |

The [fit check](fit.json) found no interference between the case and the 186 component envelopes. The 1.6 mm sightline to U17 clears the nominal fan frame by 0.628 mm. The edge of the 1.9 mm opening has 0.478 mm clearance. These are model dimensions. Check the actual fan for lateral play before relying on the indicator.

| Access gauge | Smallest nominal gap to case or hardware |
| --- | ---: |
| Camera ribbon | 2.38 mm |
| Camera latch with the upper parts removed | 3.80 mm |
| LCD ribbon | 2.45 mm |
| LCD latch | 0.42 mm |
| USB plug shoulder | 0.88 mm |
| Battery plug | 0.60 mm |

## Gallery

| Controls and intake | Camera and LCD exits |
| :---: | :---: |
| ![Top controls](renders/controls.png) | ![Ribbon exits](renders/ribbons.png) |
| **Display side** | **Underside** |
| ![Display side](renders/display.png) | ![Tray and fasteners](renders/underside.png) |
| **USB and battery access** | **Three printed pieces** |
| ![USB end](renders/ports.png) | ![Print orientations](renders/print.png) |

## Printing and inspection

The three part files are already oriented for printing. Print tray floor down, red carrier skirt down, lid top down. The red C+ rises from the carrier through a matching lid opening. Use an insulating material qualified for the measured temperatures under sustained clamping load. Start with a 0.4 mm nozzle, 0.2 mm layers and a fit coupon for the pins, sliding nuts, cable eye, logo and bores. Use removable supports under the carrier deck and inspect all bridges and captive nut slots. Clear the flexures, deburr the holes and remove debris. No print or thermal life test has been completed.

<p align="center"><img width="440" src="renders/exploded.png" alt="Lid, fan, red carrier, PCB and tray separated vertically"></p>

## Assembly

1. Disconnect both supplies. Compare the actual [Micro Ohm fan](https://microohm-eg.com/cooling-fan-5v-for-raspberry-pi-3010-3x3-cm2/) with the frame, bore, rotor and cable gauges. Use the correct screw length measured from under the head. Insert each nut sideways from the center of the lid into the slot in its corner post. Confirm seating and thread engagement without bottoming.
2. Place the PCB USB-C left in the tray. Connect and latch the camera ribbon with the upper parts removed. Use the lower opening for the display latch. Leave tall headers out. Check the actual flex bends and plug clearance. The microphone is in the air stream.
3. If used, attach the small sink to U2 with its channels along the length of the board. Keep the insulating bond and metal clear of adjacent parts. Centre the sink on U2 and keep it clear of U3 and U4. The bare-chip option omits the sink and film.
4. Lower the red deck straight down over the board. Seat the fan on all four pins, with airflow into the deck and outlet toward U2. Use a narrow tie under the red bridge to strain-relieve the lead and exit through the adjacent lid notch. Avoid the blade path and leave a small service loop outside.
5. Fit the lid over the logo and plungers. Check the motor frame is captive. Keep the rotor clear of the inlet lip, including when displaced or vibrating. Reject excessive play or bowing. While supporting all three sections, insert the four screws from below. Tighten diagonally until the seams close without force. Do not clamp the fan bearings or bow the board.
6. Press the free end of each key with power off. One mark indicates RESET and two indicate USER. Confirm both release independently with a meter. Static switch gap is 0.311 mm. The separate flexure stops have a 0.45 mm gap at their own location. Measure actual tip travel. Check for binding, creep and fatigue.
7. Power the fan first from an independent protected 5 V supply. Do not use raw USB, a GPIO or 3.3 V. Verify polarity, start current and direction. Leave space below the tray and around the intake and exhausts. Keep battery cells away from hot exhaust.

## Cooling and service

[Micro Ohm](https://microohm-eg.com/cooling-fan-5v-for-raspberry-pi-3010-3x3-cm2/) gives 7,000 RPM ±10% and 90 mA maximum operating current. Delivered airflow against the case pressure, start and jam currents and bearing life remain unknown. The two-wire motor has no speed feedback to Atom N6. Measure flow, power, temperatures, noise and vibration with the actual camera and display. Check both cooler configurations, blocked vents, loss of fan power and hot restart under controlled supervision. This engineering grille carries no finger-protection or ingress rating. The PCB has no fan-failure interlock.

## Reproducibility

Run these commands from `enclosure/facet` with CadQuery 2.8.0 in a Python environment. The first command regenerates the STEP files and dimensions. The second checks them against the component envelopes and updates the fit report. To check the supplied STEP files as downloaded, run only the second command.

```sh
python facet.py
python verify.py
```

The [186 component envelopes](envelopes.csv) come from the KiCad 10.0.5 placed mesh, including packages supplied in VRML. Coordinates are in millimetres with KiCad Y negated. To convert to the case frame, subtract 127.90 from X, add 111.43 to Y and add 6.60 to Z. The [dimensions](dimensions.json) describe the nominal case and print orientation.

The checks cover printed solids, fasteners, the fan envelope, optional cooler, switch locations, U17 sightline and six static access gauges. The bond touches U2 intentionally. Component boxes represent CAD geometry. They do not include manufacturing tolerances, cable motion, board bow, optical brightness or thermal performance.
