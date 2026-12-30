# EC3320 Series AI Edge Computer User Manual

## Preface Information

### Document Information

| Item | Content |
|------|---------|
| Applicable firmware | Linux 5.10 + Ubuntu 22.04 |
| Document version | Version 1.1 |
| Release date | December 2026 |

### Statement

First and foremost, InHand Networks thanks users for choosing its products. Prior to use, careful reading of this user manual is recommended. Observing the following statements will help maintain intellectual property rights and legal compliance, and ensure that the usage experience remains consistent with the latest product information. Should there be any questions or should written permission be required, the technical support team may be contacted at any time.

- **Copyright Notice**

The contents of this user manual are protected by copyright and are the property of InHand Networks and its licensors. No part of this manual may be excerpted, reproduced, or transmitted in any form or by any means without prior written permission.

- **Disclaimer**

Due to continuous updates in product technology and specifications, InHand Networks cannot guarantee that the information in this user manual is completely identical to the actual product. Therefore, InHand Networks assumes no liability for any disputes arising from discrepancies between actual technical parameters and this manual. Any product changes may be made without prior notice. InHand Networks reserves the right to make final changes and interpretations.

In addition, InHand Networks shall not be responsible for any direct, indirect, intentional, or unintentional damage or hidden trouble caused by improper installation or use.

- **Copyright Information**

The contents of this user manual are protected by copyright law. Copyright is owned by InHand Networks and its licensors. All rights reserved. No part of this manual may be used, copied, or distributed without prior written permission.

The software described in this manual is subject to a license agreement and may only be used in accordance with the terms of that agreement.

The InHand logo is a registered trademark of InHand Networks. All other trademarks or registered trademarks mentioned in this manual belong to their respective owners.

### GUI Conventions

The following symbols and conventions are used throughout this manual to facilitate understanding of the user interface and operation steps.

| Symbol | Meaning | Example |
|--------|---------|---------|
| `< >` | Indicates a variable or parameter that needs to be replaced with an actual value | `<IP address>` means a specific IP address needs to be entered |
| `" "` | Indicates text labels on the interface | Click the "Save" button |
| `→` | Indicates menu hierarchy or operation sequence | 【Network】→【Cellular】 |
| `【 】` | Indicates a menu or page name | Go to the 【System Settings】page |

### Technical Support
Email: support@inhandnetworks.com

URL: www.inhand.com

### How to Use This Manual

This manual is organized according to the following reading guide to help users quickly locate the required information.

- **First-time users**: Reading the following chapters in order is recommended: "Understanding the Device" → "Installation and First Use" → "Common Scenario Configuration" → "Function Description and Parameter Reference"
- **Existing device users**: The "Function Description and Parameter Reference" or "Appendix: Troubleshooting" chapters may be consulted directly
- **Cloud platform management users**: The "Common Scenario Configuration" chapter may be consulted for device remote management platform content (if applicable)

**Quick Jump by Task**

| Task | Corresponding Chapter | Estimated Time |
|------|----------------------|----------------|
| Understanding device appearance, interfaces, and indicators | [Understanding the Device](#chapter-1-understanding-the-device) | About 10 minutes |
| Installing and powering on the device for the first time | [Installation and First Use](#chapter-2-installation-and-first-use) | About 15 minutes |
| Configuring common usage scenarios | [Common Scenario Configuration](#chapter-3-common-scenario-configuration) | About 10–30 minutes |
| Looking up function parameters and configuration details | [Function Description and Parameter Reference](#chapter-4-function-description-and-parameter-reference) | As needed |
| Setting up a Wi-Fi hotspot (AP mode) | [4.2.1.2 Wi-Fi Configuration](#wifi-ap) | As needed |
| Controlling the USER LED | [4.3.4 USER LED](#434-user-led) | As needed |
| Adding storage in the M.2 slots | [4.3.5 M.2 Slots](#435-m2-slots) | As needed |
| Using TPM 2.0 | [4.4.1 TPM 2.0](#441-tpm-20) | As needed |
| Using the hardware watchdog | [4.4.2 Hardware Watchdog](#442-hardware-watchdog) | As needed |
| Enabling Secure Boot | [4.4.3 Secure Boot](#443-secure-boot) | As needed |
| Running AI models | [4.5 Programming Guide](#45-programming-guide) | As needed |
| Running Docker containers | [4.6 Using Docker](#46-using-docker) | As needed |
| Troubleshooting device problems | [Appendix: Troubleshooting](#appendix-a-troubleshooting) | As needed |


# Chapter 1: Understanding the Device

## Overview

The EC3320 Series AI Edge Computer is an industrial computing platform based on the Rockchip RK3588 platform with Hailo-8 AI computing power expansion, designed for artificial intelligence applications at the edge. The system provides 2 RS-232 serial interfaces, 2 RS-485 serial interfaces, 1 CAN 2.0A/B LAN controller, 4 isolated digital inputs and 4 isolated digital outputs, 4 LED indicators (network, system status, user-programmable, and power), 2 Gigabit Ethernet interfaces, 1 USB Type-C 3.0 OTG port, 4 USB 3.0 Host ports, 2 HDMI video outputs, 1 microphone connector, 1 speaker output connector, 1 SIM card slot supporting 2 Nano SIM cards, 1 RESET system reset button, and 1 ON/OFF switch button. The device supports cellular connectivity via 4G/5G modules, Wi-Fi/BLE, and GNSS positioning, making it suitable for industrial AI deployment scenarios such as machine vision, intelligent edge analytics, and IoT gateway applications.

## Packing List

| Item | Quantity | Remarks |
|------|----------|---------|
| EC3320 Host | 1 | - |
| Power Adapter | 1 | Optional Equipment |
| Ethernet Cable | 1 | Standard Equipment |
| Cellular Antenna | 2 or 4 | Standard Equipment (EC3320-NRQ3: 4; EC3320-FQ09: 2; EC3320-EN00: none) |
| Wi-Fi Antenna | 2 | Standard Equipment |
| GNSS Antenna | 1 | Standard Equipment |
| DIN Rail Mounting Accessories | 1 | Standard Equipment |
| SIM Ejector Pin | 1 | Standard Equipment |
| Warranty Card | 1 | - |

## Appearance and Interfaces

<p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1726621016803-af7b2f71-d1d5-40d7-a8e5-ec40467c5a14-951110.webp" alt="EC3320 front panel interfaces" width="70%"></p>

<p align="center"><strong>Figure 1-1 EC3320 Front Panel Interfaces</strong></p>

<p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1725941931239-ed013028-9f46-48b1-9155-36edd1b24ed5-633060.webp" alt="EC3320 right panel interfaces" width="70%"></p>

<p align="center"><strong>Figure 1-2 EC3320 Right Panel Interfaces</strong></p>

<p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1726649811890-1aacc365-a594-4963-9168-b96c3b31c344-506655.webp" alt="EC3320 mechanical dimensions" width="100%"></p>

<p align="center"><strong>Figure 1-3 EC3320 Mechanical Dimensions</strong></p>

| Interface | Position | Function |
|-----------|----------|----------|
| PWR Power Indicator | Front panel | Indicates system power-on status (red LED) |
| STATUS System Status Indicator | Front panel | Indicates system operation status (green LED) |
| 4G/5G Network Status Indicator | Front panel | Indicates cellular network connection status (green LED) |
| USER Programmable Indicator | Front panel | User-programmable LED status logic (green LED) |
| DC-IN Power Input | Front panel | DC 9–36 V power input connector |
| COM1/COM2 RS-232 | Front panel | 2 x RS-232 serial interfaces (5PIN industrial terminals) |
| COM3/COM4 RS-485 | Front panel | 2 x RS-485 serial interfaces (5PIN industrial terminals) |
| ETH1/ETH2 Ethernet | Front panel | 2 x 10/100/1000 Mbps Ethernet interfaces. ETH1 is a standalone Ethernet interface; ETH2 has two external switch ports |
| USB 3.0 Host | Front panel | 4 x USB 3.0 Type-A ports |
| USB 3.0 OTG | Front panel | 1 x USB Type-C 3.0 OTG port |
| CAN | Front panel | 1 x CAN 2.0A/B interface, max rate up to 1 Mbps |
| HDMI1/HDMI2 | Front panel | 2 x HDMI video outputs, maximum resolution 4096 x 2304 @60Hz |
| DI (Digital Inputs) | Front panel | 4 x isolated digital inputs, supports wet and dry nodes |
| DO (Digital Outputs) | Front panel | 4 x isolated digital outputs, open-drain mode |
| MIC | Right panel | 3.5 mm microphone audio jack |
| SPK | Right panel | Speaker output, supports 2 x 8Ω/5W |
| SIM Card Slot | Right panel | 1 x slot supporting 2 Nano SIM cards |
| RESET Button | Right panel | System reset pinhole button |
| ON/OFF Button | Right panel | Power on/off flick switch button |
| Grounding Screw | Right panel | System grounding connection (16AWG green-yellow wire recommended) |
| SMA Antennas | Right panel | 7 x SMA connectors: 4 for cellular, 2 for Wi-Fi, 1 for GNSS |
| M.2 Slots | Internal | 1 x M-KEY 2242/2280 for an NVMe SSD or Hailo-8 AI module, 1 x B-KEY 2242 for a SATA SSD, see [4.3.5 M.2 Slots](#435-m2-slots) |

## LED Indicators

<p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1726621040998-f55a7865-241e-4394-bedc-901027232312-950309.webp" alt="EC3320 front panel LED indicators" width="70%"></p>

<p align="center"><strong>Figure 1-4 EC3320 LED Indicators</strong></p>

| LED | State | Meaning |
|-----|-------|---------|
| PWR | Off | System is powered off |
| | On (red) | System is powered on |
| STATUS | Off | System is not operating |
| | Flashing (1 Hz, green) | System is operating normally |
| 4G/5G | Off | Cellular function is disabled or device is not powered on |
| | On (green) | Cellular network is connected successfully |
| | Flashing (green) | Cellular network is not connected |
| USER | Off | User-programmable LED is off |
| | On (green) | User-programmable LED is on (logic configurable by user, see [4.3.4 USER LED](#434-user-led)) |

## Factory Reset

> **Warning**: A factory reset erases all user data on the device, including user files, software that you installed, Docker images and containers, and all network and system settings. The data cannot be recovered. Back up important data first.

<p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1725942765080-2c04dd8f-1b5e-4352-87cb-3da3b4877444-747244.webp" alt="RESET pinhole button" width="70%"></p>

<p align="center"><strong>Figure 1-5 RESET Pinhole Button</strong></p>

There are three ways to reset the device:

- On the web interface, select System -> Others and click Reset next to System Reset.
- In a terminal, run `sudo update reset`, type `yes`, and press Enter. Any other input cancels the reset.
- Use the RESET button as described below.

To reset the device with the RESET button:

1. Ensure the system is running normally.
2. Locate the RESET pinhole button on the right panel of the device.
3. Press and hold RESET for 10 seconds and wait for the system status light to change from blinking to constantly on.
4. Release the button within 10 seconds after the light turns constantly on. The device then restores its factory default settings. If the button is held for more than about 20 seconds in total, the reset is not performed.

Alternatively, hold down the RESET button before turning on the power, and keep holding it for about 5 seconds after the power has been turned on until the system status light turns constantly on. Then release it within 5 seconds. The device will enter a system reset state (return to the factory system state). If the button is held longer, the reset is not performed. If the light has not turned constantly on after about 10 seconds, the installed firmware does not support this method. In that case, start the system and use the steps above.

> **Note**: The RESET button is enabled by default. To disable it, log in to the web interface, select System -> Basic -> "Security Setting", turn on "Disable Hardware Reset Button", and save the setting.

## Default Settings

| Parameter | Default Value |
|-----------|---------------|
| System username | (Printed on the device nameplate) |
| System password | (Printed on the device nameplate) |
| Default Ethernet address | (Printed on the device nameplate) |
| Web management username | adm (see the nameplate if the device has a unique password) |
| Web management password | 123456 (see the nameplate if the device has a unique password) |
| Web management port | 9100 (HTTPS) |


# Chapter 2: Installation and First Use

## 2.1 Pre-installation Preparation

Before installing the EC3320 Series AI Edge Computer, ensure the following conditions are met and the necessary tools are prepared.

### Environment Requirements

| Item | Requirement |
|------|-------------|
| Operating temperature | -20 ~ 60°C |
| Operating humidity | 95%@40°C (non-condensing) |
| Power supply | DC 9–36 V, recommended power ≥ 36W |
| Network access | Available for remote connection if required |
| Display (optional) | Monitor with HDMI input for local access |

### Tools and Accessories

| Tool | Description |
|------|-------------|
| Power adapter | DC 9–36 V, recommended power ≥ 36 W |
| DIN rail mounting accessories or wall-mount kit | The DIN rail mounting accessories are included. The wall-mount kit is sold separately |
| HDMI cable and monitor | For local login via HDMI |
| Keyboard and mouse | For local login via HDMI |
| Ethernet cable | For SSH login or network configuration |
| Cellular/Wi-Fi/GNSS antennas | Included with the device. The number of cellular antennas depends on the model |
| Nano SIM card | Carrier SIM card, required for the cellular function |
| Grounding wire | 16AWG green-yellow grounding wire |

### Safety Notes

> **Note**: Ensure the power supply voltage matches the device specification (DC 9–36 V) before connecting power.

> **Note**: The device must be installed by a skilled person. Use copper conductors only.

> **Note**: Choose an appropriate wire diameter for all connections.

> **Note**: There is one system grounding screw on the right panel of the equipment. Use a green-yellow grounding wire (16AWG) and connect it securely with the system grounding screw.

> **Note**: Do not install or remove the device in environments with excessive dust, moisture, or flammable gases.

## 2.2 Installation Guide

### 2.2.1 DIN Rail Mounting

The EC3320 Series AI Edge Computer supports standard DIN rail mounting. The installation steps are as follows:

<p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1726621639249-b3ac993d-897c-4a80-8cd1-e2ad2f524001-975597.webp" alt="DIN rail mounting" width="100%"></p>

<p align="center"><strong>Figure 2-1 DIN Rail Mounting</strong></p>

1. The DIN rail mounting plate is attached to the bottom panel of the device. Hook the upper clips of the plate onto the top edge of the DIN rail.
2. Slowly push the device toward the DIN rail until the bottom of the plate snaps into place.

### 2.2.2 Wall Mounting

The device also supports wall-mounted installation.

<p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1726621663940-2cb8fbf6-0d4f-49d9-97a0-084cfdea0066-037147.webp" alt="Wall mounting" width="100%"></p>

<p align="center"><strong>Figure 2-2 Wall Mounting</strong></p>

The wall-mount kit is sold separately.

1. Fix the wall-mount kit to the bottom panel of the device with screws.
2. Fix the device to the wall or cabinet with screws.

### 2.2.3 Power Connection

Connect the DC power supply to the DC-IN connector on the front panel and verify that the PWR indicator lights up after connection.

<p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1726621072183-ccb3ceda-5b46-4476-badd-46257b74bb4c-903221.webp" alt="DC-IN power connector" width="70%"></p>

<p align="center"><strong>Figure 2-3 DC-IN Power Connector</strong></p>

The DC power input specifications are as follows:

1. Must be installed by a skilled person.
2. Use copper conductors only.
3. Choose appropriate wire diameter.
4. The voltage for the system is 9 VDC to 36 VDC.
5. Recommended power supply power ≥ 36W.

### 2.2.4 Network Wiring

For remote access via SSH (Secure Shell, can be understood as: a secure remote login protocol that allows encrypted command-line access to the device over a network), ensure the host computer and the device are on the same network segment. The default Ethernet address can be found on the nameplate at the bottom of the device.

<p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1725869872365-80e4f591-735e-4a8c-9855-ce5ea9868975-733664.webp" alt="Default Ethernet address on nameplate" width="70%"></p>

<p align="center"><strong>Figure 2-4 Default Ethernet Address on Nameplate</strong></p>

### 2.2.5 Login Methods

#### Local Login via HDMI

1. Connect the device to a monitor via the HDMI1 or HDMI2 port, and plug the keyboard and mouse into the USB 3.0 Host port.
2. Power up the device and wait for the boot process to complete.
3. Check the nameplate on the bottom of the device to find the default system username and password.

    <p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1725868838155-cbb2837b-e079-4c9f-ab8f-f82201f955d4-219456.webp" alt="Connecting HDMI and peripherals" width="70%"></p>

    <p align="center"><strong>Figure 2-5 Connecting HDMI and Peripherals</strong></p>

4. On the login screen, select the account corresponding to "System User", enter the password, and log in.

    <p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1725342890143-ea95a961-841d-44fa-bedb-e79334972a9c-110014.webp" alt="Login screen" width="100%"></p>

    <p align="center"><strong>Figure 2-6 Login Screen</strong></p>

    <p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1725869733689-f5dfd94f-ce8c-4f42-a6df-7e7ec32b8a98-439322.webp" alt="System user login" width="100%"></p>

    <p align="center"><strong>Figure 2-7 System User Login</strong></p>

#### Remote Login via SSH

1. Ensure the device and the host computer are on the same network segment.
2. Open an SSH terminal tool (e.g., MobaXterm), enter the device IP address, and click Connect.

    <p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1725345810237-fa8e7147-66de-4bfc-bebf-84577e99c6a9-693417.webp" alt="SSH connection configuration" width="70%"></p>

    <p align="center"><strong>Figure 2-8 SSH Connection Configuration</strong></p>

3. Follow the prompts and enter the default username and password.

    <p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1725427512036-06b2508d-df93-4bca-aed0-c6d9c4e46625-611508.webp" alt="SSH username prompt" width="70%"></p>

    <p align="center"><strong>Figure 2-9 SSH Username Prompt</strong></p>

    <p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1725427636737-fd46dbfe-deb4-4aa2-a589-81165abdccba-208346.webp" alt="SSH password prompt" width="70%"></p>

    <p align="center"><strong>Figure 2-10 SSH Password Prompt</strong></p>

## 2.3 Quick Check

After completing the installation, verify the following items:

- [ ] The device is securely mounted (DIN rail or wall).
- [ ] The power connection is stable and the device has powered on successfully (PWR LED is on).
- [ ] The STATUS LED is flashing green, indicating normal system operation.
- [ ] The monitor displays the login screen when connected via HDMI (if applicable).
- [ ] The host computer can reach the device IP address when using SSH.
- [ ] The default username and password have been located on the device nameplate.


# Chapter 3: Common Scenario Configuration

## Scenario 1: Connecting via HDMI

**Objective**: Access the device locally by connecting a monitor, keyboard, and mouse via HDMI.

**Prerequisites**: An HDMI monitor, a USB keyboard, a USB mouse, and the device power adapter are available.

**Estimated Time**: About 5 minutes.

**Procedure**:

1. Connect the device to the monitor using the HDMI1 or HDMI2 port.
2. Plug the keyboard and mouse into the USB 3.0 Host ports of the device.
3. Power on the device and wait for the system to finish booting.
4. Check the nameplate on the bottom of the device to obtain the default system username and password.

    <p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1725868838155-cbb2837b-e079-4c9f-ab8f-f82201f955d4-219456.webp" alt="Connecting HDMI and peripherals" width="70%"></p>

    <p align="center"><strong>Figure 3-1 Connecting HDMI and Peripherals</strong></p>

5. On the login screen, select the user corresponding to "System User", enter the password, and log in.

    <p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1725342890143-ea95a961-841d-44fa-bedb-e79334972a9c-110014.webp" alt="Login screen" width="100%"></p>

    <p align="center"><strong>Figure 3-2 Login Screen</strong></p>

    <p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1725869733689-f5dfd94f-ce8c-4f42-a6df-7e7ec32b8a98-439322.webp" alt="System user login" width="100%"></p>

    <p align="center"><strong>Figure 3-3 System User Login</strong></p>

**Verification Method**:

1. Verify that the Ubuntu desktop environment is displayed after login.
2. Verify that the keyboard and mouse respond correctly.

---

## Scenario 2: Connecting via SSH

**Objective**: Establish a remote command-line connection to the device using SSH.

**Prerequisites**: The host computer and the device are on the same network segment.

**Estimated Time**: About 3 minutes.

**Procedure**:

1. Check the nameplate on the bottom of the device to obtain the system default Ethernet address.

    <p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1725869872365-80e4f591-735e-4a8c-9855-ce5ea9868975-733664.webp" alt="Device nameplate showing default Ethernet address" width="70%"></p>

    <p align="center"><strong>Figure 3-4 Device Nameplate</strong></p>

2. Configure the host computer and the device to be on the same network segment.
3. Open an SSH terminal tool (e.g., MobaXterm), enter the device address, and click **Connect**.

    <p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1725345810237-fa8e7147-66de-4bfc-bebf-84577e99c6a9-693417.webp" alt="SSH terminal connection settings" width="70%"></p>

    <p align="center"><strong>Figure 3-5 SSH Terminal Connection Settings</strong></p>

4. When prompted, enter the default username and password.

    <p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1725427512036-06b2508d-df93-4bca-aed0-c6d9c4e46625-611508.webp" alt="SSH login prompt" width="70%"></p>

    <p align="center"><strong>Figure 3-6 SSH Login Prompt</strong></p>

    <p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1725427636737-fd46dbfe-deb4-4aa2-a589-81165abdccba-208346.webp" alt="SSH connection established" width="70%"></p>

    <p align="center"><strong>Figure 3-7 SSH Connection Established</strong></p>

**Verification Method**:

1. Verify that the terminal prompt appears after successful authentication.
2. Execute a simple command (e.g., `ls`) to confirm the session is active.

---

## Scenario 3: Configuring Ethernet Interface

**Objective**: Configure the Ethernet interface parameters, including static IP and DHCP client modes.

**Prerequisites**: The device is powered on and accessible via the web management interface.

**Estimated Time**: About 5 minutes.

**Procedure**:

1. Open Firefox Web Browser on the desktop system, enter `https://127.0.0.1:9100`, or access the device's Web configuration page through an external network by entering `https://<IP>:9100` in the browser.

    <p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1725870939139-e0fd7f8e-49ed-4ebe-95e4-eaf60e2f9d42-488084.webp" alt="Firefox Web Browser" width="100%"></p>

    <p align="center"><strong>Figure 3-8 Firefox Web Browser</strong></p>

    <p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1725871534085-d157e598-a196-43a9-af7e-ba5ed828d597-514316.webp" alt="Web configuration page access" width="100%"></p>

    <p align="center"><strong>Figure 3-9 Web Configuration Page Access</strong></p>

    <p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1725871770472-29b14be5-f958-4b68-8381-a9b2d77381d2-561645.webp" alt="Web login page" width="100%"></p>

    <p align="center"><strong>Figure 3-10 Web Login Page</strong></p>

2. Enter the username and password and click Login to log in to the device. After successful login, select 【Network】→【Interfaces】 and select the corresponding Ethernet interface.

    <p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1725872839665-fe9635e4-1486-468a-a4bf-65c67a21a033-131685.webp" alt="Ethernet interface configuration" width="100%"></p>

    <p align="center"><strong>Figure 3-11 Ethernet Interface Configuration</strong></p>

3. To configure a static IP address, click **Edit** in the Ethernet interface, select "Protocol→Static Address", add a static IP in the IP Address field, add a mask in the netmask, and click **Save**. The network will be reset. If the port connects to the Internet, first set "Interface Type" to WAN, and then also enter the gateway and DNS server.

    <p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1725872929382-4509df55-6277-433b-8b12-a6ceeeef5a36-772712.webp" alt="Static IP configuration" width="100%"></p>

    <p align="center"><strong>Figure 3-12 Static IP Configuration</strong></p>

4. To configure dynamic IP assignment, click **Edit** in the Ethernet interface, set "Interface Type" to WAN, select "Protocol→DHCP Client", and click **Save**. The network will be reset.

    <p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1725873187795-cff4d1b5-542c-4152-8ce1-98247bd44097-754421.webp" alt="DHCP client configuration" width="100%"></p>

    <p align="center"><strong>Figure 3-13 DHCP Client Configuration</strong></p>

**Verification Method**:

1. Check that the Ethernet interface displays the configured IP address.
2. Ping an external address or the gateway to confirm network connectivity.

---

## Scenario 4: Configuring Wi-Fi Connection

**Objective**: Configure the device to connect to an existing Wi-Fi network as a station (STA mode, can be understood as: "client mode," where the device connects to another Wi-Fi hotspot like a mobile phone connects to a router). To let other devices join a hotspot provided by the EC3320, see [Setting Up a Wi-Fi Hotspot (AP Mode)](#wifi-ap).

**Prerequisites**: The device supports Wi-Fi functionality and is powered on.

**Estimated Time**: About 5 minutes.

**Procedure**:

1. After logging in successfully, select 【Network】→【Wi-Fi】.

    <p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1725873520055-4ecbf56c-5779-4d7b-bd33-2ab87f823218-897086.webp" alt="Wi-Fi settings management" width="100%"></p>

    <p align="center"><strong>Figure 3-14 Wi-Fi Settings Management</strong></p>

2. Click **Enable Wi-Fi** on the Wi-Fi page and click **Scan**.

    <p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1725873647684-b1e3e49f-20e2-4e6f-b336-4f1ea3d3472a-969478.webp" alt="Wi-Fi scanning" width="100%"></p>

    <p align="center"><strong>Figure 3-15 Wi-Fi Scanning</strong></p>

3. Click the scanned Wi-Fi **Actions** → **Connect** and enter the Client SSID and key (WPA/WPA2 PSK Key), click **Save**. Static IP or Dynamic Address can be selected in the Network Type of the connection.

    <p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1725874007676-f1f2296e-2ada-4a4e-b85f-ccb9afe585fb-528370.webp" alt="Wi-Fi connection" width="100%"></p>

    <p align="center"><strong>Figure 3-16 Wi-Fi Connection</strong></p>

**Verification Method**:

1. Select 【Status】→【Wi-Fi】 to check the Wi-Fi connection status.

    <p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1725875159968-375c1111-a8b0-439e-a824-319c5020c709-421532.webp" alt="Wi-Fi status query" width="100%"></p>

    <p align="center"><strong>Figure 3-17 Wi-Fi Status Query</strong></p>

2. Verify that the Wi-Fi interface has obtained an IP address.

**Common Issues**:

- Wi-Fi scan shows no networks: Verify that the Wi-Fi antennas are connected to the SMA connectors on the right panel.
- Connection fails: Verify that the SSID and password are entered correctly.

---

## Scenario 5: Configuring Cellular Network

**Objective**: Configure the cellular network parameters to establish a mobile network connection.

**Prerequisites**: A SIM card has been inserted into the device, the cellular antenna is connected, and the device is powered on.

**Estimated Time**: About 5 minutes.

**Procedure**:

1. After logging in successfully, select 【Network】→【Cellular】 and click **Enabled**.

    <p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1725874417147-6d258841-5073-4582-aefb-cd7af21a07bf-918457.webp" alt="Cellular network settings" width="100%"></p>

    <p align="center"><strong>Figure 3-18 Cellular Network Settings</strong></p>

2. Click Cellular Settings page → **Network Mode**. The available network modes are Auto, WCDMA, LTE, 5G, 5G SA, and 5G NSA.

    <p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1725875030414-2213a7f4-1586-46f1-a016-94b85584d4d1-109798.webp" alt="Network mode selection" width="100%"></p>

    <p align="center"><strong>Figure 3-19 Network Mode Selection</strong></p>

3. Click Cellular page → **Enable Default Route**. A metric value of 2–255 can be entered in the Route Metric.

    <p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1725875322971-e4aef250-9fc5-4fdc-917a-5c2f1787c523-568629.webp" alt="Default route configuration" width="100%"></p>

    <p align="center"><strong>Figure 3-20 Default Route Configuration</strong></p>

4. Click Cellular page → **Dual SIM Enabled**, select Main SIM from SIM1 or SIM2, configure Max Number of Dials, and configure APN parameters and PIN Code for SIM1 and SIM2.

    <p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1725875564274-8d5ce90a-702c-4f4a-9740-608c645c3416-742292.webp" alt="SIM card selection and settings" width="100%"></p>

    <p align="center"><strong>Figure 3-21 SIM Card Selection and Settings</strong></p>

**Verification Method**:

1. Select 【Status】→【Cellular】 to view the cellular status.

    <p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1725876181574-0bb5f589-5d7b-4061-b02e-1913806d3a54-747283.webp" alt="Cellular status query" width="100%"></p>

    <p align="center"><strong>Figure 3-22 Cellular Status Query</strong></p>

2. Verify that the SIM card is detected and the cellular network is connected.

**Common Issues**:

- SIM card not detected: Verify that the SIM card is correctly inserted into the SIM card slot on the right panel.
- Cellular network not connected: Verify that the APN parameters are correctly configured (obtain from the operator if necessary).
- Weak or no signal: Verify that the cellular antennas are connected to the SMA connectors.

---

## Scenario 6: Configuring CAN Interface

**Objective**: Configure the CAN 2.0 interface for industrial communication.

**Prerequisites**: The device is powered on and the Ubuntu desktop environment or SSH access is available.

**Estimated Time**: About 3 minutes.

**Procedure**:

1. Open Terminal.
2. Enter the following command to bring up the CAN interface:

```
sudo ip link set can0 up type can bitrate 1000000 fd off
```

<p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1725876779709-eae665a8-59bb-4cbf-a627-9e54b6c0920b-165952.webp" alt="CAN interface configuration" width="70%"></p>

<p align="center"><strong>Figure 3-23 CAN Interface Configuration</strong></p>

**Verification Method**:

1. Verify that the CAN interface is up by running `ip link show can0`.
2. Test CAN communication with a connected device.

---

## Scenario 7: Querying System Version

**Objective**: Query the current system firmware version.

**Prerequisites**: The device is powered on and the user has logged in via HDMI or SSH.

**Estimated Time**: About 2 minutes.

**Procedure**:

1. Click "Show Applications→Terminal" or right-click and select "Open in Terminal".
2. Enter the following command to query the version number only:

    ```
    sudo ecversion
    ```

3. Enter the following command to query detailed version information:

    ```
    sudo ecversion -a
    ```

    <p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1725870165779-542fc3dd-cb97-4b69-81ce-b2ecaabcb75e-015125.webp" alt="Version query" width="100%"></p>

    <p align="center"><strong>Figure 3-24 Version Query</strong></p>

Example output:

```
edge@edge-computer:~$ sudo ecversion
EC3000 version <version>
edge@edge-computer:~$ sudo ecversion -a
EC3000 version <version> Build:<build time>
```

---

## Scenario 8: Setting System Time

**Objective**: Configure the system time zone and adjust the system time.

**Prerequisites**: The device is powered on and the web management interface is accessible.

**Estimated Time**: About 3 minutes.

**Procedure**:

1. After logging in successfully, select 【System】→【Basic】→【Time】→【Timezone】, select the corresponding time zone, and click **Save**.

    <p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1725877670283-bd716237-f758-4ca2-930d-0f8da26c2c38-505780.webp" alt="Timezone setting" width="100%"></p>

    <p align="center"><strong>Figure 3-25 Timezone Setting</strong></p>

2. Click 【Status】→【Device Info】→【Sync with browser】 to write the local time to the device.

    <p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1725877605768-1913cd93-a539-426c-b7cd-ccbd62c3c293-793122.webp" alt="Time synchronization with browser" width="100%"></p>

    <p align="center"><strong>Figure 3-26 Time Synchronization with Browser</strong></p>


# Chapter 4: Function Description and Parameter Reference

## 4.1 User management

### 4.1.1 Creating Users

Click "Show Applications->Terminal" or right click "Open in Terminal" and enter the following commands, follow the prompts to enter the password and user information, please make sure the user exists before creating, for the user that already exists, create again will prompt "The user 'username' already exists".

```json
## check if the test account exists 
id test 
## create test account
sudo adduser test
```

<p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1725427942525-3b250bd8-0bd4-45c0-9640-da518e201c13-080119.webp" alt="Creating Users" width="70%"></p>

<p align="center"><strong>Figure 4-1 Creating Users</strong></p>

### 4.1.2 Delete Users

Click "Show Applications->Terminal" or right-click and click "Open in Terminal" and enter the following command to delete the user, before deleting the user, please make sure the user exists or not, if you delete a non-existing user, it will prompt "The user 'username' does not exist".

```json
## Check if the test account exists 
id test 
## Delete the test account
sudo deluser test
```

<p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1725427988846-a5a1a4f4-59ef-4229-b2fe-b6e98d48a614-947418.webp" alt="Delete Users" width="70%"></p>

<p align="center"><strong>Figure 4-2 Delete Users</strong></p>

### 4.1.3 Disable and Enable Users

Click "Show Applications->Terminal" or right-click and click "Open in Terminal" and enter the following commands to disable/enable the user, before disable/enable the user, please make sure the user exists, if the user does not exist, it will prompt "The user 'username' does not exist".

```json
## Check if the test account exists 
id test 
## Disable the test account
 sudo passwd -l test 
## Enable test account
 sudo passwd -u test 
## Query the status of the test account (L disabled/P enabled)
 sudo passwd -S test
```

<p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1725428105697-7635c337-2cba-47b3-9a72-06af3fd32e68-969989.webp" alt="Disable and Enable Users" width="70%"></p>

<p align="center"><strong>Figure 4-3 Disable and Enable Users</strong></p>

### 4.1.4 Advanced Extension of User Management

Reference:

1. [Ubuntu Manpage: adduser, addgroup - add a user or group to the system](https://manpages.ubuntu.com/manpages/xenial/en/man8/adduser.8.html?_gl=1*1jz4dhl*_gcl_au*MTkwNTc0MDUwMC4xNzI1MzQ3ODI1&_ga=2.97338463.1940871822.1725347824-1111823313.1715413709)
2. [Ubuntu Manpage: deluser, delgroup - remove a user or group from the system](https://manpages.ubuntu.com/manpages/focal/en/man8/deluser.8.html?_gl=1*2hnawf*_gcl_au*MTkwNTc0MDUwMC4xNzI1MzQ3ODI1&_ga=2.165044991.1940871822.1725347824-1111823313.1715413709)
3. [Ubuntu Manpage: passwd - change user password](https://manpages.ubuntu.com/manpages/bionic/man1/passwd.1.html?_gl=1*1rjws9d*_gcl_au*MTkwNTc0MDUwMC4xNzI1MzQ3ODI1&_ga=2.211133397.1940871822.1725347824-1111823313.1715413709)
4. [Ubuntu Manpage: usermod - modify a user account](https://manpages.ubuntu.com/manpages/trusty/en/man8/usermod.8.html?_gl=1*2hnawf*_gcl_au*MTkwNTc0MDUwMC4xNzI1MzQ3ODI1&_ga=2.165044991.1940871822.1725347824-1111823313.1715413709)



## 4.2 Web Management Overview

The EC3320 series AI Edge Computer runs on the Ubuntu operating system. While Linux native commands can be used for network and system management, InHand has developed a web-based management interface for simplified configuration. The web management interface can be accessed via HTTPS on port 9100.

When managing the device through the web interface, simultaneous use of Linux native commands may cause conflicts. It is recommended to perform configurations supported by the web interface through the web interface.

The web interface is provided by IEOS (InHand Edge Operating System), InHand's program for network and system management. To configure the network with Linux commands instead, disable IEOS and enable NetworkManager, which is disabled by default:

```
sudo systemctl disable ieos_daemon
sudo systemctl enable NetworkManager
sudo reboot
```

To let IEOS manage the network again, run:

```
sudo systemctl disable NetworkManager
sudo systemctl enable ieos_daemon
sudo reboot
```

> **Note**: After IEOS is disabled, cellular dial-up, Wi-Fi, and other wireless functions must be configured with Linux commands, and the device can no longer be managed remotely through DeviceLive.

**Access Path**

Open Firefox Web Browser and enter `https://127.0.0.1:9100` for local access, or `https://<IP>:9100` for remote access.

**Operation Instructions**

1. Enter the username and password on the login page and click **Login**.
2. Navigate through the menu to access the desired configuration page.

**Parameter Descriptions**

| Parameter | Description |
|-----------|-------------|
| Login URL | `https://<IP>:9100` |
| Default username | adm |
| Default password | 123456 |

> **Note**: Some devices are delivered with a unique username and password for each device. For these devices, use the web username and password printed on the nameplate on the bottom of the device.

---

### 4.2.1 Network Management

#### 4.2.1.1 Ethernet Setting

**Settings Management**

1. On the desktop of the device, click “Show Applications->Firefox Web Browser” and enter `https://127.0.0.1:9100`. To open the web configuration page from another computer, enter `https://<IP>:9100` in its browser.

    <p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1725870939139-e0fd7f8e-49ed-4ebe-95e4-eaf60e2f9d42-488084.webp" alt="Firefox Web Browser" width="100%"></p>

    <p align="center"><strong>Figure 4-4 Firefox Web Browser</strong></p>

    <p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1725871534085-d157e598-a196-43a9-af7e-ba5ed828d597-514316.webp" alt="enter https://127.0.0.1:9100" width="100%"></p>

    <p align="center"><strong>Figure 4-5 enter https://127.0.0.1:9100</strong></p>

    <p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1725871770472-29b14be5-f958-4b68-8381-a9b2d77381d2-561645.webp" alt="Web Login" width="100%"></p>

    <p align="center"><strong>Figure 4-6 Web Login</strong></p>

2. Enter the username and password and click Login to log in to the device. After successful login, select “Network -> Interfaces” and select the corresponding Ethernet interface.

    <p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1725872839665-fe9635e4-1486-468a-a4bf-65c67a21a033-131685.webp" alt="Network->interface" width="100%"></p>

    <p align="center"><strong>Figure 4-7 Network->interface</strong></p>

**Static Configuration**

Click Edit in the Ethernet interface, select “Protocol->Static Address”, add a static IP in the IP Address field, add a mask in the netmask and click Save, then the network will be reset. If the port connects to the Internet, first set “Interface Type” to WAN, and then also enter the gateway and DNS server. Only one Ethernet port can be set to WAN at a time.

<p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1725872929382-4509df55-6277-433b-8b12-a6ceeeef5a36-772712.webp" alt="static configuration" width="100%"></p>

<p align="center"><strong>Figure 4-8 static configuration</strong></p>

**Dynamic Configuration**

Click Edit in the Ethernet interface, set “Interface Type” to WAN, select “Protocol->DHCP Client”, and click Save, then the network will be reset.

<p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1725873187795-cff4d1b5-542c-4152-8ce1-98247bd44097-754421.webp" alt="Dynamic Configuration" width="100%"></p>

<p align="center"><strong>Figure 4-9 Dynamic Configuration</strong></p>

#### 4.2.1.2 Wi-Fi Configuration

**Settings Management**

After logging in successfully, select Network -> Wi-Fi.

<p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1725873520055-4ecbf56c-5779-4d7b-bd33-2ab87f823218-897086.webp" alt="WiFi Setting" width="100%"></p>

<p align="center"><strong>Figure 4-10 WiFi Setting</strong></p>

**Scanning**

Click Enable Wi-Fi on the Wi-Fi page and click Scan.

<p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1725873647684-b1e3e49f-20e2-4e6f-b336-4f1ea3d3472a-969478.webp" alt="WiFi scanning" width="100%"></p>

<p align="center"><strong>Figure 4-11 WiFi scanning</strong></p>

**Connection**

Click the scanned Wi-Fi Actions -> Connect and enter the Client SSID and key (WPA/WPA2 PSK Key), click Save; you can select Static IP or Dynamic Address in the Network Type of the connection.

<p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1725874007676-f1f2296e-2ada-4a4e-b85f-ccb9afe585fb-528370.webp" alt="WiFi connection" width="100%"></p>

<p align="center"><strong>Figure 4-12 WiFi connection</strong></p>

**Status Query**

Select Status -> Wi-Fi to check the Wi-Fi status.

<p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1725875159968-375c1111-a8b0-439e-a824-319c5020c709-421532.webp" alt="WiFi status Query" width="100%"></p>

<p align="center"><strong>Figure 4-13 WiFi status Query</strong></p>

<a id="wifi-ap"></a>

**Setting Up a Wi-Fi Hotspot (AP Mode)**

In AP mode, the EC3320 provides a Wi-Fi network that phones, PCs, and other devices can join. AP mode and client mode cannot be used at the same time. Switching to AP mode disconnects the current Wi-Fi connection, so log in to the web interface over a wired connection before you change these settings.

1. Select Network -> Wi-Fi, turn on the Enable Wi-Fi switch, and set Station Role to AP.
2. Select the Band, Radio Type, and Channel, in this order.
3. Enter an SSID, set Auth Method to WPA2-PSK and Encrypt Mode to AES, and enter your own key in the WEP Key field. In spite of its name, this field holds the WPA/WPA2 key.
4. Set the Band Width, Stations Limit, IP Address, and Netmask, and click Save.
5. Wait about 1 minute, and then search for the hotspot on a phone or PC and connect to it.

Parameters in AP mode:

| Parameter | Description | Default |
|-----------|-------------|---------|
| SSID Broadcast | On: nearby devices can find the hotspot. Off: the SSID must be entered manually | On |
| Band | 2.4G or 5.8G (the 5 GHz band). Some devices support only 2.4 GHz. If they cannot find the hotspot, select 2.4G | 5.8G |
| Radio Type | 802.11b/g/n for 2.4G, and 802.11a/n/ac for 5.8G. Select 802.11b/g if you need to connect older devices that support only 802.11b/g | 802.11a/n/ac |
| Channel | Auto or 1–11 for 2.4G (a fixed channel such as 1, 6, or 11 is recommended), and 36–48 or 149–165 for 5.8G | 36 |
| SSID | Name of the hotspot, 1–32 bytes | EdgeComputer-AP |
| Auth Method | NONE, WPA-PSK, WPA2-PSK, or WPA-PSK/WPA2-PSK. WPA2-PSK is recommended | WPA-PSK |
| Encrypt Mode | TKIP or AES. AES is recommended | AES |
| WEP Key | Password of the hotspot (the WPA/WPA2 key), 8–63 characters. The factory key is the same on all devices, so be sure to change it | - |
| Band Width | The options depend on the radio type, up to 80 MHz. After any change of the band, radio type, or channel, the value becomes 20 MHz, so select it again. Select 20 MHz if you use channel 165 | 20/40/80 MHz |
| Stations Limit | Number of devices that can be connected at the same time. 30 or fewer is recommended | 128 |
| IP Address | IP address of the hotspot. It must not be in the same subnet as any other interface | 192.168.100.100 |
| Netmask | Subnet mask of the hotspot network | 255.255.255.0 |

After the settings are saved, the system assigns IP addresses to connected devices automatically. No separate DHCP configuration is needed. Connected devices can open the web interface of the EC3320 at `https://192.168.100.100:9100`.

To give these devices Internet access, the EC3320 itself must have Internet access through the cellular network or Ethernet. For Ethernet, select Network -> Interfaces, edit the port that is connected to the Internet, and set Interface Type to WAN. Then select DHCP Client, or select Static Address and enter the gateway and DNS server. When you save the settings, the system turns on IP masquerading for this port. If you are asked to confirm this, confirm it.

> **Note**: Devices connected to the hotspot can reach the web interface and SSH of the EC3320. Use a strong key for the hotspot and change the default login passwords of the device.

The status of the hotspot is shown on the Status -> Wi-Fi page. To return to client mode, set Station Role back to Client and save the setting.


#### 4.2.1.3 Cellular Network

**Settings Management**

After logging in successfully, select Network -> Cellular and click Enabled.

<p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1725874417147-6d258841-5073-4582-aefb-cd7af21a07bf-918457.webp" alt="Cellular Setting" width="100%"></p>

<p align="center"><strong>Figure 4-14 Cellular Setting</strong></p>

**Network Mode Selection**

Click Cellular Settings page -> Network Mode. The available network modes are Auto, WCDMA, LTE, 5G, 5G SA, and 5G NSA.

<p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1725875030414-2213a7f4-1586-46f1-a016-94b85584d4d1-109798.webp" alt="Network Mode Selection" width="100%"></p>

<p align="center"><strong>Figure 4-15 Network Mode Selection</strong></p>

**Adding a Default Route**

Click Cellular page -> Enable Default Route. you can enter a metric value up to 2-255 in the Route Metric.

<p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1725875322971-e4aef250-9fc5-4fdc-917a-5c2f1787c523-568629.webp" alt="Adding a Default Route" width="100%"></p>

<p align="center"><strong>Figure 4-16 Adding a Default Route</strong></p>

**SIM Card Selection and Settings**

Click Cellular page -> Dual SIM Enabled, select Main SIM from SIM1 or SIM2, configure Max Number of Dials, configure APN parameters and PIN Code for SIM1 and SIM2.

<p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1725875564274-8d5ce90a-702c-4f4a-9740-608c645c3416-742292.webp" alt="SIM card Selection" width="100%"></p>

<p align="center"><strong>Figure 4-17 SIM card Selection</strong></p>

**Status Query**

Click Status -> Cellular to view the cellular status.

<p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1725876181574-0bb5f589-5d7b-4061-b02e-1913806d3a54-747283.webp" alt="Cellular status query" width="100%"></p>

<p align="center"><strong>Figure 4-18 Cellular status query</strong></p>

### 4.2.2 System Administration

#### 4.2.2.1 Basic Configuration

**Cloud Management**

**Parameter Description**:

| Parameter    | Description                                                  |
| ------------ | ------------------------------------------------------------ |
| Enabled      | Enable switch for docking with the DeviceLive platform       |
| Cloud Server | DeviceLive platform address; select domestic or overseas platform |

**Time Zone and NTP Client**
<p align="center"><img src="./img/HQKzvb71mHvtE9El/1725877670283-bd716237-f758-4ca2-930d-0f8da26c2c38-102952.webp" alt="Cloud management configuration" width="100%"></p>

<p align="center"><strong>Figure 4-19 Time Zone and NTP Configuration</strong></p>

Up to 10 NTP server addresses can be configured. The program periodically sends synchronization requests to each server address in sequence. After successful synchronization, the system time is written to the RTC, and subsequent NTP servers are no longer queried.

In addition to NTP automatic synchronization, a manual synchronization button is available on the [Device Info] status page. This button is displayed only when the device time and local time differ by more than 3 seconds.

This page also supports configuration import and export, and "Restore Factory". "Restore Factory" resets only the network and system settings. It does not erase user files, software that you installed, or Docker data. To erase everything, see [Factory Reset](#factory-reset).

#### 4.2.2.2 Firmware Upgrade

<p align="center"><img src="./img/HQKzvb71mHvtE9El/1725878674101-52e15f6b-625c-4462-ba1b-eedf048ac822-868645.webp" alt="Firmware upgrade" width="100%"></p>

<p align="center"><strong>Figure 4-20 Firmware Upgrade</strong></p>

1. Select System -> Firmware Update and click Update.
2. Click Upload, select the firmware file, and click Update.
3. After the upgrade is finished, select System -> Others and click Reboot. The new firmware takes effect after the restart.

"Auto reboot" is off by default. If you turn it on in step 2 before you click Update, the device restarts automatically after a successful upgrade.

#### 4.2.2.3 Others

<p align="center"><img src="./img/HQKzvb71mHvtE9El/1725878836099-53397b86-cc18-4ea3-847c-51636c134837-952152.webp" alt="System restart and reset" width="100%"></p>

<p align="center"><strong>Figure 4-21 System Restart and Reset</strong></p>

This page provides system restart and system reset functions. System reset erases all user data on the device, including user files, software that you installed, Docker images and containers, and all network and system settings. Back up important data first. For details, see [Factory Reset](#factory-reset).


## 4.3 Advanced Configuration of the Peripheral Interface
### 4.3.1 CAN

Open Terminal and enter the following command to configure the CAN interface.

```json
## Link up CAN interface
sudo ip link set can0 up type can bitrate 1000000 fd off
```

<p align="center"><img src="./img/0b_5TcsjlSVgGHCY/1725876779709-eae665a8-59bb-4cbf-a627-9e54b6c0920b-165952.webp" alt="CAN Interface" width="70%"></p>

<p align="center"><strong>Figure 4-22 CAN Interface</strong></p>

### 4.3.2 Serial Port

The device supports two RS-232 and two RS-485 serial ports corresponding to device nodes /dev/ttyCOM1, /dev/ttyCOM2, /dev/ttyCOM3 and /dev/ttyCOM4.

| **Table 7: Serial Port Mapping** |              |
| -------------------------------- | ------------ |
| COM1                             | /dev/ttyCOM1 |
| COM2                             | /dev/ttyCOM2 |
| COM3                             | /dev/ttyCOM3 |
| COM4                             | /dev/ttyCOM4 |

### 4.3.3 Digital Input/Output

The device supports 4 isolated digital inputs and 4 isolated digital outputs.

| **Table 8: Digital Inputs/Outputs** |      |                               |
| ----------------------------------- | ---- | ----------------------------- |
| DI                                  | DI0  | /sys/class/gpio/gpio498/value |
|                                     | DI1  | /sys/class/gpio/gpio497/value |
|                                     | DI2  | /sys/class/gpio/gpio496/value |
|                                     | DI3  | /sys/class/gpio/gpio495/value |
|                                     |      |                               |
| DO                                  | DO0  | /sys/class/gpio/gpio494/value |
|                                     | DO1  | /sys/class/gpio/gpio493/value |
|                                     | DO2  | /sys/class/gpio/gpio499/value |
|                                     | DO3  | /sys/class/gpio/gpio500/value |

### 4.3.4 USER LED

The USER LED on the front panel is controlled by user applications. It is off by default and is not used by the system. Its device node is `/sys/class/leds/user`, with the following control files:

| File | Function |
|------|----------|
| brightness | Write 1 to turn the LED on, or 0 to turn it off |
| trigger | Trigger mode. Write timer for periodic blinking, heartbeat for a heartbeat pattern, or none to remove the trigger |
| delay_on | On time of each blink, in ms. Available only when the trigger is timer |
| delay_off | Off time of each blink, in ms. Available only when the trigger is timer |

Root privileges are required to write to these files.

Turn the LED on or off:

```
echo 1 | sudo tee /sys/class/leds/user/brightness    # on
echo 0 | sudo tee /sys/class/leds/user/brightness    # off
```

Blink the LED (1 second on, 1 second off):

```
echo timer | sudo tee /sys/class/leds/user/trigger
echo 1000 | sudo tee /sys/class/leds/user/delay_on
echo 1000 | sudo tee /sys/class/leds/user/delay_off
```

Stop blinking:

```
echo none | sudo tee /sys/class/leds/user/trigger
```

> **Note**: These settings are lost after a reboot. To apply them automatically, set them again when your application starts.


### 4.3.5 M.2 Slots

The EC3320 has 2 internal M.2 slots for adding storage or an AI module:

| Slot | Size | Bus | Supported Device |
|------|------|-----|------------------|
| M.2 M-KEY | 2242, 2280 | PCIe 3.0 x4 | NVMe SSD or Hailo-8 AI module |
| M.2 B-KEY | 2242 | PCIe 2.0 x1 by default, can be switched to SATA 3.0 | SATA SSD |

- The M-KEY slot does not support SATA SSDs. If a Hailo-8 module is installed, an NVMe SSD can no longer be installed.
- Cellular modules cannot be installed in the B-KEY slot.
- SSDs are for data storage only. The device cannot start from an SSD.

> **Warning**: The M.2 slots do not support hot swapping. Disconnect the EC3320 from the power supply before installing or replacing an SSD or module. The enclosure must be opened by a skilled person with protection against static electricity.

**Switching the B-KEY Slot to SATA Mode**

The B-KEY slot works in PCIe mode by default and does not detect SATA SSDs in this mode. To use a SATA SSD, switch the mode as follows:

1. Log in to the web interface and select 【System】→【Basic】→"Disk Setting". If this setting is missing, upgrade the firmware first.
2. Set "M.2 PCIE/SATA Configuration" to SATA and save the setting.
3. Restart the device.
4. Run the following command on the device. The output `okay` means that the slot is in SATA mode. If the output is still `disabled`, contact InHand technical support.

```
tr -d '\0' < /proc/device-tree/sata@fe220000/status; echo
```

After switching, the B-KEY slot no longer detects PCIe devices. The M-KEY slot is not affected.

> **Warning**: Do not install firmware earlier than V2.0.9 while the B-KEY slot is in SATA mode, or the device may fail to start. Before a downgrade, change the setting back to PCIE and restart the device.

> **Note**: Always use the web interface to change the mode. IEOS, the program behind the web interface, writes the mode again at every start according to this setting. Use the commands `sudo m2_sata enable` (SATA mode) and `sudo m2_sata disable` (PCIe mode) only if IEOS has been disabled, and restart the device afterwards.

**Checking That the Disk Is Detected**

```
lsblk -o NAME,SIZE,TYPE,TRAN,MODEL,MOUNTPOINT
```

An NVMe SSD appears as `nvme0n1`, and a SATA SSD appears as `sda` or similar. USB drives also appear as `sda`, `sdb`, and so on, so identify the disk by its size and model. `mmcblk2` is the internal storage of the device. Never partition or format it.

The following examples use an NVMe SSD. For a SATA SSD, use the actual device name, such as `/dev/sda` for the disk and `/dev/sda1` for the partition.

**New Disk: Partitioning and Formatting**

This step is only for a new, empty disk. Skip it if the disk already contains data, and change the partition name and the file system type (ext4) in the later commands if necessary.

> **Warning**: The following commands erase all data on the disk. Make sure that the device name is correct.

```
sudo parted -s -a optimal /dev/nvme0n1 mklabel gpt mkpart data ext4 1MiB 100%
sudo mkfs.ext4 -L ssd /dev/nvme0n1p1
```

**Mounting the Disk Now and at Every Startup**

The system does not mount disks in the M.2 slots automatically. The following commands mount the partition at `/mnt/ssd` now and at every startup. Run them only once:

```
sudo mkdir -p /mnt/ssd
echo "UUID=$(sudo blkid -s UUID -o value /dev/nvme0n1p1) /mnt/ssd ext4 defaults,nofail 0 2" | sudo tee -a /etc/fstab
sudo findmnt --verify
sudo systemctl daemon-reload
sudo mount -a
sudo chown $USER: /mnt/ssd
df -h /mnt/ssd
```

The disk is mounted if `findmnt --verify` reports no errors and `df` shows the size of the disk. Keep the `nofail` option. Without it, the device may fail to start if the disk is damaged or removed.

Notes:

- A firmware upgrade does not affect the data on the disk or the automatic mounting.
- A [factory reset](#factory-reset) does not delete the data on the disk, but it removes the automatic mounting and returns the B-KEY slot to PCIe mode. Set both again afterwards. Do not format the disk again, or the data will be lost.
- If the disk is not mounted, data written to `/mnt/ssd` is stored in the internal storage and may fill it up.
- Before removing the disk, run `sudo umount /mnt/ssd && sudo poweroff`, and disconnect the power supply after the device has shut down.

## 4.4  Security

### 4.4.1 TPM 2.0
The device supports Trusted Platform Module 2.0 (TPM2.0) and comes with the pre-installed tpm2-tools tool, which allows you to operate the TPM2.0 module directly using commands to implement security functions.

The TPM is a separate security chip that can generate and protect keys, create signatures, and seal small pieces of secret data. Keys never leave the chip in plain text. The system itself does not use the TPM, so it is fully available to your applications. All commands below require sudo.

**Checking the TPM**

```
ls -l /dev/tpm0 /dev/tpmrm0
sudo tpm2_getcap properties-fixed
```

The TPM works normally if both device nodes exist and the second command prints information such as the manufacturer and firmware version.

**Generating Random Numbers**

```
sudo tpm2_getrandom --hex 16
```

**Signing and Verifying**

```
mkdir -p ~/tpm-demo && cd ~/tpm-demo

# Create a primary key and a signing key, then load the signing key
sudo tpm2_createprimary -C o -G ecc256 -c primary.ctx
sudo tpm2_create -C primary.ctx -G ecc256 -u key.pub -r key.priv
sudo tpm2_load -C primary.ctx -u key.pub -r key.priv -c key.ctx

# Sign, then verify the signature
echo "my message" > message.txt
sudo tpm2_sign -c key.ctx -g sha256 -o message.sig message.txt
sudo tpm2_verifysignature -c key.ctx -g sha256 -m message.txt -s message.sig && echo OK
```

**Sealing Secret Data**

Sealed data can be opened only by the TPM of the same device. Each item can hold up to 128 bytes, which is suitable for storing an encryption key. The example continues with the primary key created above:

```
# Seal
echo "my secret" > secret.txt
sudo tpm2_create -C primary.ctx -i secret.txt -u seal.pub -r seal.priv

# Unseal
sudo tpm2_load -C primary.ctx -u seal.pub -r seal.priv -c seal.ctx
sudo tpm2_unseal -c seal.ctx
```

Notes:

- The `.ctx` files become invalid after a reboot. Run `tpm2_createprimary` and `tpm2_load` again with the same parameters before you continue.
- Back up the `.pub` and `.priv` files (they belong to the root user, so use sudo to copy them), and keep another copy of the original secret data. A factory reset deletes these files. Without a backup, the keys and data cannot be recovered.
- Data sealed by the original TPM cannot be opened after the main board is replaced.

> **Warning**: Do not run `tpm2_clear`, `tpm2_changeeps`, or `tpm2_changepps` on a device in use. Existing keys and sealed data may become permanently invalid.

Reference:

1. [tpm2-tools](https://tpm2-tools.readthedocs.io/en/latest/)
2. [tpm2-tools/man at master - tpm2-software/tpm2-tools (github.com)](https://github.com/tpm2-software/tpm2-tools/tree/master/man)

### 4.4.2 Hardware Watchdog

The hardware watchdog is enabled by default. The built-in `watchdog` service feeds it every 15 seconds, so no configuration is needed in normal use. If the system hangs and the watchdog is not fed for about 44 seconds, the device resets automatically.

Check the status of the watchdog service:

```
systemctl status watchdog
```

> **Warning**: Do not stop or disable the `watchdog` service unless another program feeds the watchdog. After the service is stopped, the device resets in about 44 seconds. If the service is disabled, the device resets within about 90 seconds after every boot.

**Feeding the Watchdog from Your Application**

To monitor your own application with the watchdog, disable the built-in `watchdog` service and feed the watchdog from the application instead. The application feeds the watchdog regularly while it is healthy and stops feeding it when something goes wrong, so that the device resets automatically.

Example program in C (save it as `wdt_feed.c`):

```c
#include <fcntl.h>
#include <stdio.h>
#include <sys/ioctl.h>
#include <unistd.h>
#include <linux/watchdog.h>

int main(void)
{
    int timeout = 30;
    int fd = open("/dev/watchdog", O_WRONLY);

    if (fd < 0) {
        perror("open /dev/watchdog");
        return 1;
    }
    ioctl(fd, WDIOC_SETTIMEOUT, &timeout);
    printf("watchdog timeout: %d s\n", timeout);

    while (1) {
        /* Check your application here. Stop feeding when it is unhealthy. */
        ioctl(fd, WDIOC_KEEPALIVE, 0);
        sleep(10);
    }
}
```

Compile it on the device and install it as a service that starts at boot:

```
gcc -o wdt_feed wdt_feed.c
sudo install -m 755 wdt_feed /usr/local/bin/
sudo tee /etc/systemd/system/wdt-feed.service > /dev/null << 'EOF'
[Unit]
Description=Application watchdog

[Service]
ExecStart=/usr/local/bin/wdt_feed
Restart=always

[Install]
WantedBy=multi-user.target
EOF
sudo systemctl daemon-reload
```

Disable the built-in service and start your own feeding service at the same time:

```
sudo systemctl disable --now watchdog && sudo systemctl enable --now wdt-feed
```

Notes:

- Only one program can open `/dev/watchdog` at a time, so the built-in service must be disabled first.
- The feeding program must run as root and start feeding the watchdog soon after boot. If the device keeps restarting because nothing feeds the watchdog, log in as soon as it has started and restore the built-in service as described below.
- The timeout takes effect in fixed steps (1, 2, 5, 11, 22, 44, and 89 seconds). The nearest step that is not shorter than the requested value is used. For example, a request of 30 seconds takes effect as 44 seconds.
- Before the feeding program exits normally, write the character `V` to `/dev/watchdog` and then close it. Otherwise, the device resets after the timeout.

Restore the built-in service:

```
sudo systemctl disable --now wdt-feed; sudo systemctl enable --now watchdog
```

### 4.4.3 Secure Boot

Secure Boot prevents the device from running modified system software. After it is enabled, the processor verifies the signature of the boot loader at every power-on, and the kernel and system partition are then verified step by step. If a signature is not valid, the device refuses to start.

This section applies to devices that run official InHand firmware. Firmware built with the SDK is signed with a different key. In that case, do not follow this section, and contact InHand technical support.

- **Disabled by default**: Secure Boot is not enabled when the EC3320 leaves the factory. Enable it only if you need it.
- **InHand's key**: The official firmware is signed with InHand's key, and the hash of InHand's public key is written to the processor when Secure Boot is enabled. You cannot use your own key instead.
- **One-time and irreversible**: The key hash and the enable flag are written to the one-time programmable (OTP) memory of the processor. After that, Secure Boot can never be turned off, and the data can never be erased. A factory reset, a firmware upgrade, or reflashing the firmware does not undo this.

> **Warning**: After Secure Boot is enabled, the device runs only system firmware signed by InHand. A boot loader, kernel, or system firmware that you build yourself, including firmware built with the SDK, no longer starts. Make sure that you will not need to flash your own firmware later, and test the procedure on one device before you enable it on others.

Secure Boot does not affect your applications, Docker containers, or data, and official InHand firmware can still be installed. Secure Boot verifies only the system software. It does not verify or encrypt your programs and data, and it is independent of the TPM 2.0 functions.

**Checking Whether Secure Boot Is Enabled**

```
grep -oE '(fuse.programmed|secureboot_enabled)=[01]' /proc/cmdline
```

`fuse.programmed=0` means that Secure Boot is disabled, and `fuse.programmed=1` means that it is enabled. Some firmware versions show the name `secureboot_enabled` instead. The values have the same meaning.

**Enabling Secure Boot**

Before you start, back up important data, upgrade the device to the latest official firmware, check that it starts normally, and make sure that the power supply will not be interrupted during the whole procedure.

1. Contact InHand technical support with the serial number and firmware version of the device. Support confirms that Secure Boot can be enabled on it and gives you the activation password.
2. Log in to the device and check whether the `secure` command exists:

    ```
    sudo which secure
    ```

    If a path is printed, go to step 3. If nothing is printed, the firmware does not include this command, so create a symbolic link first:

    ```
    sudo ln -s /usr/local/sbin/update /usr/local/sbin/secure
    ```

3. Enable Secure Boot. Type only `secure`, not the full path `/usr/local/sbin/secure`. With the full path, only the help text is shown.

    ```
    sudo secure boot enable
    ```

4. When you are asked to confirm, type `yes` and press Enter, and then enter the activation password. Both must be typed by hand and cannot be scripted. If the password is correct, the device restarts immediately and writes the key while starting.
5. After the device has started, run `sudo reboot` to restart it once more.
6. Check the status again. `fuse.programmed=1` means that Secure Boot is enabled. If the value is still `0`, contact InHand technical support and do not repeat the procedure.

## 4.5 Programming Guide

The device supports two types of AI acceleration: the NPU built into the RK3588 and the optional Hailo-8 AI module.

### 4.5.1 Built-in NPU (RKNN)

The NPU built into the RK3588 provides 6 TOPS (INT8) of computing power. The NPU driver and the RKNN runtime library are preinstalled in the firmware, so RKNN models can be run directly.

| Component | Version | Location |
|-----------|---------|----------|
| NPU driver | 0.9.8 | Built into the kernel |
| RKNN runtime library | 2.3.2 | /usr/lib/librknnrt.so |
| Test program | - | /usr/bin/rknn_common_test |
| Sample model | - | /usr/share/model/RK3588/mobilenet_v1.rknn |

Check the NPU driver version and the current load:

```
sudo cat /sys/kernel/debug/rknpu/version
sudo cat /sys/kernel/debug/rknpu/load
```

Classify a picture with the sample model and repeat the inference 10 times:

```
sudo rknn_common_test /usr/share/model/RK3588/mobilenet_v1.rknn /usr/share/model/dog_224x224.jpg 10
```

The program prints the time and frame rate of each inference and the classification result.

To develop your own application, first use RKNN-Toolkit2 on a computer to convert an ONNX, PyTorch, TensorFlow, or other supported model to an RKNN model with rk3588 as the target platform. Then copy the model to the device. The RKNN-Toolkit2 version should match the runtime library on the device.

Reference:

1. [RKNN-Toolkit2](https://github.com/airockchip/rknn-toolkit2)
2. [RKNN Model Zoo](https://github.com/airockchip/rknn_model_zoo)

### 4.5.2 Hailo-8 AI Module

The optional Hailo-8 AI module is installed in the M.2 M-KEY slot. The Hailo driver and HailoRT 4.18.0 are preinstalled in the firmware.

Check that the system has detected the module:

```
lspci | grep -i hailo
hailortcli fw-control identify
```

Run the sample model to test the inference performance:

```
hailortcli run /opt/resnet_v1_18.hef
```

To develop your own application, first use the Hailo Dataflow Compiler to compile the model into an HEF file with hailo8 as the target chip. The compiler version must be compatible with HailoRT 4.18.0.

Reference (some pages require a Hailo account):

1. [Journey Develop a SW for Hailo-8 | Hailo](https://hailo.ai/developer-zone/journey-develop-a-sw-for-hailo-8/)
2. [Hailo AI Demos: Experience the Future Of Edge AI Technology](https://hailo.ai/resources/type/demos/)



## 4.6 Using Docker

Docker is pre-installed on the EC3320, so you can run your own containers directly on the device. The Docker service starts automatically at boot. Docker commands require sudo.

| Item | Description |
|------|-------------|
| Docker Engine | 28.0.4 |
| Docker Compose | 2.34.0, used as `docker compose` |
| Image architecture | Only `linux/arm64` images are supported |
| Data directory | /userdata/docker |

### 4.6.1 Getting an Image

If the device has Internet access, pull the image directly:

```
sudo docker pull --platform linux/arm64 nginx:alpine
```

If the device has no Internet access, export the image on a PC first, then copy it to the device and import it:

```
# On the PC
docker pull --platform linux/arm64 nginx:alpine
docker save -o nginx-arm64.tar nginx:alpine

# On the EC3320, after copying nginx-arm64.tar to it
sudo docker load -i nginx-arm64.tar
```

### 4.6.2 Running a Container

The following example uses nginx:

```
sudo docker run -d --name my-web --restart unless-stopped \
  --log-opt max-size=10m --log-opt max-file=3 \
  -p 8080:80 nginx:alpine
```

| Option | Function |
|--------|----------|
| --restart unless-stopped | Starts the container automatically after a reboot |
| --log-opt | Limits the log size so that logs do not fill the disk |
| -p 8080:80 | Maps port 80 of the container to port 8080 of the device |

Run `curl http://127.0.0.1:8080`. The container works normally if the content of a web page is returned.

You can also manage containers with Docker Compose. If the container from the example above is still there, delete it first with `sudo docker rm -f my-web`. Otherwise, the container name and the port conflict. Then create a file named `compose.yaml` with the following content:

```yaml
services:
  web:
    image: nginx:alpine
    container_name: my-web
    restart: unless-stopped
    network_mode: bridge
    ports:
      - "8080:80"
    logging:
      driver: json-file
      options:
        max-size: "10m"
        max-file: "3"
```

Run the following command in the directory of this file:

```
sudo docker compose up -d
```

It is recommended to keep `network_mode: bridge` or to use `host`. If you use `host`, delete the `ports` section. The container then uses the ports of the device directly (port 80 in this example). If several containers need to reach each other, use `host` for all of them and connect through `127.0.0.1` and the port. Networks that Compose creates automatically may lose Internet access after the device restarts or the firewall settings are changed.

Common commands:

| Task | Command |
|------|---------|
| List all containers | `sudo docker ps -a` |
| Show the log of a container | `sudo docker logs my-web` |
| Open a shell in a container | `sudo docker exec -it my-web sh` |
| Stop or start a container | `sudo docker stop my-web`, `sudo docker start my-web` |
| Delete a container | `sudo docker rm -f my-web` |
| Show the disk usage | `sudo docker system df` |

### 4.6.3 Using Device Interfaces in a Container

Add the following options when starting the container, as required:

| Interface | Options |
|-----------|---------|
| Serial port (COM1 as an example) | `--device /dev/ttyCOM1` |
| Digital inputs/outputs (DI0 and DO0 as an example) | `-v /dev/DI0:/dev/DI0:ro -v /dev/DO0:/dev/DO0` |
| CAN | `--network host`. Configure the CAN interface on the device first, and again after every restart |
| NPU | `--device /dev/dri -v /usr/lib/librknnrt.so:/usr/lib/librknnrt.so:ro`. The image must be based on Ubuntu or Debian. Alpine is not supported |
| Hailo-8 | `--device /dev/hailo0`. HailoRT in the container must be version 4.18.0 |
| TPM 2.0 | `--device /dev/tpmrm0` |

### 4.6.4 Precautions

- The container named `network` is the built-in network management container. It manages Ethernet, cellular, Wi-Fi, and the firewall. Do not stop, delete, or change it, and do not name your own container `network`. If it is deleted by mistake, restart the device to restore it.
- Do not use commands that affect all containers, such as `docker system prune -a` or `docker rm -f $(docker ps -aq)`. They may interrupt the network.
- The device itself uses ports 22, 53, and 9100–9130. Do not use these ports for your containers. Run `sudo ss -lntup` to list the ports in use.
- The default Docker bridge uses the subnet 172.17.0.0/16. Do not change it. If your site network uses the same subnet, contact InHand technical support.
- Writing to a DO in a container switches the real output. Make sure that connected equipment is safe first.
- If domain names cannot be resolved in a container, add `--dns <DNS server address>` when starting it.
- Do not install the `docker.io` package from the Ubuntu repository. It replaces the built-in Docker and affects the network functions.
- Restarting the Docker service interrupts the network for a short time. After changing `/etc/docker/daemon.json`, check it with `sudo dockerd --validate --config-file=/etc/docker/daemon.json`, and restart the device only if no error is reported. With a wrong configuration, Docker, the network, and the web interface all stop working.
- Set a size limit for logs and keep enough free disk space. Run `df -h /userdata` to check the free space. If the disk is full when the device restarts, your containers and images are temporarily not visible. Free up space and restart again to get them back.
- A firmware upgrade keeps containers, images, and volumes. A [factory reset](#factory-reset) deletes all of them, so back them up first, for example by exporting images with `docker save`.

# Appendix A: Troubleshooting

This appendix organizes common issues by observable phenomenon.

## 1 Network Connection Issues

| Phenomenon | Possible Cause | Troubleshooting Steps | Related Section |
|------------|----------------|-----------------------|-----------------|
| Cannot connect to cellular network | SIM card not inserted or inserted incorrectly | 1. Check that the SIM card is correctly inserted into the SIM card slot on the right panel.<br>2. Re-insert the SIM card if necessary. | [SIM Card Slot](#appearance-and-interfaces) |
| Cannot connect to cellular network | APN parameters configured incorrectly | 1. Verify that the APN parameters match the operator's requirements.<br>2. Contact the operator to obtain the correct APN settings. | [Cellular Network](#4213-cellular-network) |
| Cannot connect to cellular network | Weak or no signal | 1. Check that the cellular antennas are connected to the SMA connectors.<br>2. Adjust the device position or antenna orientation. | [SMA Antennas](#appearance-and-interfaces) |
| Wi-Fi scan shows no networks | Wi-Fi antennas not connected | 1. Check that the Wi-Fi antennas are connected to the SMA connectors on the right panel. | [SMA Antennas](#appearance-and-interfaces) |
| Wi-Fi connection fails | Incorrect SSID or password | 1. Verify that the SSID and password are entered correctly.<br>2. Re-enter the credentials and try again. | [Wi-Fi Configuration](#4212-wi-fi-configuration) |
| Cannot access web management interface | IP address incorrect | 1. Confirm that the host computer and the device are on the same network segment.<br>2. Check the device default IP address on the nameplate. | [Web Management Overview](#42-web-management-overview) |
| Cannot access web management interface | Browser compatibility issue | 1. Use a recommended browser (e.g., Firefox).<br>2. Clear the browser cache and try again. | [Web Management Overview](#42-web-management-overview) |

## 2 System Issues

| Phenomenon | Possible Cause | Troubleshooting Steps | Related Section |
|------------|----------------|-----------------------|-----------------|
| System configuration needs to be restored to factory state | User-installed software or configuration errors require full reset | 1. Use the RESET pinhole button: press and hold RESET for 10 seconds during normal operation, wait for the system status light to change from blinking to constantly on, then release it within 10 seconds.<br>2. Alternatively, execute `sudo update reset` in Terminal and enter `yes` to confirm.<br>All user data will be erased. Back up important data first. | [Factory Reset](#factory-reset) |
| Cannot log in via HDMI | Incorrect username or password | 1. Check the device nameplate for the default username and password.<br>2. Verify that the correct account is selected on the login screen. | [Local Login via HDMI](#local-login-via-hdmi) |
| Cannot log in via SSH | Incorrect IP address or network issue | 1. Verify that the device and host computer are on the same network segment.<br>2. Check that the SSH service is running on the device. | [Remote Login via SSH](#remote-login-via-ssh) |

## 3 Peripheral Issues

| Phenomenon | Possible Cause | Troubleshooting Steps | Related Section |
|------------|----------------|-----------------------|-----------------|
| Serial port not responding | Incorrect device node | 1. Verify that the correct device node is used (e.g., `/dev/ttyCOM1`).<br>2. Check the serial port mapping table. | [Serial Port](#432-serial-port) |
| Digital input not reading correctly | Incorrect GPIO path | 1. Verify that the correct GPIO path is used (e.g., `/sys/class/gpio/gpio498/value`).<br>2. Check the digital I/O mapping table. | [Digital Input/Output](#433-digital-inputoutput) |
| CAN interface not working | Interface not brought up | 1. Execute `sudo ip link set can0 up type can bitrate 1000000 fd off` to bring up the interface.<br>2. Verify the interface status with `ip link show can0`. | [CAN](#431-can) |


# Appendix B: Safety Precautions

1. The device must be installed by a skilled person.
2. Use copper conductors only for wiring connections.
3. Choose an appropriate wire diameter for all connections.
4. The system voltage range is 9 VDC to 36 VDC.
5. Recommended power supply power ≥ 36W.
6. There is one system grounding screw on the right panel of the equipment. Use a green-yellow grounding wire (16AWG) and connect it securely with the system grounding screw.
7. Operating temperature: -20 ~ 60°C.
8. Operating humidity: 95%@40°C (non-condensing).
9. Storage temperature: -40 ~ 85°C.
10. The software described in this manual can only be used in accordance with the terms of the license agreement.

> **Warning**: InHand Networks shall not be responsible for any direct, indirect, intentional or unintentional damage or hidden trouble caused by improper installation or use.

