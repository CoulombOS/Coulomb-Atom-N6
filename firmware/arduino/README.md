# Atom N6 onboard IMU

Use [HeliosMotion.h](HeliosMotion.h) with the Helios Arduino core and its sensor-bus Wire implementation. The library and namespace retain their original names for compatibility. This header targets the [Atom N6 Rev 14 sensor circuit](../../docs/Atom-N6-Datasheet.pdf#page=18).

1. Back up the installed HeliosBoard library’s `src/HeliosMotion.h` and put this header in its place.
2. Include `HeliosMotion.h` in the sketch and construct a `Helios::MotionSensor`.
3. Call `begin()` once and check the result. Read into a `Helios::MotionSample` and use the sample only when `read(sample)` returns true. Acceleration is in g and angular velocity in degrees per second.

Check SWD and power first. Qualify the ISSI quad NOR loader and Infineon octal RAM setup separately before running from external memory.

The driver addresses the onboard LSM6DSL at 7-bit 0x6B. Its WHO_AM_I register (0x0F) returns 0x6A. The stock B-CAMS-IMX module’s IMU uses address 0x6A. Use the previous driver for older Helios boards with SA0 grounded. The current Helios Arduino camera-preview implementation reserves the sensor I²C controller after preview starts. Simultaneous preview and motion reads require coordinated bus access in that firmware.
