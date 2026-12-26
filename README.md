<p align="center"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="images/atom-n6-reverse.svg">
  <img src="images/atom-n6-signature.svg" width="232" alt="Atom N6 by Coulomb">
</picture></p>
<p align="center"><strong>Embedded vision and on-device inference</strong><br>Designed by Coulomb</p>
<p align="center"><a href="docs/Atom-N6-Datasheet.pdf">Datasheet · Rev 14</a> · <a href="docs/Atom-N6-Schematics.pdf">Schematics</a> · <a href="enclosure/facet/">Facet 3010</a> · <a href="https://studio.coulomb.cc/">Studio</a> · <a href="LICENSE">CERN-OHL-S-2.0</a></p>

<p align="center"><img src="images/atom-n6-hero.png" alt="Black Atom N6 board showing the processor, camera connector and USB-C port" width="680"></p>

# Atom N6 by Coulomb

Atom N6 is a 57 × 35 mm development board built around the STM32N657. It connects a two-lane CSI-2 camera to an Arm Cortex-M55 processor and Neural-ART accelerator. A parallel RGB port drives a display, while the onboard microphone and motion sensors support audio and movement projects.

[Coulomb](https://coulomb.cc/) · [Documentation](https://docs.coulomb.cc/) · [Community](https://community.coulomb.cc/)

**Prototype status** · Fit and inspect U2 before applying power. The first assembly stage fits 185 parts. The completed board has 186. The renders show the completed board with an illustrative black finish. The prototype specifies green solder mask.

This repository contains the schematic project, hardware guides, IMU header and enclosure. The PCB layout, fabrication outputs and factory placement files are outside this public release.

Start with the [engineering index](docs/Atom-N6-Schematics.pdf). Follow the section codes to trace a circuit, or use the J5 table to map an expansion contact to its STM32N6 ball.

| Component side · J1 camera | Underside · J2 display |
| :---: | :---: |
| ![Atom N6 front with USB-C on the left](images/assembled-top.png) | ![Atom N6 rear with the Coulomb mark and LCD connector on the left](images/assembled-bottom.png) |

## Start here

| Task | Files and datasheet pages |
| --- | --- |
| Connect a camera or LCD | [Hardware datasheet](docs/Atom-N6-Datasheet.pdf) · pinouts on pp. 14–15, panel and camera selection on pp. 49–51 |
| Print the case | [Facet 3010 assembly guide](enclosure/facet/) · [Tray](enclosure/facet/tray.step), [carrier](enclosure/facet/face.step) and [lid](enclosure/facet/lid.step) |
| Design a case | [Mechanical drawings and connector clearances](docs/Atom-N6-Datasheet.pdf#page=47) · pp. 47–48 |
| Read the sensors | [Arduino IMU driver and integration notes](firmware/arduino/) · pp. 18 and 52–53 |
| Bring up a board | [Six schematic sheets](docs/Atom-N6-Schematics.pdf) · SWD, USB and power on pp. 17 and 54 |

## Hardware

```text
IMX335 camera ── CSI-2 ──> STM32N657 ── RGB565 ──> LCD
                               │
                               ├── Neural-ART inference
                               ├── XSPIM port 2 ──> Quad NOR + octal xSPI RAM
                               └── USB HS / PDM microphone / motion sensors
```

| Subsystem | Design |
| --- | --- |
| Processor | STM32N657I0H3Q · Arm Cortex-M55 · Neural-ART accelerator |
| Memory | 32 MiB ISSI IS25WP256D-RHLE-TR quad NOR and 32 MiB Infineon S80KS2563GABHA020 octal xSPI RAM |
| Camera | J1 · two CSI-2 data lanes and clock · target module ST B-CAMS-IMX (Sony IMX335) |
| Display | J2 · RGB565 · target panel Adafruit 1680, 800 × 480 · TPS923610 backlight set to 40 mA nominal by R37 (5 Ω) |
| Connectivity | USB-C USB 2.0 HS, SWD and GPIO expansion |
| Audio and sensing | MP34DT05TR-A PDM microphone · LSM6DSL IMU · MMC5603NJ magnetometer |
| PCB | 57.00 × 35.00 mm · 8-layer FR-4 · 1.6 mm · ENIG |

With the component side up and USB-C on the left, both flex cables enter from the right. Flip the board to reach J2. BOOT0 has a 10 kΩ pull-down at R40.

## Power and memory bring-up

- **USB and battery.** Start with a current-limited 5 V bench supply. U21 controls the USB input ramp. U24 monitors VIN and U25 gates the auxiliary rails. Check USB startup, battery handoff and rail decay at light load. Use a protected single cell and charge it externally. Check CN2 polarity with a meter before mating the cable. Pin 1 is VBAT and pin 2 is ground.
- **Population.** Leave U7, C50, U14, LED1, R21 and R23 empty. Installing U7 would connect two regulator outputs. U28 supplies VDDA1V8 at a nominal 1.830 V. Measure it at both memories during startup and sustained transfers.
- **Shared pins.** XSPI1 selects U3 on PN1. XSPI2 selects U4 on PN12. Both use XSPIM port 2 for clock and IO0–3. U4 also uses IO4–7 and RWDS. Enable arbitration and verify that the chip selects never overlap.
- **First tests.** Bring up SWD from internal SRAM. Check single-line NOR boot separately from 40 MHz quad reads. Test RAM at 100 MHz with octal xSPI DDR commands. HyperBus framing is incompatible. Verify readback across both devices under camera and LCD load. These speeds are validation targets.
- **Display.** Keep the panel disconnected during first power-up. Verify the F1 protection path, R37 current setting and J2 pin polarity before connecting the backlight.

See the [ISSI flash datasheet](https://www.issi.com/WW/pdf/25LP-WP256D_128D.pdf), [Infineon RAM specifications](https://www.infineon.com/part/S80KS2563GABHA020) and [STM32N6 boot ROM guide](https://www.st.com/resource/en/user_manual/um3234-how-to-proceed-with-boot-rom-on-stm32n6-mcus-stmicroelectronics.pdf).

## Inside Atom N6

| Board assembly | Processor and connectors |
| :---: | :---: |
| [![Top and bottom populations separated from the PCB](images/exploded-assembly.png)](images/exploded-assembly.png) | [![Processor, memory and connectors raised above their land patterns](images/exploded-packages.png)](images/exploded-packages.png) |

The left view separates both component layers from the board. The right view lifts the processor, memory, USB-C, battery and camera connectors. Use the assembled views for part locations.

## Facet enclosure

<p align="center"><a href="enclosure/facet/"><img src="enclosure/facet/renders/assembled.png" alt="Atom N6 in the signal red and carbon Facet case" width="650"></a></p>

Facet 3010 keeps the fan inside a flat graphite lid. The red carrier directs air onto the processor and out through the side vents. The three pieces measure 64 × 43 × 28.6 mm together. Use a separate protected 5 V fan supply.

| USB-C and battery access | Inside the case |
| :---: | :---: |
| ![Port view](enclosure/facet/renders/ports.png) | [![Exploded case view](enclosure/facet/renders/exploded.png)](enclosure/facet/) |

**[Print and assembly guide](enclosure/facet/)** · [Assembly STEP](enclosure/facet/assembly.step) · [Fit checks](enclosure/facet/fit.json)

The viewing window lines up with the U17 RGB indicator. One bar marks RESET and two mark USER. The [fit model](enclosure/facet/envelopes.csv) represents the completed 186-part assembly. Check the battery plug, both flex cables and button travel on the first print.

## Read the schematics

Browse the [six-page circuit reference](docs/Atom-N6-Schematics.pdf) or open the [Atom N6 project](hardware/Atom%20N6.kicad_pro) in KiCad. Keep the symbol libraries and page template alongside the sheets. The [schematic reference table](NOTICE.md#schematic-references) maps each design citation to its original page.

| Sheet | Circuit | Start here |
| :--- | :--- | :--- |
| [00](docs/Atom-N6-Schematics.pdf#page=1) | Engineering index | Signal paths and sheet navigation |
| [01](docs/Atom-N6-Schematics.pdf#page=2) | STM32N6 and memory | U2, clocks, BOOT0, quad NOR and octal RAM |
| [02](docs/Atom-N6-Schematics.pdf#page=3) | Camera and connectors | J1, J2, CN1, FH1, CSI filters and backlight |
| [03](docs/Atom-N6-Schematics.pdf#page=4) | Power and USB-C | Input switch, source selection, supervisor and regulated rails |
| [04](docs/Atom-N6-Schematics.pdf#page=5) | Sensors and controls | Microphone, IMU, magnetometer, buttons and RGB LED |
| [05](docs/Atom-N6-Schematics.pdf#page=6) | UART and expansion | J5 signals and MCU ball assignments |

KiCad 10.0.5 confirmed that all 238 nets and 852 pin connections match the Rev 14 prototype schematic. The public project reports zero electrical errors and 172 footprint link warnings because it omits the layout libraries. Camera and USB signal quality, supply sequencing and thermal margins still need bench testing.

## Programming and sensors

Use the board’s SWD connector and development boot access for initial bring-up. Persistent firmware goes in the external ISSI quad NOR. A USB updater requires a compatible bootloader to be provisioned first. The schematic PDF documents the programming connector and boot signals.

The onboard IMU uses the 7-bit I²C address `0x6B`. Its identity register returns `0x6A`. Coordinate access to the shared sensor bus when streaming from the camera. See the [driver notes](firmware/arduino/README.md).

## License

The Atom N6 schematics are published under the [CERN Open Hardware Licence Version 2 — Strongly Reciprocal](LICENSE). See the [notices](NOTICE.md) for attribution.
