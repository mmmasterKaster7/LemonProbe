# LemonProbe

A project originally conceived for a small scale school hackathon, LemonProbe is a platform that takes a technically unique approach to WiFi device and footpath tracking while still remaining intuitive to general consumers.

## How does it work?

LemonProbe uses IEEE 802.11 probe request sniffing and IE fingerprinting/clustering of captured requests combined with the filtering and path loss estimation of RSSIs from associated RadioTap headers, paired with the use of an incrementally sweeping servo-mounted directional (panel) antenna in order to estimate position of WiFi enabled devices relative to a single main unit.

## How is LemonProbe different to alternatives?

Unlike other similar platforms, LemonProbe provides a highly accurate location estimate for discovered devices in a compact and cost effective single-unit form factor, combined with a consumer-friendly UI, creating a one-of-a-kind platform utilizing a technology which can be beneficial in many situations that would be otherwise inaccessible to the general public.

## Parts list

The parts I used to assemble my version of this platform in product form are as follows:

- Raspberry Pi 4 Model B (4GB RAM)
- Alfa Network AWUS036ACS
- Alfa Network APA-M25
- Waveshare 5 Inch HDMI LCD (H) and included cables/adapters
- GEEKSERVO 5KG 360° Dual Mode Servo
- 35W 10000mAh PD Power Bank
- Generic Acrylic Case with Exposed I/O and GPIO for Raspberry Pi 4B
- Basic 5V Case Fan (Always On)
- Generic 2M Usb-A M-F Cable

*This list is subject to change in terms of supported core components/parts, the less specific parts can easily be swapped out when replicating this setup.*  
*In my own setup, I also used zip ties, electrical tape, corrugated plastic, DuPont jumper wires, and a few LEGO technic bricks (to enable easy connection of external parts to LEGO technic connection points on the servo) in order to hold everything together in a practical form factor.*

## Wiring guide

The connections between components (listed in previous section) are as follows:

- Raspberry Pi USB-C (F) Power In -> Power Bank (via USB-C (M), my bank included a preinstalled cable)
- Raspberry Pi USB-A 3.0 (F) -> USB-A M-F Cable -> ALFA AWUS036ACS (via USB-A (M)) -> ALFA APA-M25 (via RP-SMA (F))
- Raspberry Pi USB-A 2.0 (F) -> Waveshare LCD Touchscreen Port (F) (via included USB-A (M) to Micro-USB (M) cable)
- Raspberry Pi Micro-HDMI 0 (F) -> Waveshare LCD Display In Port (F) (via included HDMI (M-M) cable and HDMI (F) to Micro-HDMI (M) converter)
- Raspberry Pi Pins 4 & 6 (M) -> Fan Positive and Negative DuPont Pins (F) (respectively)
- Raspberry Pi Pins 2, 14, and 32 (M) -> Servo VBUS, Ground, and PWM pins (F) (respectively)

## Example setup

<img width="5712" height="4284" alt="A4697129-6628-4F49-ABF9-3641714F6D09" src="https://github.com/user-attachments/assets/506e9f19-9889-433e-925a-ddfb98514784" />

*This image shows the unit I constructed at the hackathon.*

<img width="5707" height="2184" alt="1CC2C0F8-75DD-4A29-AE44-00CF738A33A5_1_201_a" src="https://github.com/user-attachments/assets/ff59d99d-01a2-4c7a-ac71-51e65d65b9c6" />

*Inside view of this unit*

## Note

The initial commit for this repo is **non-functional** and is here purely for the sake of preserving this project's code as it was by the end of the hackathon in order to accurately showcase how this project evolves over time.
