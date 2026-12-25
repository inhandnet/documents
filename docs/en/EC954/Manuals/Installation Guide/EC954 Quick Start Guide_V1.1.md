# EC954 Quick Start Guide

# Part 1: Quick Installation (Step-by-Step)

> **You need to:** Unbox → Mount the device → Connect power and Ethernet → (If using cellular) **Power off** to install SIM and connect antennas → Power on → Set PC to same subnet → Open Web in browser.
> **Then:** Scroll down to **Part 2** for packing list, LED meanings, mounting details, pinouts, and more.

## Must-Read Summary (Before wiring and powering on)

| Item | Requirement |
|------|-------------|
| Power Supply | **12 to 48 V DC**, two-pin terminal **V+ / V−** (or supplied adapter); **PWR solid on** means powered. |
| SIM / Micro SD | **Must power off** to install or remove; **no hot-swap**. |
| USB Storage | Supports hot-plug; **enter `sync` before disconnecting** to prevent data loss. |
| Cellular / Wi-Fi / GNSS Antennas | Screw into matching **silkscreen** SMA connectors; quantity varies by model (see Product Specification Ordering Information). |
| Factory Restore | **Do not power off** during the 30-second restoration state (WARN and ERROR blinking, STATUS off), or files may be lost. |

## Step 1: Check the device against the physical unit and identify panel and interface areas

Take the EC954 out of the box and compare it with the front and rear panels below. Locate the Ethernet ports, power terminal, serial ports, SIM slots, antenna connectors, and Micro SD slot.

![Front Panel](images/EC954_front_panel_terminal_EN.png)

![Rear Panel](images/EC954_rear_panel_terminal_EN.png)

For the full panel layout, see §2.2.

## Step 2: Mount the device to a DIN rail or cabinet

Align the DIN rail mounting plate on the bottom of the EC954 with a standard DIN rail and snap it into place. If you prefer wall mounting, attach the wall mounting kit (purchased separately) to the bottom panel first, then fix the device to the wall.

<p><img src="images/EC954_DIN_rail_terminal_EN.png" alt="DIN rail mounting" width="25%"></p>

For detailed DIN rail and wall mounting steps, see §2.4.

## Step 3: Connect power and Ethernet

Strip the power cable and insert the V+ and V− wires into the DC terminal block. Tighten the screws. Connect the other end of the power cable to a 12–48 V DC source. Insert an Ethernet cable into any of the four RJ45 ports.

![DC Input](images/EC954_DC_terminal.png)

For Ethernet pinouts and serial port wiring, see §2.5.1 and §2.5.2.

## Step 4: (If using cellular) Power off to install SIM and connect antennas

**Make sure the device is powered off.** Use the detachable pin from the accessory box to eject the SIM tray. Place the SIM card into the tray and push it back into the slot. Screw the required antennas into the SMA connectors according to the silkscreen labels.

![SIM Card Installation](images/img_07608a73.png)

![Antenna Installation](images/img_f008a567.png)

For SIM slot details and the antenna name table, see §2.5.6.

## Step 5: Power on and confirm the device is ready

Apply power. The **PWR** LED should light up solid. After the system starts normally, the **STATUS** LED begins blinking.

If STATUS stays off for a long time, a startup abnormality or incomplete factory restore may be occurring. See §2.3 for full LED meanings.

## Step 6: Log in via PC and browser

1. Connect your PC to one of the EC954 Ethernet ports with a cable.

    <p><img src="images/EC954_ethernet_ports_terminal.png" alt="EC954 Ethernet ports" width="60%"></p>

2. Set your PC's IP address to the same subnet as the connected port:

    | Port | Default IP |
    | :---: | :---: |
    | ETH 1 | 192.168.3.100 |
    | ETH 2 | 192.168.4.100 |
    | ETH 3 | 192.168.5.100 |
    | ETH 4 | 192.168.6.100 |

3. Open a browser and enter the corresponding HTTPS URL (for example, `https://192.168.4.100:9100` when connected to ETH 2).
4. When the certificate warning appears, accept it and continue.
5. Log in with the default account:
    - Username: **adm**
    - Password: **123456**

![Web Login](images/img_692da068.png)

> **Note:** Not all EC954 models support the WEB interface management function. Refer to the Ordering Information section in the EC954 Series Edge Computer Datasheet for details.

For SSH login and troubleshooting, see §2.7.

## Installation Self-Check

- ☐ Device is securely mounted (DIN rail or wall).
- ☐ Power and Ethernet are connected; if using cellular, SIM and antennas are in place.
- ☐ **PWR is solid on** and **STATUS is blinking**.
- ☐ Browser opens the Web login page and login is successful.

If STATUS stays off or WARN/ERROR are blinking unexpectedly, check the LED table in §2.3. For a factory restore, see §2.7.

---

# Part 2: Detailed Information

## 2.1 Packing List

### Standard Accessories

| No. | Name | Quantity | Unit | Remarks |
| --- | --- | --- | --- | --- |
| 1 | EC954 Host | 1 | pc | — |
| 2 | Wi-Fi Antenna | 1 | pc | Depending on device model |
| 3 | GNSS Antenna | 1 | pc | Depending on device model |
| 4 | Cellular Antenna | 1 | pc | Depending on device model |
| 5 | Detachable Pin | 1 | pc | For SIM tray ejection |
| 6 | Warranty Card | 1 | pc | — |

### Optional Accessories

| No. | Name | Quantity | Unit | Remarks |
| --- | --- | --- | --- | --- |
| 1 | Power Adapter | 1 | pc | — |

> For specific antenna support by model, see the Ordering Information section in the EC954 Series Edge Computer Product Specification.

## 2.2 Product Structure and Identification

EC954 is a high-performance multi-interface edge computer with a built-in RKNN NPU (1.0 TOPS), expandable up to 26 TOPS with an optional Hailo-8 module. It is equipped with ARM Cortex-A55 2.0 GHz quad-core processor to provide a powerful computing platform. The product adopts the distribution version of Linux system, providing users with a flexible and diverse secondary development environment. It supports security features such as Secure Boot and TPM2.0 to ensure software and data security. With built-in DeviceSupervisor™ Agent (DSA) service, users can easily collect, process and upload data to the cloud, and support DeviceLive cloud management.

### Front Panel

![Front Panel](images/EC954_front_panel_terminal_EN.png)

### Rear Panel

![Rear Panel](images/EC954_rear_panel_terminal_EN.png)

The EC954 provides an API interface that users can call to detect the state of programmable keys and then implement their own key logic.

## 2.3 LEDs and Reset Key

The EC954 has 12 LEDs to indicate the power supply and system operating status.

### 2.3.1 Running Status LEDs

| LED | Name | Definition |
| --- | --- | --- |
| PWR | Power indicator | Power On and always on |
| STATUS | System operation status indicator | When the system starts normally, STATUS blinks, and if an abnormality occurs during the system startup phase resulting in a system startup failure; or if the factory restore operation has not yet been completed, STATUS goes out for a long time. |
| WARN | Warning indicator | The WARN lamp blinks when a warning exception occurs in the system and a system upgrade or factory restore has not been completed. |
| ERROR | Error indicator | The Error light blinks when a serious system error has occurred and a system upgrade or factory restore has not been completed. |
| SIM1 | SIM1 card indicator | Always on when SIM 1 is selected for dialling, long off when SIM 2 is selected for dialling or when dialling is switched off. |
| SIM2 | SIM2 card indicator | Always on when SIM 2 is selected for dialling, long off when SIM 1 is selected for dialling or when dialling is switched off. |
| USER1 | User programmable indicator 1 | Default off, user programmable control |
| USER2 | User programmable indicator 2 | Default off, user programmable control |
| 4G/5G | Cellular network connection status indicator | Always on after successful dialling |

### 2.3.2 Cellular Signal Strength LEDs

| LED | No Signal | Weak Signal (RSSI < -90) | Medium Signal (-90 <= RSSI < -70) | Strong Signal (RSSI >= -70) |
| --- | --- | --- | --- | --- |
| L1 | OFF | ON | ON | ON |
| L2 | OFF | OFF | ON | ON |
| L3 | OFF | OFF | OFF | ON |

### 2.3.3 Factory Restore LED Indication

In addition to the combination of L1, L2, and L3 signals to indicate cellular signal strength, there is also a set of LED combinations to mark the process of restoring the factory.

| LED | State |
| --- | --- |
| WARN | Blinking |
| ERROR | Blinking |
| STATUS | OFF |

After the execution of restoring factory settings, the system will perform a reboot. After the reboot is completed, the restoration of the factory is not completed; at this time, the WARN light and ERROR blinking, STATUS off. In this state, the device cannot be powered off, otherwise it may lead to the loss of some files and affect the system function. This state will last for 30 seconds. When the restoration of factory is completed, WARN and ERROR are off and STATUS is blinking.

## 2.4 Mechanical Installation

### 2.4.1 DIN Rail: Installation

The mounting plate for the DIN rail is attached to the lower panel of the EC954.

1. Snap the top hook of the DIN rail mounting plate into the top of the DIN rail bracket.
2. Slowly push the device forward in the direction of the DIN rail bracket so that the bottom end of the DIN rail snaps into place.

<p><img src="images/EC954_DIN_rail_terminal_EN.png" alt="DIN rail mounting" width="25%"></p>

### 2.4.2 Wall Mounting

The EC954 can be mounted using a wall mounting kit, which needs to be purchased separately.

**Step 1:** Secure the wall mounting kit to the lower panel of the EC954 using the screws.

![Wall mounting kit installation](images/EC954_wall_mount_1_terminal.png)

**Step 2:** Once the wall mounting kit has been successfully fixed to the EC954, use the screws to fix the EC954 to the wall or cabinet.

![Wall mounting](images/EC954_wall_mount_2_terminal.png)

## 2.5 Connections and Wiring

### 2.5.1 Ethernet

The EC954 has four RJ45 Ethernet ports that support 10M/100M/1000M adaptive rates.

![RJ45 Pinout](images/img_d6738630.png)

| RJ45 Pin Number | 10M/100M | 1000M |
| --- | --- | --- |
| 1 | TX+ | TRD(0)+ |
| 2 | TX- | TRD(0)- |
| 3 | RX+ | TRD(1)+ |
| 4 | - | TRD(2)+ |
| 5 | - | TRD(2)- |
| 6 | RX- | TRD(1)- |
| 7 | - | TRD(3)+ |
| 8 | - | TRD(3)- |

### 2.5.2 Power and Serial Ports

**Power Input**

The EC954 supports 12 to 48 VDC power supply. After removing the factory supplied power adapter from the accessory box, insert the adapter terminals into the DC port of the EC954 and connect the power adapter. When the PWR power indicator lights up, it means that the device has been properly powered up.

![DC Input](images/EC954_DC_terminal.png)

**Serial Ports**

EC954 has 12 serial ports, all on the rear panel. P1–P4 support RS-232, RS-485, or RS-422 communication, configurable in software. P5–P12 are fixed to RS-485.

P1–P4 share the 32-pin terminal block labeled "RS232/485/422" on the rear panel. When you face the rear panel, the lower row has the odd-numbered pins 1–31 from left to right (P1 and P2), and the upper row has the even-numbered pins 2–32 from left to right (P3 and P4).

![P1–P4 terminal pin numbers](images/EC954_serial_terminal_P1-P4_pinout.png)

Pins in the same row have the same function on each port:

| P1 Pin | P2 Pin | P3 Pin | P4 Pin | RS-232 | RS-422 | RS-485 |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 1 | 17 | 2 | 18 | DSR | — | — |
| 3 | 19 | 4 | 20 | RTS | TXD+ | — |
| 5 | 21 | 6 | 22 | TXD | TXD- | — |
| 7 | 23 | 8 | 24 | RXD | RXD+ | Data+ |
| 9 | 25 | 10 | 26 | DCD | RXD- | Data- |
| 11 | 27 | 12 | 28 | CTS | — | — |
| 13 | 29 | 14 | 30 | DTR | — | — |
| 15 | 31 | 16 | 32 | GND | GND | GND |

P5–P12 share the 24-pin terminal block labeled "RS485" on the rear panel. Each port uses three pins: Data+, Data-, and GND. When you face the rear panel, the lower row has the odd-numbered pins 1–23 from left to right (P5–P8), and the upper row has the even-numbered pins 2–24 from left to right (P9–P12).

![P5–P12 terminal pin numbers](images/EC954_serial_terminal_P5-P12_pinout.png)

| Port | Data+ Pin | Data- Pin | GND Pin |
|:---:|:---:|:---:|:---:|
| P5 | 1 | 3 | 5 |
| P6 | 7 | 9 | 11 |
| P7 | 13 | 15 | 17 |
| P8 | 19 | 21 | 23 |
| P9 | 2 | 4 | 6 |
| P10 | 8 | 10 | 12 |
| P11 | 14 | 16 | 18 |
| P12 | 20 | 22 | 24 |

### 2.5.3 CAN Interface

The EC954 has a 2-way CAN bus interface that supports the CAN 2.0A/B standard. CAN2 is compatible with CAN FD up to 5Mbps.

CAN1 and CAN2 are 3-pin terminal blocks with the same pin assignment. When you face the front panel, CAN1 is the upper row and CAN2 is the lower row. The pins from left to right are CAN_H, CAN_L, and GND.

![CAN terminal pinout](images/EC954_CAN_terminal_pinout.png)

| Identification | Function Description |
|:--------------:|----------------------|
| CAN_H | CAN high-level data line |
| CAN_L | CAN low-level data line |
| GND | Ground |

### 2.5.4 Digital Input

<p><img src="images/EC954_DI_terminal.png" alt="Digital input terminal" width="60%"></p>

| Interface Identification | Features | Descriptions |
| --- | --- | --- |
| COM | DI Common | 4 digital inputs (DI)<br>Dry contact state "1": closed; "0": open<br>Isolation: 3000 VDC |
| DI0 | Digital Input 0 Connector | |
| DI1 | Digital Input 1 Connector | |
| DI2 | Digital Input 2 Connector | |
| DI3 | Digital Input 3 Connector | |

### 2.5.5 Digital Output

<p><img src="images/EC954_DO_terminal.png" alt="Digital output terminal" width="60%"></p>

| Interface Identification | Features | Descriptions |
| --- | --- | --- |
| GND | DO ground terminal | 4 digital outputs (DO)<br>Isolation: 3000 VDC |
| DO0 | Digital Output 0 Connector | |
| DO1 | Digital Output 1 Connector | |
| DO2 | Digital Output 2 Connector | |
| DO3 | Digital Output 3 Connector | |

### 2.5.6 Cellular SIM and Antennas

**SIM Cards**

EC954 supports 2 SIM card slots. SIM card needs to be installed in power off state. Take the card removal pin out of the accessory box and press the corresponding pin hole to remove the corresponding SIM card tray. Install the SIM card into the SIM card tray and press the tray back into the slot to complete the SIM card installation.

![SIM Cards](images/img_07608a73.png)

> **Attention:** SIM cards must be installed or removed with the device powered off. Hot-swap is not supported.

**Antennas**

EC954 has a total of 7 antenna interfaces. Different models are equipped with different numbers of antennas. Specific models corresponding to the antenna support can be found in the "EC954 Series Edge Computer Product Specification" in the "Ordering Information" section.

| Identification | Name |
| --- | --- |
| ANT1 | 4G LTE Main Antenna/5G Antenna |
| ANT2 | 4G LTE Diversity Receiver Antenna/5G Antenna |
| GNSS | GNSS antenna |
| ANT3 | 5G antenna |
| ANT4 | 5G antenna |
| WiFi1 | WiFi antenna |
| WiFi2 | WiFi antenna |

The product model shown below is EC954-FQ58-B, which supports 2 cellular antennas, 2 WIFI antennas and 1 GNSS antenna. Screw the required antennas into the corresponding SMA antenna connector to complete the antenna installation, as shown in ANT1.

![Antenna Installation](images/img_f008a567.png)

### 2.5.7 USB and Micro SD

**USB Interface**

The EC954 provides two USB 2.0 Host ports, which are mainly used for expanding storage devices and connecting a mouse and keyboard.

EC954 supports USB storage device hot-plugging. EC954 mounts all partitions of USB storage devices automatically to the `/mnt/` path. The mount folder is named `usb_<node>_<num>`, where `<node>` is the device node name of the partition and `<num>` is a number from 0 to 9.

> **Attention:** Before disconnecting a USB mass storage device, run the `sync` command to prevent data loss, and exit the `/mnt/usb_<node>_<num>` directory. If you stay in this directory, the automatic unmount fails. In this case, run `sudo umount /mnt/usb_<node>_<num>` to unmount the device manually.

**Micro SD Card**

The EC954 has one Micro SD card slot. The Micro SD card does not support hot-swap and must be installed or removed with the device powered off. EC954 mounts all partitions of the Micro SD card automatically to the `/mnt/` path. The mount folder is named `sd_<node>_<num>`, where `<node>` is the device node name of the partition and `<num>` is a number from 0 to 9.

To install a Micro SD card, remove the protective case. Install the Micro SD card into the SD card slot located on the left panel of the EC954.

![Micro SD Card](images/img_b0320ea2.png)

> **Attention:** Micro SD cards must be installed or removed with the device powered off. Hot-swap is not supported.

### 2.5.8 mSATA Hard Drive Interface

EC954 supports mSATA hard drive. Factory default does not come with mSATA hard drive. If users have large capacity storage needs, they need to purchase their own mSATA hard drive. You can also consult with InHand for mSATA purchase.

The installation procedure is shown below:

**Step 1:** Use a screwdriver to open the protective casing of the hard disc.

![mSATA Step 1a](images/img_ed65dd8c.png) ![mSATA Step 1b](images/img_3b48cbf6.png)

**Step 2:** Align the drive with the slot, push it to the right and snap it into place; use the M2 screws to secure the right side of the drive.

![mSATA Step 2a](images/img_1ce431e8.png) ![mSATA Step 2b](images/img_5e62296f.png)

**Step 3:** Reinstall the removed protective housing back into the EC954.

## 2.6 Power and Environmental Specifications

| Item | Specification |
| --- | --- |
| Input Voltage | 12 to 48 VDC (two-pin terminal, V+, V-) |
| **Standby Power** | 120 mA to 200 mA @ 12 V |
| **Operating Power** | 150 mA to 320 mA @ 12 V |
| **Peak Power** | 320 mA @ 12 V |
| **Operating Temperature** | -20 to 70 °C (-4 to 158 °F) |
| **Storage Temperature** | -40 to 85 °C (-40 to 185 °F) |
| **Environmental Humidity** | 5% to 95% (non-condensing) |

## 2.7 First Login and Factory Reset

### Web Login

Connect to the EC954 using the following default IP address:

| Port | Default IP |
| --- | --- |
| ETH 1 | 192.168.3.100 |
| ETH 2 | 192.168.4.100 |
| ETH 3 | 192.168.5.100 |
| ETH 4 | 192.168.6.100 |

**Step 1:** Interconnect the PC and EC954.

Insert one end of the cable into any of the EC954's network ports, and the other end into the computer's network port. Set the computer's IP address to the same network segment as the device interface address.

<p><img src="images/EC954_ethernet_ports_terminal.png" alt="EC954 Ethernet ports" width="60%"></p>

**Step 2:** Open a browser and enter the corresponding HTTPS URL.

For example, when connected to ETH 2: `https://192.168.4.100:9100`

Initial login account: adm

Initial login password: 123456

![Web Login](images/img_692da068.png)

> **Note:** Not all EC954 models support the WEB interface management function. Please refer to the "Ordering Information" section in the EC954 Series Edge Computer Datasheet for specific support.

### SSH Login

Use Linux native commands for network management and system administration, or download PuTTY (free software) to establish an SSH connection to the EC954 in a Windows environment.

![SSH Connection](images/img_3b3096f3.png)

The default username for login is on the back panel of the device.

### Factory Restore

1. Press and hold the factory reset button for 10 to 20 seconds until the WARN indicator stays on.
2. Release the button after the WARN indicator stays on.
3. The ERROR indicator flashes several times, and the device restarts to perform the factory reset.
4. After the restart, the WARN and ERROR indicators flash and STATUS is off. After about 30 seconds, WARN and ERROR stop flashing and STATUS starts flashing. The factory reset is complete.

After the execution of restoring factory settings, the system will perform a reboot. After the reboot is completed, the restoration of the factory is not completed; at this time, the WARN light and ERROR blinking, STATUS off. In this state, the device cannot be powered off, otherwise it may lead to the loss of some files and affect the system function. This state will last for 30 seconds. When the restoration of factory is completed, WARN and ERROR are off and STATUS is blinking.

## 2.8 Related Documents

| Need | Document |
|------|----------|
| Product introduction, USB/SD details, configuration and troubleshooting | EC954 User Manual |
| Ordering information and antenna models | EC954 Series Edge Computer Product Specification |
| Software and announcements | [www.inhand.com](http://www.inhand.com) |

## 2.9 Legal Information

### Copyright Statement

© 2024 InHand Network reserves all rights.

### Trademark

The InHand logo is a registered trademark of InHand Network.

All other trademarks or registered trademarks in this manual belong to their respective manufacturers.

### Disclaimers

Our company reserves the right to make changes to this manual, and any subsequent changes to the product will not be notified separately. We are not responsible for any direct, indirect, intentional or unintentional damage or hidden dangers caused by improper installation or use.
