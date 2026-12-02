# InBOX700 Series (Debian) User Manual

**InHand Networks** | [http://www.inhandnetworks.com](http://www.inhandnetworks.com)

Version: v1.0

Date: October 2021

---

## Statement

First of all, thank you for choosing an InHand Networks product. Read this user manual carefully before use. Observing the following statements helps protect intellectual property, ensures legal compliance, and keeps the usage experience consistent with the latest product information. For any questions, or to obtain written permission, contact the technical support team.

- **Copyright Statement**

  This user manual contains copyrighted content owned by Beijing InHand Networks Technology Co., Ltd. and its licensors. Without written permission, no organization or individual may excerpt, copy, or reproduce part or all of this manual, or distribute it in any form.

- **Disclaimer**

  Due to continuous updates of product technologies and specifications, the company cannot guarantee that the materials in this user manual are fully consistent with the actual product, and assumes no liability for any dispute arising from discrepancies between actual technical parameters and this manual. Product changes may be made without prior notice; the company reserves the right of final modification and interpretation.

- **Copyright Information**

  The content of this user manual is protected by copyright law and owned by Beijing InHand Networks Technology Co., Ltd. and its licensors. All rights reserved. Without written permission, the content of this manual may not be used, reproduced, or distributed.

## Conventions

### UI Symbols

| Symbol | Meaning | Example |
|------|------|------|
| `< >` | Denotes a button name or a variable that must be replaced with an actual value | Click `<Apply>`; `ifconfig wan0 <IP address>` |
| `" "` | Denotes a text label on the interface | Click "Preferences" |
| `→` | Denotes menu hierarchy or operation order | Preferences → Monitoring Settings |
| `[ ]` | Denotes a window, menu, or dialog name | The [Display Setting] dialog |

### Command-Line Formats

| Format | Meaning |
|------|------|
| **Bold** | Command-line keywords (the part that remains unchanged in the command and is entered as it is) are expressed in **bold**. |
| *Italic* | Command-line parameters (the part that must be replaced with the actual value in the command) are expressed in *italic*. |
| [ ] | The part enclosed in "[ ]" is optional in command configuration. |
| { x \| y \| ... } | Select one from multiple options. |
| [ x \| y \| ... ] | Select one or none from multiple options. |
| { x \| y \| ... } * | Select at least one from multiple options. |
| [ x \| y \| ... ] * | Select one, multiple, or none from multiple options. |
| &<1-n> | The parameter preceding the & symbol can be repeated 1 to n times. |
| # | Lines starting with "#" are comment lines. |

### Note Signs

Notes and cautions in this manual use the following text blocks:

> **NOTE**: Indicates matters that require attention. Improper operations may cause data loss or device damage.

> **TIP**: Provides necessary supplements to or descriptions of the operation content.

## Technical Support

**Beijing InHand Networks Technology Co., Ltd. (Headquarters)**

Tel: 010-8417 0010

Address: 5F, Building 3, Courtyard No. 18 Ziyue Road, Chaoyang District, Beijing

**Chengdu Office**

Tel: 028-8679 8244

Address: 14F, China Taiping Financial Tower, 1777 Tianfu Avenue North Section, Wuhou District, Chengdu, Sichuan Province

**Guangzhou Office**

Tel: 020-8562 9571

Address: Unit B-130, Yuanyang NEEQ Creative Park, No. 5 Tangdong East Road, Tianhe District, Guangzhou

**Wuhan Office**

Tel: 027-8716 3566

Address: Room 2001, Building 11, Bali Haoting, No. 2 Luoyu East Road, Hongshan District, Wuhan, Hubei Province

**Shanghai Office**

Tel: 021-5480 8501

Address: Room 1103, No. 18 Shunyi Road, Putuo District, Shanghai

**Information Feedback**: support@inhandnetworks.com / info@inhandnetworks.com

## How to Use This Manual

**Reading paths:**

- First-time users: read [Chapter 1 Getting to Know the Device](#chapter-1-getting-to-know-the-device) → [Chapter 2 Installation and First-Time Use](#chapter-2-installation-and-first-time-use) → [Chapter 3 Common Configuration Scenarios](#chapter-3-common-configuration-scenarios) → [Chapter 4 Function Description and Parameter Reference](#chapter-4-function-description-and-parameter-reference) in order.
- Users already familiar with the device: refer directly to [Chapter 4 Function Description and Parameter Reference](#chapter-4-function-description-and-parameter-reference) or [Appendix A Troubleshooting](#appendix-a-troubleshooting).
- Developers and advanced users: refer to [Appendix C Command Reference](#appendix-c-command-reference).

**Quick task navigation:**

| Task | Section | Estimated Time |
|------|------|------|
| Power on and verify device status | [Chapter 2](#chapter-2-installation-and-first-time-use) | About 10 minutes |
| Connect to the Internet over 4G | [Scenario 1](#scenario-1-4g-cellular-networking) | About 5 minutes |
| Configure Ethernet parameters or a WAN port | [Scenario 2](#scenario-2-ethernet-and-wan-configuration) | About 10 minutes |
| Connect to a Wi-Fi network | [Scenario 3](#scenario-3-wi-fi-connection) | About 5 minutes |
| Pair Bluetooth devices and transfer files | [Scenario 4](#scenario-4-bluetooth-pairing-and-file-transfer) | About 10 minutes |
| Upgrade the system firmware | [Scenario 5](#scenario-5-system-upgrade) | About 20 minutes |
| Adjust the screen resolution | [Scenario 6](#scenario-6-screen-resolution-settings) | About 5 minutes |
| Query modem information (ICCID, IMEI, etc.) | [Appendix C](#appendix-c-command-reference) | As needed |

---

## Chapter 1 Getting to Know the Device

### 1.1 Overview

InBOX700 series is a 4G smart terminal developed by InHand Networks for the smart business and industrial sectors. The series supports multiple network access methods, including 3G/4G, Wi-Fi, and wired connections, and provides continuous network access. Local data can be collected and organized on the device and uploaded in real time to third-party cloud management platforms, enabling remote monitoring and management through cloud-based solutions.

The series is equipped with an RK3399 processor and a variety of peripheral interfaces to meet the diverse application requirements of most customers. The entire series adopts an industrial-grade design with higher stability and reliability, adapts to various environments and operating conditions, ensures continuous and stable device operation, reduces downtime, and delivers ongoing value to customers.

<p align="center"><img src="images/004.png" alt="Application diagram of the InBOX700 series"></p>

<p align="center"><strong>Figure 1-1 Application diagram</strong></p>

### 1.2 Packing List

> **NOTE**: Due to differences in product models and optional accessories, the following items may, but are not required to, be included in the package.

| Item | Quantity | Description |
|------|------|------|
| InBOX | 1 | InBOX series product |
| Product warranty card | 1 | Warranty period: 1 year |
| Antenna (optional accessory) | 1 | 3G/4G antenna |
|  | 1 | Wi-Fi antenna |
| AC power cord (optional accessory) | 1 | American, British, Australian, or European standard power cord |
| Power adapter (optional accessory) | 1 | 12VDC power adapter |

### 1.3 Appearance and Interfaces

#### 1.3.1 Appearance

This series features a metal shell with a protection rating of IP40. The appearance of some models is shown below.

<p align="center"><img src="images/005.jpg" alt="InBOX710 appearance"></p>

<p align="center"><strong>Figure 1-2 InBOX710 appearance (1)</strong></p>

<p align="center"><img src="images/006.jpg" alt="InBOX710 appearance"></p>

<p align="center"><strong>Figure 1-3 InBOX710 appearance (2)</strong></p>

<p align="center"><img src="images/007.jpg" alt="InBOX712 appearance"></p>

<p align="center"><strong>Figure 1-4 InBOX712 appearance (1)</strong></p>

<p align="center"><img src="images/008.jpg" alt="InBOX712 appearance"></p>

<p align="center"><strong>Figure 1-5 InBOX712 appearance (2)</strong></p>

<p align="center"><img src="images/009.png" alt="InBOX730 appearance"></p>

<p align="center"><strong>Figure 1-6 InBOX730 appearance (1)</strong></p>

<p align="center"><img src="images/010.png" alt="InBOX730 appearance"></p>

<p align="center"><strong>Figure 1-7 InBOX730 appearance (2)</strong></p>

#### 1.3.2 Interfaces

<p align="center"><img src="images/011.png" alt="InBOX730 interface layout"></p>

<p align="center"><strong>Figure 1-8 InBOX730 interfaces (1)</strong></p>

<p align="center"><img src="images/012.png" alt="InBOX730 interface layout"></p>

<p align="center"><strong>Figure 1-9 InBOX730 interfaces (2)</strong></p>

The InBOX700 series mainly includes four models: InBOX710, InBOX712, InBOX710-DS, and InBOX730. The peripheral interfaces of each model are as follows:

| Item | InBOX710 | InBOX712 | InBOX710-DS | InBOX730 |
|------|------|------|------|------|
| Buttons | Pwr ×1, Mode ×1 | Pwr ×1, Mode ×1 | Pwr ×1, Mode ×1 | Pwr ×1, Mode ×1 |
| Power interface | DIN-4pin | DIN-4pin | DIN-4pin | DIN-4pin |
| HDMI | 1 | 2 | 1 | 1 |
| SIM card | 1 | 1 | 2 | 2 |
| USB | USB2.0 ×2, USB3.0 ×1 | USB2.0 ×4, USB3.0 ×1 | USB2.0 ×2, USB3.0 ×1 | USB2.0 ×4, USB3.0 ×1 |
| RS485 | Optional (one DB9 can be replaced) | Optional (one DB9 can be replaced) | 3Pin industrial green terminal ×1 | 3Pin industrial green terminal ×2 |
| RS232 | DB9 ×3 | DB9 ×3 | DB9 ×1 | DB9 ×4 |
| Ethernet | 10/100Mbps ×1 | 10/100Mbps ×1 | 10/100/1000Mbps ×2 | 10/100/1000Mbps ×2 |
| Antenna interface | Wi-Fi ×1, 4G ×1 | Wi-Fi ×1, 4G ×1 | Wi-Fi ×2, 4G ×2 | Wi-Fi ×2, 4G ×1 |
| OTG | TypeC ×1 | TypeC ×1 | TypeC ×1 | TypeC ×1 |
| Bluetooth | Supported | Supported | Supported | Supported |

#### 1.3.3 RS485 Interface Definition

<p align="center"><img src="images/013.png" alt="RS485 interface definition"></p>

<p align="center"><strong>Figure 1-10 RS485 interface definition</strong></p>

| Pin | Definition |
|------|------|
| 1 | RS-485 signal B |
| 2 | RS-485 signal A |
| 3 | GND |

#### 1.3.4 Dimensions

<p align="center"><img src="images/015.jpg" alt="InBOX710 dimensions"></p>

<p align="center"><strong>Figure 1-11 InBOX710 dimensions</strong></p>

<p align="center"><img src="images/016.png" alt="InBOX712 dimensions"></p>

<p align="center"><strong>Figure 1-12 InBOX712 dimensions</strong></p>

<p align="center"><img src="images/017.png" alt="InBOX710-DS dimensions"></p>

<p align="center"><strong>Figure 1-13 InBOX710-DS dimensions</strong></p>

<p align="center"><img src="images/018.png" alt="InBOX730 dimensions"></p>

<p align="center"><strong>Figure 1-14 InBOX730 dimensions</strong></p>

### 1.4 LED Indicators

<p align="center"><img src="images/014.png" alt="LED indicators"></p>

<p align="center"><strong>Figure 1-15 LED indicators</strong></p>

| Indicator | State | Description |
|------|------|------|
| 3G/4G | Solid on | 3G/4G network connected normally |
| Wi-Fi | Solid on | Wi-Fi connected normally |
| Status | Blinking | System operating normally |
| Power | Solid on | Device powered on |

### 1.5 Restoring Factory Settings

The device can be restored through Recovery mode: power off the device, press and hold the MODE button while powering on to enter Recovery mode, then select the option of erasing user data and confirm with the power button. For details, see [4.1 Power On/Off and MODE Button](#41-power-onoff-and-mode-button).

### 1.6 Default Parameters

| Item | Default Value |
|------|------|
| Ethernet (eth0) IP address | 192.168.2.2 |
| Network ports (InBOX710-DS / InBOX730) | Both ports are LAN ports; WAN is disabled |
| ADB | Disabled |
| Dual-SIM function (InBOX710-DS) | Disabled |
| Dial failure threshold | After 30 dialing failures in total, the modem is reset; after 120 network registration failures in total, the dial-up service restarts |
| Dual-SIM switchover | After SIM1 fails to connect 5 times, the device automatically switches to SIM2 |

---

## Chapter 2 Installation and First-Time Use

### 2.1 Pre-Installation Preparation

| Category | Requirement |
|------|------|
| Power supply | 12V DC (InBOX730 supports 9~24V DC) |
| Operating temperature | -10°C to 60°C |
| Storage temperature | -40°C to 85°C |
| Relative humidity | 5% to 95% (non-condensing) |
| Installation environment | Keep out of direct sunlight, away from heat sources or areas with strong electromagnetic interference |

> **NOTE**: Before installation, check that all required cables and connectors are prepared and installed correctly.

### 2.2 Installation Guide

The InBOX700 series adopts wall-mounted installation.

1. Fix the device to the wall with appropriate mounting hardware. (Screw specifications are not detailed in the original document, to be supplemented.)
2. Install the grounding protection:
   1. Loosen the ground nut.
   2. Put the grounding ring of the cabinet grounding cable on the grounding post.
   3. Tighten the ground nut.
3. Install the antennas: connect the 3G/4G antenna and Wi-Fi antenna to the corresponding antenna interfaces.
4. Insert the SIM card(s) into the SIM card slot(s), if cellular networking is used.
5. Connect the power cord to the DIN-4pin power interface and power on the device.
6. Press the power button to start the device, and observe the LED indicators described in [1.4 LED Indicators](#14-led-indicators).

<p align="center"><img src="images/019.png" alt="Grounding installation"></p>

<p align="center"><strong>Figure 2-1 Grounding installation</strong></p>

> **NOTE**: Grounding the device improves its immunity to interference. Depending on the environment of use, connect the ground wire to the grounding post of the device.

> **NOTE**: Make sure the Wi-Fi antenna is connected before enabling the WLAN interface.

### 2.3 Quick Check

After installation, perform the following checks:

| Check Item | Expected Result |
|------|------|
| Power indicator | Solid on |
| Status indicator | Blinking |
| HDMI display (if connected) | The Debian desktop is displayed |
| Ethernet connection | The default address 192.168.2.2 is reachable (verified with the ping command) |
| 3G/4G indicator (if a SIM card is inserted) | Solid on after successful network registration |

---

## Chapter 3 Common Configuration Scenarios

### Scenario 1 4G Cellular Networking

**Goal**: Connect to the Internet through the 4G cellular network.

**Prerequisites**: The SIM card is inserted, the 4G antenna is installed, and the device is powered on.

**Estimated time**: About 5 minutes.

**Operation steps**:
1. Obtain root permission with the `sudo -s` command.
2. The InBOX700 series supports automatic APN matching and dial-up networking. If the SIM card cannot access the Internet through automatic dial-up, set the APN:

```
nvram set wan1_ppp_apn=vzwinternet   # set the APN of SIM card 1
nvram unset wan1_ppp_apn             # APN not set
```

   For the InBOX710-DS, SIM2 is configured as follows:

```
nvram set wan1_ppp_sim2_apn=vzwinternet   # set the APN of SIM card 2
nvram unset wan1_ppp_sim2_apn             # APN not set
```

3. Wait for the dial-up connection to be established.

**Verification**:
1. Check that the 3G/4G indicator is solid on.
2. Run `nvram get _wan1_siglevel` or `nvram get _wan1_network_type` to check the signal strength and network type.

**Common issues**:
- Dialing keeps failing: check the APN parameters and the SIM card (verify the SIM card works in a mobile phone); check the antenna connection and signal strength.
- The device resets the modem automatically: this occurs after 30 dialing failures in total and is a recovery mechanism; see [4.2 4G Dial-Up Parameters](#42-4g-dial-up-parameters).

### Scenario 2 Ethernet and WAN Configuration

**Goal**: View or modify the Ethernet IP parameters; enable and configure a WAN port on dual-port models.

**Prerequisites**: Root permission is obtained; the device is accessed through the HDMI display console or SSH.

**Estimated time**: About 10 minutes.

**Operation steps**:
1. View the current Ethernet configuration. The default address is 192.168.2.2:

```
cat /etc/network/interfaces
```

<p align="center"><img src="images/024.png" alt="Viewing the network configuration file"></p>

<p align="center"><strong>Figure 3-1 Viewing the network configuration file</strong></p>

2. Modify the configuration file to change the IP address:

```
vi /etc/network/interfaces
```

3. (InBOX710-DS / InBOX730 only) Enable the WAN port. By default, both network ports are LAN ports. To switch LAN1 to WAN:
   1. Use the `sudo -s` command to obtain root permission.
   2. Run the following commands:

```
systemctl unmask ih_vlan
systemctl enable ih_vlan
```

   3. Restart the device with the `reboot` command for the configuration to take effect.
4. (InBOX710-DS / InBOX730 only) Configure the WAN port.
   - For the InBOX710-DS: after LAN1 is switched to a WAN port, the WAN interface is wan0 and the LAN2 interface is lan0. Configure the IP as follows:

```
ifconfig wan0 <IP address> netmask <subnet mask>   # set the IP address and subnet mask
route add default gw <gateway>                     # set the gateway
```

   - For the InBOX730: modify the /etc/network/interfaces file with reference to the following configuration:

```
auto eth0
iface eth0 inet manual
auto wan0
iface wan0 inet static
address 192.168.10.2
netmask 255.255.255.0
gateway 192.168.10.1
dns-nameserver 192.168.10.1 8.8.8.8
vlan-raw-device eth0
auto lan0
iface lan0 inet static
address 192.168.2.2
netmask 255.255.255.0
vlan-raw-device eth0
```

**Restoration**: To switch the WAN port back to LAN1, run `systemctl mask ih_vlan` and restart the device with the `reboot` command.

**Verification**:
1. Run `ifconfig wan0` to confirm the configured IP address.
2. Ping the configured gateway to verify connectivity.

**Common issues**:
- Both ports remain LAN ports: confirm the model is InBOX710-DS or InBOX730 (this function is not applicable to InBOX710/InBOX712), and confirm the device has been restarted after running the ih_vlan commands.

### Scenario 3 Wi-Fi Connection

**Goal**: Connect the device to a wireless network.

**Prerequisites**: The Wi-Fi antenna is connected; the device is powered on.

**Estimated time**: About 5 minutes.

**Operation steps**:
1. Right-click the network icon ![](images/027.png) at the bottom right of the desktop and select `<Enable Wi-Fi>` to turn on Wi-Fi, as shown in Figure 3-3.

<p align="center"><img src="images/026.png" alt="Wi-Fi antenna connection"></p>

<p align="center"><strong>Figure 3-2 Wi-Fi antenna connection</strong></p>

<p align="center"><img src="images/028.png" alt="Enabling Wi-Fi"></p>

<p align="center"><strong>Figure 3-3 Enabling Wi-Fi</strong></p>

2. Left-click the same icon to display the Wi-Fi list. The SSIDs and security settings (open network or WPA/WPA2 protection) of surrounding Wi-Fi networks are scanned automatically.
3. Select a Wi-Fi network to connect. When an encrypted network is selected, the password input dialog box pops up automatically. Enter the password and click Connect, as shown in Figure 3-4.

<p align="center"><img src="images/029.png" alt="Wi-Fi list and connection"></p>

<p align="center"><strong>Figure 3-4 Wi-Fi list and connection</strong></p>

**Verification**: After connection, open a web page or run `ping` to verify Internet connectivity.

**Common issues**:
- Wi-Fi cannot be enabled or no networks are listed: check that the Wi-Fi antenna is connected (see Figure 3-2).

### Scenario 4 Bluetooth Pairing and File Transfer

**Goal**: Pair a Bluetooth device and transfer files over Bluetooth.

**Prerequisites**: This function applies to the InBOX710-DS and InBOX712; the target Bluetooth device is nearby and powered on.

**Estimated time**: About 10 minutes.

**Operation steps**:
1. Click the icon ![](images/021.png) in the lower-left corner of the desktop, click Preferences → Bluetooth Manager to open the Bluetooth connection interface [Bluetooth Devices], and click `<Search>` to search for nearby Bluetooth devices, as shown at Mark 1 in Figure 3-5.

<p align="center"><img src="images/031.png" alt="Bluetooth manager"></p>

<p align="center"><strong>Figure 3-5 Bluetooth manager</strong></p>

2. Find the target device in the search results, right-click the target device, and click `<Pair>` for pairing. After successful pairing, the pairing mark is displayed in the upper-left corner of the target device, as shown at Mark 2 in Figure 3-6.

> **CAUTION**: Bluetooth audio output is not supported currently.

<p align="center"><img src="images/033.png" alt="Bluetooth pairing"></p>

<p align="center"><strong>Figure 3-6 Bluetooth pairing</strong></p>

3. To transfer files: right-click the target device and click `<Send a File>`, as shown in Figure 3-7. In the pop-up selection box, select the file to be transferred, as shown in Figure 3-8, and double-click to start the transfer.

<p align="center"><img src="images/034.png" alt="Sending a file over Bluetooth"></p>

<p align="center"><strong>Figure 3-7 Sending a file over Bluetooth</strong></p>

<p align="center"><img src="images/035.png" alt="Selecting the file to transfer"></p>

<p align="center"><strong>Figure 3-8 Selecting the file to transfer</strong></p>

**Verification**: Confirm that the file appears on the receiving device.

**Common issues**:
- The target device is not found: ensure the target device is in discoverable/pairing mode and click `<Search>` again.

### Scenario 5 System Upgrade

**Goal**: Upgrade the system firmware (OTA).

**Prerequisites**: The OTA upgrade package is obtained from InHand technical support.

**Estimated time**: About 20 minutes.

**Method 1: Upgrade via USB disk**
1. Place the image file to be upgraded (the file name must be update.img) in the root directory of the USB flash drive.
2. Insert the USB flash drive into the device and enter Recovery mode (press and hold the MODE button while powering on; see [4.1 Power On/Off and MODE Button](#41-power-onoff-and-mode-button)).
3. Select `<apply update from udisk>` and perform the subsequent operations, as shown in Figure 3-9.

> **NOTE**: This method is mainly used when the system firmware is too large or the Debian system cannot be started.

<p align="center"><img src="images/020.png" alt="Recovery mode upgrade menu"></p>

<p align="center"><strong>Figure 3-9 Recovery mode upgrade menu</strong></p>

**Method 2: Upgrade via command**
1. Push the firmware to be upgraded (the file name must be update.img) into the /userdata directory.
2. Run the following command to upgrade:

```
update ota
```

> **NOTE**: When the OTA package is larger than the userdata partition, upgrade through the USB disk. Backing up a Debian system takes up considerable space, which reduces the available user space.

**Verification**: After the upgrade completes and the device restarts, run `cat /etc/inbox_version` to check the firmware version (see [Appendix C](#appendix-c-command-reference)).

### Scenario 6 Screen Resolution Settings

**Goal**: Adapt the screen resolution or modify it for the connected display.

**Prerequisites**: The device is powered on and a display is connected through HDMI.

**Estimated time**: About 5 minutes.

**Operation steps**:
1. Click the icon ![](images/021.png) in the lower-left corner of the desktop, and click Preferences → Monitoring Settings to open the resolution setting dialog box [Display Setting].
2. Select the resolution corresponding to the screen, as shown in Figure 3-10.

<p align="center"><img src="images/022.png" alt="Display setting dialog"></p>

<p align="center"><strong>Figure 3-10 Display setting dialog</strong></p>

3. Click `<Apply>`; a confirmation dialog box pops up. Click `<OK>`, as shown at Mark 1 in Figure 3-11.
4. Click `<Save>`, as shown at Mark 2 in Figure 3-11, to complete the setting.

<p align="center"><img src="images/023.png" alt="Applying and saving the resolution"></p>

<p align="center"><strong>Figure 3-11 Applying and saving the resolution</strong></p>

**Verification**: The screen displays normally at the selected resolution.

---

## Chapter 4 Function Description and Parameter Reference

### 4.1 Power On/Off and MODE Button

**Power on/off button**:
- When the device is powered on, press the power button for 10 seconds and then release it to shut down.
- When the device is powered and shut down, press the power button again to start up.

**MODE button**: The MODE button is a customized InHand button. After normal boot, developers can customize the button function. The button information is: Keycode: 88, KeyName: Mode.

InHand implementation: press this button while powering on to enter Recovery mode. In Recovery mode, the device can erase user data (restore factory settings) or upgrade the system, as shown in Figure 4-1. Use the MODE button again to move between options, and press the power button to confirm.

<p align="center"><img src="images/043.png" alt="Recovery mode interface"></p>

<p align="center"><strong>Figure 4-1 Recovery mode interface</strong></p>

### 4.2 4G Dial-Up Parameters

Before using the functions in this section, obtain root permission with the `sudo -s` command.

| Parameter | Command | Default Value | Description |
|------|------|------|------|
| APN of SIM1 | `nvram set wan1_ppp_apn=<APN>` / `nvram unset wan1_ppp_apn` | Automatic APN matching | Sets or clears the APN of SIM card 1 |
| APN of SIM2 (InBOX710-DS) | `nvram set wan1_ppp_sim2_apn=<APN>` / `nvram unset wan1_ppp_sim2_apn` | Automatic APN matching | Sets or clears the APN of SIM card 2 |
| Dialing failure threshold | `nvram set max_ppp_redial=<n>` | 30 | When a total of 30 dialing failures occur, the device automatically resets the modem to recover from the failure |
| Registration failure threshold | `nvram set max_modem_reset=<n>` | 120 | When a total of 120 network registration failures occur, the device automatically restarts the dial-up service to recover from the failure |
| Dual-SIM function (InBOX710-DS) | `nvram set dual_sim_enable=1` (enable) / `nvram set dual_sim_enable=0` (disable) / `nvram get dual_sim_enable` (query) | 0 (disabled) | The dual-card function is not enabled by default and needs to be enabled manually |
| Priority SIM card | `nvram set dual_sim_main=0` (SIM1) / `nvram set dual_sim_main=1` (SIM2) / `nvram get dual_sim_main` (query) | - | When the device starts (the dial-up service restarts after 120 failures), it detects the configured priority SIM card and switches to the designated card first |
| Dual-SIM switchover trigger | `nvram set dual_sim_max_retry=<n>` / `nvram get dual_sim_max_retry` | 5 | When the current SIM card fails to connect for the specified number of times, the device automatically switches to SIM2 and dials up for networking |

### 4.3 Serial Port Test

The serial port test verifies whether serial port communication on the InBOX700 works normally.

1. Connect the serial port on the InBOX700 to the serial port on the PC through a serial line, as shown in Figure 4-2.

<p align="center"><img src="images/037.png" alt="Serial port connection"></p>

<p align="center"><strong>Figure 4-2 Serial port connection</strong></p>

2. The serial port connected here is ttyO2. View the serial port connected to the PC through the Device Manager, as shown in Figure 4-3. COM4 is connected to the PC.

<p align="center"><img src="images/038.png" alt="Device Manager serial port list"></p>

<p align="center"><strong>Figure 4-3 Viewing the serial port in Device Manager</strong></p>

3. Open the 232 serial port ttyO2 with the command `sdebug /dev/ttyO2`, as shown in Figure 4-4.

<p align="center"><img src="images/039.png" alt="Opening the serial port with sdebug"></p>

<p align="center"><strong>Figure 4-4 Opening the serial port with sdebug</strong></p>

4. Open the Serial Port Assistant on the PC, set the port to COM4, and configure the baud rate to be consistent. Click the triangle icon in the upper-left part to open the serial port, as shown in Figure 4-5.

<p align="center"><img src="images/040.png" alt="PC serial port assistant settings"></p>

<p align="center"><strong>Figure 4-5 PC serial port assistant settings</strong></p>

5. Enter www.inhand.com.cn in the send area of the PC Serial Port Assistant and click Send. The corresponding characters are displayed on the device, as shown in Figure 4-6 and Figure 4-7.

<p align="center"><img src="images/041.png" alt="PC sending characters"></p>

<p align="center"><strong>Figure 4-6 PC sending</strong></p>

<p align="center"><img src="images/042.png" alt="Device receiving characters"></p>

<p align="center"><strong>Figure 4-7 Device receiving</strong></p>

### 4.4 File Management

Click the file manager icon ![](images/036.png) in the lower-left corner of the desktop to view the files and folders of the system; external storage can also be viewed.

### 4.5 ADB Mode

The InBOX700 supports ADB, but ADB is not enabled by default.

Enable conditions: an ih_factory file is required (without suffix, the content is empty), and the file needs to be in the root directory of a USB disk. Insert the USB disk into the device and power on the device; the device can then be accessed through `adb shell`.

---

## Chapter 5 Typical Application

### Case 1 Serial Device Data Collection and Cloud Reporting over 4G

**Scenario description**: In an unattended smart business scenario (such as a vending terminal or self-service kiosk), an InBOX710 collects data from on-site serial devices through RS485/RS232, and uploads the data in real time to a third-party cloud management platform over the 4G network for remote monitoring and management.

**Network topology**:

<p align="center"><img src="images/004.png" alt="Network topology of serial device data collection"></p>

<p align="center"><strong>Figure 5-1 Network topology of serial device data collection</strong></p>

**Device role**: The InBOX710 works as an edge computing terminal. It provides local access to serial devices through RS232/RS485 and to peripherals through USB; it provides network access through 4G, Wi-Fi, or Ethernet; and it uploads local data to the cloud platform for remote monitoring.

**Configuration steps**:
1. Install the device, and connect the antennas, SIM card, serial devices, and power supply. See [Chapter 2 Installation and First-Time Use](#chapter-2-installation-and-first-time-use).
2. Configure cellular networking so that the device accesses the Internet over 4G. See [Scenario 1 4G Cellular Networking](#scenario-1-4g-cellular-networking).
3. (Optional) Connect the local network devices and configure the Ethernet parameters or the WAN port. See [Scenario 2 Ethernet and WAN Configuration](#scenario-2-ethernet-and-wan-configuration).
4. Develop and deploy the data collection application on the Debian system. During development, ADB can be enabled for debugging; see [4.5 ADB Mode](#45-adb-mode).
5. Verify data reporting on the cloud platform.

**Reference sections**:
- [Chapter 2 Installation and First-Time Use](#chapter-2-installation-and-first-time-use)
- [Scenario 1 4G Cellular Networking](#scenario-1-4g-cellular-networking)
- [Scenario 2 Ethernet and WAN Configuration](#scenario-2-ethernet-and-wan-configuration)
- [4.5 ADB Mode](#45-adb-mode)
- [Appendix C Command Reference](#appendix-c-command-reference)

---

## Appendix A Troubleshooting

### 1 Cellular Network Problems

| Symptom | Possible Cause | Troubleshooting Steps | Related Section |
|------|------|------|------|
| The SIM card cannot access the Internet | APN is not configured correctly | 1. Obtain root permission with `sudo -s`<br>2. Set the APN: `nvram set wan1_ppp_apn=<APN>`<br>3. Verify the SIM card works in a mobile phone | [Scenario 1](#scenario-1-4g-cellular-networking) |
| Dialing keeps failing | Weak signal or antenna not connected | 1. Check the 4G antenna connection<br>2. Run `nvram get _wan1_siglevel` and `nvram get _wan1_sigrssi` to check the signal<br>3. Adjust the device position | [Scenario 1](#scenario-1-4g-cellular-networking) |
| The modem resets frequently | Failure thresholds are reached | 1. After 30 dialing failures in total, the modem is reset; after 120 registration failures in total, the dial-up service restarts<br>2. Adjust the thresholds with `nvram set max_ppp_redial=<n>` and `nvram set max_modem_reset=<n>` | [4.2](#42-4g-dial-up-parameters) |
| SIM2 does not work (InBOX710-DS) | The dual-SIM function is disabled | 1. Run `nvram set dual_sim_enable=1` to enable the dual-SIM function<br>2. Set the priority card with `nvram set dual_sim_main=<0/1>`<br>3. Check the switchover retry count with `nvram get dual_sim_max_retry` | [4.2](#42-4g-dial-up-parameters) |

### 2 Wired Network Problems

| Symptom | Possible Cause | Troubleshooting Steps | Related Section |
|------|------|------|------|
| The device cannot be accessed at 192.168.2.2 | The IP address has been modified | 1. Run `cat /etc/network/interfaces` to confirm the current address<br>2. Modify the file with `vi /etc/network/interfaces` if needed | [Scenario 2](#scenario-2-ethernet-and-wan-configuration) |
| The WAN port does not work | The function applies only to InBOX710-DS / InBOX730, and the ih_vlan service is not enabled | 1. Confirm the device model<br>2. Run `systemctl unmask ih_vlan` and `systemctl enable ih_vlan`<br>3. Restart the device with `reboot` | [Scenario 2](#scenario-2-ethernet-and-wan-configuration) |

### 3 Wi-Fi Problems

| Symptom | Possible Cause | Troubleshooting Steps | Related Section |
|------|------|------|------|
| Wi-Fi cannot be enabled or no networks are listed | The Wi-Fi antenna is not connected | 1. Connect the Wi-Fi antenna<br>2. Enable Wi-Fi again and refresh the list | [Scenario 3](#scenario-3-wi-fi-connection) |
| Connection to an encrypted network fails | Incorrect password | 1. Re-enter the correct password<br>2. Confirm the network security type (WPA/WPA2) | [Scenario 3](#scenario-3-wi-fi-connection) |

### 4 Bluetooth Problems

| Symptom | Possible Cause | Troubleshooting Steps | Related Section |
|------|------|------|------|
| The target device is not found | The target device is not in discoverable mode | 1. Set the target device to pairing/discoverable mode<br>2. Click `<Search>` again | [Scenario 4](#scenario-4-bluetooth-pairing-and-file-transfer) |
| Bluetooth audio cannot be played | Not supported | Bluetooth audio output is not supported currently | [Scenario 4](#scenario-4-bluetooth-pairing-and-file-transfer) |

### 5 System Problems

| Symptom | Possible Cause | Troubleshooting Steps | Related Section |
|------|------|------|------|
| The Debian system cannot start | Firmware abnormal | 1. Enter Recovery mode (press and hold the MODE button while powering on)<br>2. Select `<apply update from udisk>` to upgrade with a USB disk | [Scenario 5](#scenario-5-system-upgrade) |
| The screen display is abnormal | Incorrect resolution | 1. Open Preferences → Monitoring Settings<br>2. Select the appropriate resolution, then Apply → OK → Save | [Scenario 6](#scenario-6-screen-resolution-settings) |
| ADB is unavailable | The ih_factory file is missing | 1. Create an empty ih_factory file (no suffix) in the root directory of the USB disk<br>2. Insert the USB disk and power on the device<br>3. Access the device with `adb shell` | [4.5](#45-adb-mode) |

### 6 Serial Communication Problems

| Symptom | Possible Cause | Troubleshooting Steps | Related Section |
|------|------|------|------|
| No data is received on the PC | Wrong COM port or inconsistent baud rate | 1. Confirm the COM port in Device Manager<br>2. Set the serial port assistant to the same baud rate as the device<br>3. Open the port and resend | [4.3](#43-serial-port-test) |
| The device serial port cannot be opened | Wrong device name | 1. Confirm the device name (for example, ttyO2)<br>2. Open it with `sdebug /dev/ttyO2` | [4.3](#43-serial-port-test) |

---

## Appendix B Safety Precautions

1. Power requirements: 12V DC (the InBOX730 supports 9~24V DC). Confirm the power supply specification before connection.
2. Environmental requirements: operating temperature -10°C to 60°C; storage temperature -40°C to 85°C; relative humidity 5% to 95% (non-condensing).
3. Keep the device out of direct sunlight, away from heat sources or areas with strong electromagnetic interference.
4. Ground the device properly to improve its immunity to interference.
5. Check that all required cables and connectors are installed correctly before power-on.

> **CAUTION**: Improper operations may cause data loss or damage to the device.

---

## Appendix C Command Reference

### C.1 System Commands

| Command | Function | Example |
|------|------|------|
| `cat /etc/inbox_version` | View the InHand firmware version number | `cat /etc/inbox_version` |
| `cat /sys/class/net/eth0/address` | View the MAC address | `cat /sys/class/net/eth0/address` |
| `update ota` | Upgrade the firmware from /userdata/update.img | `update ota` |
| `sdebug /dev/ttyO2` | Open the serial port for debugging | `sdebug /dev/ttyO2` |
| `adb shell` | Access the device through ADB (requires the ih_factory file; see 4.5) | `adb shell` |
| `sudo -s` | Obtain root permission | `sudo -s` |

### C.2 Modem Status Commands (nvram)

| Command | Function |
|------|------|
| `nvram get _cur_sim` | View the SIM card currently in use |
| `nvram get _sim0_iccid` | Get the ICCID of SIM1 |
| `nvram get _sim1_iccid` | Get the ICCID of SIM2 |
| `nvram get _wan1_iccid` | Get the ICCID of the current SIM card |
| `nvram get _sim0_imei` / `nvram get _sim1_imei` / `nvram get _wan1_imei` | Get the IMEI. All three commands return the same value because the device has only one modem |
| `nvram get _sim0_imsi` / `nvram get _sim1_imsi` / `nvram get _wan1_imsi` | Get the IMSI |
| `nvram get _sim0_siglevel` / `nvram get _sim1_siglevel` / `nvram get _wan1_siglevel` | View the signal strength |
| `nvram get _sim0_sigrssi` / `nvram get _sim1_sigrssi` / `nvram get _wan1_sigrssi` | View the RSSI |
| `nvram get _sim0_plmn` / `nvram get _sim1_plmn` / `nvram get _wan1_plmn` | View the PLMN (Public Land Mobile Network) code |
| `nvram get _sim0_network_type` / `nvram get _sim1_network_type` / `nvram get _wan1_network_type` | View the network type |
| `nvram get _sim0_lac` / `nvram get _sim1_lac` / `nvram get _wan1_lac` | View the LAC (location area code) |
| `nvram get _sim0_cellid` / `nvram get _sim1_cellid` / `nvram get _wan1_cellid` | View the cell ID |
| `nvram get _sim0_vendor_id` / `nvram get _sim1_vendor_id` / `nvram get _wan1_vendor_id` | View the modem USB vendor ID (VID) |
| `nvram get _sim0_product_id` / `nvram get _sim1_product_id` / `nvram get _wan1_product_id` | View the modem USB product ID (PID) |

### C.3 Usage Examples

**Example 1: View the firmware version**

```
cat /etc/inbox_version
```

<p align="center"><img src="images/044.png" alt="Viewing the firmware version"></p>

<p align="center"><strong>Figure C-1 Viewing the firmware version</strong></p>

**Example 2: View the MAC address**

```
cat /sys/class/net/eth0/address
```

<p align="center"><img src="images/045.png" alt="Viewing the MAC address"></p>

<p align="center"><strong>Figure C-2 Viewing the MAC address</strong></p>

**Example 3: Query the ICCID and IMEI of the current SIM card**

```
nvram get _wan1_iccid
nvram get _wan1_imei
```

**Example 4: Query the signal strength of the current SIM card**

```
nvram get _wan1_siglevel
nvram get _wan1_sigrssi
```
