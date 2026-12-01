# MDT600 Standard Version Android User Manual

## Preliminary Information

### Statement

Thank you for choosing InHand products! Before using the product, read this user manual carefully and follow the statements below. Doing so helps protect intellectual property rights and ensures legal compliance, keeping the user experience consistent with the latest product information. If any questions arise, or written permission is needed, contact the InHand technical support team.

- Copyright Statement

This user manual contains content protected by copyright. The copyright of this user manual belongs to Beijing InHand Networks Technology Co., Ltd. and its licensors. Without written permission, no organization or individual may excerpt or reproduce any part or all of this manual, or distribute it in any form.

- Disclaimer

Product technologies and specifications are continuously updated, and the Company cannot guarantee that the materials in this user manual are fully consistent with the actual product. Therefore, the Company assumes no liability for any disputes arising from discrepancies between actual technical parameters and this user manual. Any product changes are subject to modification without prior notice, and the Company reserves the right of final interpretation.

- Copyright Information

The content of this user manual is protected by copyright law and belongs to Beijing InHand Networks Technology Co., Ltd. and its licensors. All rights reserved. Without written permission, the content of this manual may not be used, copied, or distributed in any form.

### Conventions

| Symbol | Meaning | Example |
|------|------|------|
| `< >` | Represents a variable or parameter that needs to be replaced with an actual value | `<IP address>` means a specific IP address needs to be filled in |
| `" "` | Represents a text label on the UI | Click "Save" |
| → | Represents a menu level or operation sequence | 【Settings】→【System】 |
| 【 】 | Represents a menu or page name | Go to the 【System】 page |

### Technical Support

**Beijing InHand Networks Technology Co., Ltd. (Headquarters)**

Tel: 010-8417 0010

Address: 5th Floor, Building 3, No. 18 Ziyue Road, Chaoyang District, Beijing

**Chengdu Office**

Tel: 028-8679 8244

Address: 14th Floor, China Taiping Finance Building, No. 1777 Tianfu Avenue North Section, Wuhou District, Chengdu, Sichuan Province

**Guangzhou Office**

Tel: 020-8562 9571

Address: Unit B-130, Ocean New Third Board Creative Park, No. 5 Tangdong East Road, Tianhe District, Guangzhou

**Wuhan Office**

Tel: 027-8716 3566

Address: Room 2001, Building 11, Bali Haoting, No. 2 Luoyu East Road, Hongshan District, Wuhan, Hubei Province

**Shanghai Office**

Tel: 021-5480 8501

Address: Room 1103, No. 18 Shunyi Road, Putuo District, Shanghai

### How to Use This Manual

- First-time users: recommended reading order: [1. Getting to Know the Device](#1-getting-to-know-the-device) → [2. Installation and First Use](#2-installation-and-first-use) → [3. Common Scenarios](#3-common-scenarios) → [4. Function Description and Parameter Reference](#4-function-description-and-parameter-reference)
- Users already familiar with the device: go directly to [4. Function Description and Parameter Reference](#4-function-description-and-parameter-reference) or [Appendix A Troubleshooting](#appendix-a-troubleshooting)

**Task Quick Navigation**

| Task | Section | Estimated Time |
|------|------|------|
| Set up the USB ADB development environment | [2.3 Establishing a USB ADB Connection](#23-establishing-a-usb-adb-connection) | About 15 minutes |
| Enable network ADB | [Scenario 1: Enabling Network ADB](#scenario-1-enabling-network-adb) | About 5 minutes |
| Flash firmware | [Scenario 2: Flashing Firmware](#scenario-2-flashing-firmware) | About 10 minutes |
| Perform an OTA upgrade | [Scenario 3: Upgrading via OTA](#scenario-3-upgrading-via-ota) | About 10 minutes |
| Configure the Ethernet interface | [Scenario 4: Configuring the Ethernet Interface](#scenario-4-configuring-the-ethernet-interface) | About 5 minutes |
| Develop and test peripherals | [4. Function Description and Parameter Reference](#4-function-description-and-parameter-reference) | As needed |
| Troubleshoot faults | [Appendix A Troubleshooting](#appendix-a-troubleshooting) | As needed |

## 1. Getting to Know the Device

### 1.1 Product Overview

The MDT600 is a high-performance embedded development platform based on the Rockchip RK3576 processor. Built on an 8 nm process technology, it integrates a powerful computing core with rich interface resources and is designed for edge computing, industrial automation, AI applications, and multimedia processing. The default operating system is Android 14.

- Core processor: The RK3576 adopts an octa-core 64-bit ARM architecture consisting of 4 high-performance Cortex-A72 cores and 4 high-efficiency Cortex-A53 cores, and supports dynamic power management to balance high performance and low power consumption.
- AI acceleration: The built-in independent NPU (Neural Processing Unit) delivers computing power of up to 6 TOPS, supports INT4/INT8/INT16/FP16 precision calculations, and efficiently runs AI models based on frameworks such as TensorFlow and PyTorch.
- Multimedia: Supports 8K@30fps video decoding (H.264/H.265/AV1, etc.) and 4K@60fps encoding. The integrated high-performance ISP (Image Signal Processor) supports 16MP camera input and HDR processing.
- Interfaces: Provides industrial-grade peripheral interfaces including RS485, RS232, CAN-FD, SATA, Gigabit Ethernet, GPIO (DI/DO), USB 3.0/2.0, fingerprint module, NFC, TF card, and AHD video input, meeting the requirements of complex device connection and control.

The product is suitable for intelligent gateways, machine vision, security surveillance, intelligent retail, and other scenarios that require high-performance computing, AI inference, and multi-peripheral integration.

### 1.2 Appearance

<p align="center"><img src="images/1763967070710-7f00b766-4d12-404b-ae4b-aeb8d7f281e8.png" alt="Front view of the MDT600"></p>

<p align="center"><strong>Figure 1-1 Front view of the MDT600</strong></p>

The front of the device integrates a touchscreen display, four user buttons (F1–F4), and a built-in speaker.

<p align="center"><img src="images/1775726204139-8bd0f108-c9f5-481f-9663-41f9acfc4043.png" alt="Rear view of the MDT600"></p>

<p align="center"><strong>Figure 1-2 Rear view of the MDT600</strong></p>

The rear of the device provides the NFC sensing area, the Ethernet port, the CAM 1–8 FAKRA camera connectors, and the Multi-Function interface.

<p align="center"><img src="images/1763967110676-8aeb1f1c-3ea8-47b2-af4b-65c1b06a5e07.png" alt="Side view of the MDT600"></p>

<p align="center"><strong>Figure 1-3 Side view of the MDT600</strong></p>

| Interface | Description |
|------|------|
| SIM | SIM card slot |
| SD Card | TF card slot |
| USB | Type-C USB port. Works in host mode for external USB devices such as USB drives and mice |
| DEBUG | Type-C debug port, used for ADB connection |

> **Note**: All models are equipped with blue GNSS FAKRA C-coded male connectors. Purple Cellular FAKRA D-coded male connectors are provided only on the MDT600-XXXX-ANT external antenna model.

### 1.3 Multi-function Interface

The multi-function interface is shown below.

<p align="center"><img src="images/1740982187229-24219518-8e26-4395-9484-f113411073ed.png" alt="Multi-function interface connector"></p>

<p align="center"><strong>Figure 1-4 Multi-function interface connector</strong></p>

The multi-function interface uses an Amphenol connector, model ECON250001 ATS15-26PA-BM01.

PIN definitions are listed below. PIN numbers are ordered from left to right, top to bottom.

| PIN | Signal | PIN | Signal | PIN | Signal | PIN | Signal |
|------|------|------|------|------|------|------|------|
| 1 | VIN+ | 8 | VIN- | 14 | RS232_RX | 20 | LO_OUT3 |
| 2 | IGT | 9 | LO_OUT1 | 15 | CAN1-H | 21 | LO_OUT4 |
| 3 | HI_IN2 | 10 | LO_OUT2 | 16 | CAN1-L | 22 | GND |
| 4 | LI_IN3 | 11 | GND | 17 | CAN-H | 23 | Left channel audio output |
| 5 | CI_IN4 | 12 | RS485_A | 18 | CAN-L | 24 | Right channel audio output |
| 6 | CI_IN5 | 13 | RS485_B / RS232_TX | 19 | GND | 25 | GND |
| 7 | CI_IN6 |  |  |  |  | 26 | MIC |

> **Note**: The pinout above applies to hardware version MB V1.4. For version MB V1.3, PIN13 is RS485B, and PIN15 is RS232_TX.

The hardware design schematic is shown below.

<p align="center"><img src="images/1764230622827-f4d31832-df50-4787-8349-6da0780af6f8.png" alt="Hardware design schematic of the multi-function interface"></p>

<p align="center"><strong>Figure 1-5 Hardware design schematic of the multi-function interface</strong></p>

### 1.4 Video Interface

The video interface shares the connector shown in Figure 1-4. PIN definitions are as follows.

| PIN | Signal | PIN | Signal | PIN | Signal | PIN | Signal |
|------|------|------|------|------|------|------|------|
| 1 | GND | 8 | GND | 14 | GND | 20 | GND |
| 2 | VIN1 | 9 | VIN3 | 15 | AHD5 | 21 | AHD7 |
| 3 | VDD1 | 10 | VDD3 | 16 | VCC5 | 22 | VCC7 |
| 4 | GND | 11 | GND | 17 | GND | 23 | GND |
| 5 | VIN2 | 12 | VIN4 | 18 | AHD6 | 24 | AHD8 |
| 6 | VDD2 | 13 | VDD4 | 19 | VCC6 | 25 | VCC8 |
| 7 | - |  |  |  |  | 26 | GND |

The corresponding schematic diagram is shown below.

<p align="center"><img src="images/1775726648035-19260182-99be-4fc1-99be-27855b0f2564.png" alt="Schematic diagram of the video interface"></p>

<p align="center"><strong>Figure 1-6 Schematic diagram of the video interface</strong></p>

### 1.5 Default Parameters

| Parameter | Default Value |
|------|------|
| Operating system | Android 14 |
| Ethernet (LAN mode) IP address | 192.168.1.100 |
| Ethernet (LAN mode) subnet mask | 255.255.255.0 |
| Network ADB port | 5555 |
| RS232 device node | /dev/ttyS8 |
| RS485 device node | /dev/ttyS1 |
| MCU serial port | /dev/ttyS10, baud rate 115200 |
| EEPROM device node | /sys/bus/nvmem/devices/5-00501/nvmem |

## 2. Installation and First Use

This chapter describes how to prepare the development environment and establish the first connection between a PC and the MDT600.

### 2.1 Preparation

| Item | Description |
|------|------|
| PC | Windows PC (Windows 11 recommended) |
| Type-C cable | Used to connect the PC to the DEBUG port of the MDT600 |
| Driver tool | DriverAssistant_v5.13, used to install the necessary drivers on Windows |
| ADB tool | Android platform-tools |
| USB drive (optional) | Used for the OTA upgrade, see [Scenario 3: Upgrading via OTA](#scenario-3-upgrading-via-ota) |
| WiFi network (optional) | Used for network ADB, see [Scenario 1: Enabling Network ADB](#scenario-1-enabling-network-adb) |

Download [DriverAssistant_v5.13.zip](https://inhandnetworks.yuque.com/attachments/yuque/0/2026/zip/23194738/1775726744530-fecd978b-585e-4a68-b138-6b349d0b794e.zip).

> **Note**: The DEBUG port and the USB port are mutually exclusive because they share the same host controller. See [2.3.6 Debug Port and USB Port Mutual Exclusion](#236-debug-port-and-usb-port-mutual-exclusion).

### 2.2 Installing Drivers

Use DriverAssistant_v5.13 to install the necessary drivers on Windows (Windows 11 recommended).

1. Download and extract [DriverAssistant_v5.13.zip](https://inhandnetworks.yuque.com/attachments/yuque/0/2026/zip/23194738/1775726744530-fecd978b-585e-4a68-b138-6b349d0b794e.zip).
2. Run the driver installation tool and complete the installation as prompted.

### 2.3 Establishing a USB ADB Connection

#### 2.3.1 Physical Connection

Connect one end of the Type-C cable to the PC and the other end to the DEBUG port of the MDT600, as shown below.

<p align="center"><img src="images/1763970044793-41ab9254-3ca2-413b-9a4c-27dda90b590c.png" alt="Connecting the Type-C cable to the DEBUG port"></p>

<p align="center"><strong>Figure 2-1 Connecting the Type-C cable to the DEBUG port</strong></p>

#### 2.3.2 Entering Developer Mode

1. Click "System Settings".

<p align="center"><img src="images/1763970425415-b4e7a87f-5b7f-4c08-a248-6b48332fad97.png" alt="System Settings page"></p>

<p align="center"><strong>Figure 2-2 System Settings page</strong></p>

2. Click "About tablet", then repeatedly tap "Build number".

<p align="center"><img src="images/1763970456798-b357c555-e7ed-4c1b-bf6b-7967125c76b0.png" alt="About tablet page"></p>

<p align="center"><strong>Figure 2-3 About tablet page</strong></p>

3. Continue until the message "No need, you are already a developer" appears.

<p align="center"><img src="images/1763970477131-fa681a3e-2d54-4c05-b490-def51bbb86dc.png" alt="Developer mode prompt"></p>

<p align="center"><strong>Figure 2-4 Developer mode enabled</strong></p>

4. Click "System", then find "Developer options".

<p align="center"><img src="images/1763970508667-1a6bcd01-d512-49b2-95d9-4a651af2ca7c.png" alt="Developer options entry"></p>

<p align="center"><strong>Figure 2-5 Developer options entry</strong></p>

#### 2.3.3 Enabling USB Debugging

In the Debugging section, turn on "USB debugging".

<p align="center"><img src="images/1763970535264-86c3f14f-093a-4222-8232-c5e8c63fa439.png" alt="Enabling USB debugging"></p>

<p align="center"><strong>Figure 2-6 Enabling USB debugging</strong></p>

#### 2.3.4 Downloading the ADB Tool

Download the ADB tool. Refer to the following link to download Android's platform-tools:

```bash
https://developer.android.com/tools/releases/platform-tools
```

#### 2.3.5 Verifying the ADB Environment

Execute the adb shell command. If the command executes successfully, the ADB environment has been set up correctly, as shown below.

<p align="center"><img src="images/1763971829381-c71c9c74-acc2-4cc3-a64a-97981898a558.png" alt="adb shell execution result"></p>

<p align="center"><strong>Figure 2-7 adb shell execution result</strong></p>

For ADB usage, refer to the following link:

```bash
https://adbshell.com/
```

#### 2.3.6 Debug Port and USB Port Mutual Exclusion

ADB uses the DEBUG port. The DEBUG port and the USB port are mutually exclusive because they share the same host controller. When the debug function is in use, the USB port works as a device. When the USB port is in use, for example for external USB drives or mice, the USB port works as a host. The USB port is shown below.

<p align="center"><img src="images/1763972117024-eb961f22-0202-4aa4-ae89-17b1e0c830fb.png" alt="USB port"></p>

<p align="center"><strong>Figure 2-8 USB port</strong></p>

> **Note**: USB ADB may cause the cellular network and the USB port to be unavailable, because the cellular modem and the USB port share the same USB host controller. In service environments, network ADB is recommended. See [Scenario 1: Enabling Network ADB](#scenario-1-enabling-network-adb).

### 2.4 Quick Check

After completing the operations in this chapter, verify the following items.

| No. | Check Item | Expected Result |
|------|------|------|
| 1 | Type-C cable | Connected to the DEBUG port of the device |
| 2 | Driver | DriverAssistant driver installation completed |
| 3 | Developer mode | The device is in developer mode and "USB debugging" is turned on |
| 4 | ADB tool | platform-tools has been downloaded and extracted |
| 5 | adb devices command | The connected device is listed |

## 3. Common Scenarios

### Scenario 1: Enabling Network ADB

**Goal**: Connect to the MDT600 over the network via ADB.

> **Note**: On the MDT600, network ADB is recommended over USB ADB, because USB ADB may cause the cellular network and the USB port to be unavailable, as the cellular modem and the USB port share the same USB host controller.

**Prerequisites**:

- Developer mode has been entered, see [2.3.2 Entering Developer Mode](#232-entering-developer-mode).
- The MDT600 and the computer are connected to the same local area network via WiFi.

**Estimated Time**: About 5 minutes.

**Procedure**:

1. Connect the MDT600 and the computer to the same local area network via WiFi.
2. Enter 【Settings】→【System】→【Developer options】.
3. Enable "Wireless debugging".

<p align="center"><img src="images/1763980798049-5e956b4f-b0ea-4972-baac-5f17ab4bc641.png" alt="Enabling wireless debugging"></p>

<p align="center"><strong>Figure 3-1 Enabling wireless debugging</strong></p>

4. Obtain the WLAN IP address of the device.

<p align="center"><img src="images/1763981037537-63c83369-0be6-4724-b170-b01ef2bdbf34.png" alt="Viewing the WLAN IP address"></p>

<p align="center"><strong>Figure 3-2 Viewing the WLAN IP address</strong></p>

<p align="center"><img src="images/1763981124869-cc1e18b8-1bce-4274-adc1-ccd7d58e846e.png" alt="WLAN IP address details"></p>

<p align="center"><strong>Figure 3-3 WLAN IP address details</strong></p>

5. On the computer, execute the following commands (replace the IP address with the actual WLAN IP address of the device):

```bash
adb connect 10.5.60.72
# Command output: connected to 10.5.60.72:5555

adb devices
# List of devices attached
# 10.5.60.72:5555    device
```

**Verification**:

1. The adb connect command returns `connected to <IP address>:5555`.
2. The adb devices command lists the device.

**Common Issues**:

- adb connect fails: Confirm that the device and the computer are on the same local area network, "Wireless debugging" is enabled, and the IP address is correct.

### Scenario 2: Flashing Firmware

**Goal**: Recover the device by flashing firmware when the device cannot boot normally.

**Prerequisites**:

- Drivers have been installed, see [2.2 Installing Drivers](#22-installing-drivers).
- The USB ADB connection is available, see [2.3 Establishing a USB ADB Connection](#23-establishing-a-usb-adb-connection).
- The firmware file has been obtained, for example, MADT600_std_fw_2.13.0_20251114.1752.img.
- The flashing tool package RKDevTool_v3.30_for_window.zip has been obtained.

**Estimated Time**: About 10 minutes.

**Procedure**:

1. Extract the flashing tool [RKDevTool_v3.30_for_window.zip](https://inhandnetworks.yuque.com/attachments/yuque/0/2026/zip/23194738/1775727029699-a4a22861-5485-4f66-8566-c196f594744f.zip).
2. Modify the configuration. Open config.ini with a text editor and set Selected to 2 (1-Chinese, 2-English).

<p align="center"><img src="images/1744969645038-b5b4db79-4741-431e-bbea-51f3282b0c8d.png" alt="Modifying config.ini"></p>

<p align="center"><strong>Figure 3-4 Modifying config.ini</strong></p>

3. Browse the firmware. Run RKDevTool.exe, select "Upgrade Firmware", click "Firmware", and browse to the firmware file, for example, MADT600_std_fw_2.13.0_20251114.1752.img.

<p align="center"><img src="images/1744969896191-c6bfa952-3e16-4ac0-987e-1ef2848efe54.png" alt="Browsing the firmware file"></p>

<p align="center"><strong>Figure 3-5 Browsing the firmware file</strong></p>

4. Enter download mode. Connect one end of the Type-C cable to the PC and the other end to the DEBUG port of the MDT600. Press and hold the F3 button while powering on the device; the device enters recovery mode. Then execute the command `adb shell reboot loader`. After the device restarts, RKDevTool discovers a loader device, as shown below.

<p align="center"><img src="images/1763977990982-b7d58082-426c-4c95-8d72-ba0f9554a1d3.png" alt="Loader device discovered"></p>

<p align="center"><strong>Figure 3-6 Loader device discovered</strong></p>

5. Flash the firmware. Click "Upgrade" and wait until the flashing is complete.

<p align="center"><img src="images/1763978032428-8f955ffd-96b3-481d-88b9-462b0ce4a822.png" alt="Flashing in progress"></p>

<p align="center"><strong>Figure 3-7 Flashing in progress</strong></p>

<p align="center"><img src="images/1763978117370-7f03b32c-47b3-42df-a6f8-d422d4dfac5a.png" alt="Flashing completed"></p>

<p align="center"><strong>Figure 3-8 Flashing completed</strong></p>

**Verification**:

1. The flashing tool indicates that the upgrade is completed.
2. The device reboots normally.

**Common Issues**:

- No loader device is discovered: Confirm that the F3 button is held while powering on the device, and that the `adb shell reboot loader` command has been executed.
- Flashing fails: Re-enter download mode and retry, and confirm the firmware file is complete.

### Scenario 3: Upgrading via OTA

**Goal**: Upgrade the system using an OTA upgrade package.

**Prerequisites**:

- The OTA upgrade package has been obtained, for example, MADT600-ota-2.13.0-20251114.1752.zip.
- Method A requires a USB drive; Method B requires an available ADB connection.

**Estimated Time**: About 10 minutes.

**Method A: USB Drive Upgrade**:

1. Copy the OTA upgrade package to the root directory of the USB drive and rename it to update.zip.
2. Turn off "USB debugging" in 【Developer options】, and disconnect the PC from the DEBUG port, because the DEBUG port and the USB port are mutually exclusive.
3. Insert the USB drive into the MDT600, as shown below.

<p align="center"><img src="images/1763978609269-5eba7edc-f376-4a85-96bd-d84fb86745a7.png" alt="Inserting the USB drive"></p>

<p align="center"><strong>Figure 3-9 Inserting the USB drive</strong></p>

4. Click 【Settings】→【System】→【Udisk system updates】, as shown below.

<p align="center"><img src="images/1763978708518-6cd6d34d-d9d0-4c92-b4a3-24c03350d1f3.png" alt="Udisk system updates menu"></p>

<p align="center"><strong>Figure 3-10 Udisk system updates menu</strong></p>

**Method B: Command Line Upgrade**:

1. Push the OTA upgrade package to the device and rename it to update.zip.

```bash
# Example
adb push .\MADT600-ota-2.13.0-20251114.1752.zip /sdcard/update.zip
```

2. Execute the upgrade command:

```bash
am broadcast -a com.ubox.upgraderom --include-stopped-packages
```

**Common Issues**:

- The upgrade is not triggered: Confirm that the package has been renamed to update.zip and placed in the root directory of the USB drive (Method A); confirm that USB debugging has been turned off and the PC has been disconnected from the DEBUG port (Method A); confirm that the push command executed successfully (Method B).

### Scenario 4: Configuring the Ethernet Interface

**Goal**: Configure the Ethernet interface as a WAN interface (DHCP or static IP) or a LAN interface.

Ethernet can be configured as a WAN interface or a LAN interface. As a LAN interface, only the IP address and subnet mask need to be configured for the network interface. If configured as a WAN interface, the IP address, subnet mask, gateway address, DNS address, and other parameters need to be configured.

**Prerequisites**: The Ethernet cable has been connected.

**Estimated Time**: About 5 minutes.

**Procedure**:

1. (Optional) Use DHCP as the WAN interface. The figure below shows the DHCP networking method.

<p align="center"><img src="images/1764041555561-c56cf512-74ca-43e3-9596-b82f30d450e3.png" alt="DHCP networking method"></p>

<p align="center"><strong>Figure 3-11 DHCP networking method</strong></p>

2. (Optional) Use a static IP as the WAN interface.

2.1 Click "Static IP Settings".

<p align="center"><img src="images/1764047423595-1fd5de3c-4edc-40e3-9e69-e00eb86a234c.png" alt="Static IP Settings entry"></p>

<p align="center"><strong>Figure 3-12 Static IP Settings entry</strong></p>

2.2 Check the box to use a static IP.

<p align="center"><img src="images/1764047468964-29aa4c55-b2a8-4e58-9c52-2c288fc4d901.png" alt="Enabling static IP"></p>

<p align="center"><strong>Figure 3-13 Enabling static IP</strong></p>

2.3 Fill in the IP address, Netmask, Gateway, DNS1, and DNS2 respectively, then click "SAVE".

<p align="center"><img src="images/1764047764235-b6db297e-1eaa-42ce-a303-48371008877a.png" alt="Configuring static IP parameters"></p>

<p align="center"><strong>Figure 3-14 Configuring static IP parameters</strong></p>

<p align="center"><img src="images/1764047777863-2622226a-eeff-48d5-9fc2-0f845831a9a2.png" alt="Saving the static IP configuration"></p>

<p align="center"><strong>Figure 3-15 Saving the static IP configuration</strong></p>

3. (Optional) Switch to LAN mode. Switch between WAN or LAN mode by clicking the interface mode, as shown below.

<p align="center"><img src="images/1764047812019-0564cbf4-53d8-402c-98f6-4ae3c2185bbd.png" alt="Switching the interface mode"></p>

<p align="center"><strong>Figure 3-16 Switching the interface mode</strong></p>

<p align="center"><img src="images/1764047828252-7c200e6e-8eea-43b6-bb85-66676dc44346.png" alt="Interface mode switched"></p>

<p align="center"><strong>Figure 3-17 Interface mode switched</strong></p>

After switching to LAN mode, the default IP address and subnet mask are 192.168.1.100 and 255.255.255.0, respectively.

**Verification**:

1. In WAN mode, confirm that the interface obtains an IP address via DHCP or uses the configured static IP.
2. In LAN mode, confirm that the IP address and subnet mask displayed on the page are 192.168.1.100 and 255.255.255.0.

## 4. Function Description and Parameter Reference

This chapter describes the peripheral interfaces of the MDT600 and provides development and testing references for each peripheral. Demo projects contain source code and an APK; the APK can be installed directly via the adb install command.

### 4.1 Audio

#### 4.1.1 Audio Playback

The MDT600 has a built-in SPEAKER and also supports analog audio output on PIN-23 and PIN-24 of the multi-function interface (see [1.3 Multi-function Interface](#13-multi-function-interface)).

Volume adjustment is shown in the following figure.

<p align="center"><img src="images/1763983047302-1a626b06-d7bb-45d2-a239-fc248f0cdabd.png" alt="Volume adjustment"></p>

<p align="center"><strong>Figure 4-1 Volume adjustment</strong></p>

#### 4.1.2 Audio Recording

**Description**: The MDT600 has a built-in MIC and also supports analog audio signal input (Headset), connected via PIN26 of the multi-function interface.

**Demo Project**: [app_test_audio.zip](https://inhandnetworks.yuque.com/attachments/yuque/0/2026/zip/23194738/1775727339091-c4ca3b8d-214b-44f1-9d71-a6ab79a3db32.zip) contains the source code and an APK. The APK can be installed directly via the adb install command.

The testing steps for the demo project are as follows:

<p align="center"><img src="images/1745228506563-de02d780-a82d-47c6-85b0-86f45af01da6.png" alt="Audio demo testing steps"></p>

<p align="center"><strong>Figure 4-2 Audio demo testing steps</strong></p>

When "MIC Record" is clicked, speak towards the MIC. The recording lasts for 10 seconds and then stops automatically, displaying the save path. Then click "Play" to play the recorded sound. Clicking "Headset" works in the same way.

### 4.2 Camera

The MDT600 supports connecting up to 4 AHD cameras simultaneously. The system camera only displays the feed from the first camera. An app is provided that can preview multiple camera feeds simultaneously.

[app_test_locamera.zip](https://inhandnetworks.yuque.com/attachments/yuque/0/2026/zip/23194738/1775728954009-9606eba4-e241-4b11-8ba3-d72baed8e05f.zip) contains the APK and source code.

First, install the APK file.

```bash
adb install app_test_locamera.apk
```

Click "START" to begin preview, as shown below.

<p align="center"><img src="images/1764049489402-9c70f9f5-6499-481c-ab6e-c8dfa5c9fdbc.png" alt="Camera preview start"></p>

<p align="center"><strong>Figure 4-3 Camera preview start</strong></p>

After starting the preview, the effect is as follows:

<p align="center"><img src="images/1764049548628-cef01395-e0f4-4f5c-a350-35222ed31c53.png" alt="Multi-camera preview effect"></p>

<p align="center"><strong>Figure 4-4 Multi-camera preview effect</strong></p>

### 4.3 CAN

[app_test_can.zip](https://inhandnetworks.yuque.com/attachments/yuque/0/2026/zip/23194738/1775727818108-12a309a8-6e30-47f6-8766-1bc77e6feb75.zip) contains the test APK and source code.

The test APK is located in the apk directory as IhCANDemo_debug.apk. Install it directly via the adb command.

```bash
adb install IhCANDemo_debug.apk
```

> **Note**: The internal CAN bus parameter settings in IhCANDemo_debug.apk are as follows:

```bash
ip link set can0 down
ip link set can0 type can bitrate 500000 sample-point 0.8 dbitrate 2000000 sample-point 0.8 fd on
ip link set can0 up
```

Open the app. The app can receive data sent by the other party and can also input data to be sent, then click "Send" to transmit, as shown below.

<p align="center"><img src="images/1764051066608-eadf0233-38ca-44ca-9a83-f512ba55f0f9.png" alt="CAN demo app"></p>

<p align="center"><strong>Figure 4-5 CAN demo app</strong></p>

### 4.4 NFC

[app_test_nfc.zip](https://inhandnetworks.yuque.com/attachments/yuque/0/2026/zip/23194738/1775727866900-8254582b-21eb-4020-b9ae-dff639fe02c7.zip) contains the APK and source code. The APK is located in the apk directory within app_test_nfc.zip. The APK installation command is as follows:

```bash
adb install app_test_nfc.apk
```

After opening the APK, click "Enable NFC", then tap an NFC card on the NFC area on the back of the MDT600 (see [1.2 Appearance](#12-appearance)) to obtain the card ID, as shown below.

<p align="center"><img src="images/1763448467972-9935a4bd-fc5c-42d4-877b-22242117196a.png" alt="NFC card reading"></p>

<p align="center"><strong>Figure 4-6 NFC card reading</strong></p>

### 4.5 RS232/RS485

The corresponding serial port device for RS232 is /dev/ttyS8.

The corresponding serial port device for RS485 is /dev/ttyS1.

Using RS232 as an example: extract [SerialPortUtility_r2.1.1.zip](https://inhandnetworks.yuque.com/attachments/yuque/0/2026/zip/23194738/1775727902938-a148c43f-aac2-4648-9c7d-2c921a78be44.zip), then install the serial port tool via the adb command. The command is as follows:

```bash
adb install SerialPortUtility_r2.1.1.apk
```

Connect the RS232 port and the peer device properly. In this example, a USB-to-RS232 adapter is connected to a PC. Then open the SerialPortUtility app, as shown below.

<p align="center"><img src="images/1764053391489-2acb83a3-0f21-4e1d-9a17-d5d298599c71.png" alt="SerialPortUtility app"></p>

<p align="center"><strong>Figure 4-7 SerialPortUtility app</strong></p>

Input the data to be sent, for example: "MDT600 Send RS232 Test Data", as shown below.

<p align="center"><img src="images/1764053609994-764c87db-75cc-40e3-8e05-12ae539f7855.png" alt="Entering data to send"></p>

<p align="center"><strong>Figure 4-8 Entering data to send</strong></p>

The PC end receives the data, as shown below.

<p align="center"><img src="images/1764053630889-909fe095-762f-41de-bfb2-bb943ee8e74a.png" alt="PC end receiving data"></p>

<p align="center"><strong>Figure 4-9 PC end receiving data</strong></p>

Similarly, when the PC sends data to the MDT600:

<p align="center"><img src="images/1764053669541-9e90a24f-a5da-42bc-a9a4-aa5630849b72.png" alt="PC end sending data"></p>

<p align="center"><strong>Figure 4-10 PC end sending data</strong></p>

The MDT600 receives the data, as shown below.

<p align="center"><img src="images/1764053698152-415e1df6-8a47-44a5-b2b4-97714c5b0a4f.png" alt="MDT600 receiving data"></p>

<p align="center"><strong>Figure 4-11 MDT600 receiving data</strong></p>

The testing method for RS485 is the same as for RS232.

### 4.6 Display

To set the system to full screen, enable 【Settings】→【Display】→【Full Screen】.

> **Note**: Enabling or disabling full-screen display requires a restart to take effect.

<p align="center"><img src="images/1764058322384-d1d27c28-126a-47ab-84eb-d4f58fbd1786.png" alt="Full screen setting"></p>

<p align="center"><strong>Figure 4-12 Full screen setting</strong></p>

### 4.7 GNSS

The version number of the GNSS module can be viewed via the ADB command, as shown below:

```bash
# Get the GNSS version number via the property service
getprop vendor.lc29h.firmware.version
# Output:
# LC29HCANR11A07S_DSA4
```

After extracting [gps_test.zip](https://inhandnetworks.yuque.com/attachments/yuque/0/2026/zip/23194738/1775728098086-5eec7fdf-f008-4024-800e-32e9e1a7de90.zip), the gps_test.apk file is obtained. Then install it via the adb command.

```bash
adb install gps_test.apk
```

<p align="center"><img src="images/1764054339449-990c8742-ade5-4f25-874b-702b90215ba4.png" alt="GNSS test app"></p>

<p align="center"><strong>Figure 4-13 GNSS test app</strong></p>

### 4.8 Fingerprint

The fingerprint module includes fingerprint enrollment and fingerprint verification.

[app_test_finger.zip](https://inhandnetworks.yuque.com/attachments/yuque/0/2026/zip/23194738/1775728126554-d45071b0-ddce-46fc-8217-d55ff68efbcf.zip) contains the APK and source code. Install app_test_finger-release.apk.

```bash
adb install app_test_finger-release.apk
```

#### 4.8.1 Fingerprint Enrollment

Click "ENROLL" in the app to perform fingerprint enrollment, as shown below.

<p align="center"><img src="images/1764056091870-ea8f7450-b732-4fcd-9e27-e304c0db4359.png" alt="Fingerprint enrollment entry"></p>

<p align="center"><strong>Figure 4-14 Fingerprint enrollment entry</strong></p>

Place a finger on the fingerprint module. The enrollment progress is displayed. If enrollment is successful, 100% is displayed.

<p align="center"><img src="images/1763006038483-e936d7af-0062-4b60-bd04-774c5df9baab.png" alt="Enrollment progress"></p>

<p align="center"><strong>Figure 4-15 Enrollment progress</strong></p>

#### 4.8.2 Fingerprint Verification

Click "AUTH" to verify the enrolled fingerprint, then touch the fingerprint module. If verification is successful, it is displayed as follows:

<p align="center"><img src="images/1764056629721-4f340988-c67d-424c-927c-b58eae80cd2e.png" alt="Fingerprint verification"></p>

<p align="center"><strong>Figure 4-16 Fingerprint verification</strong></p>

<p align="center"><img src="images/1763006049423-de4b1cdb-293e-49f9-8948-fee750d94c15.png" alt="Verification result"></p>

<p align="center"><strong>Figure 4-17 Verification result</strong></p>

### 4.9 SATA

#### 4.9.1 Partitioning and Formatting (Optional Operation)

Partitioning and formatting operations are mainly for replacing a new SATA disk or re-partitioning and formatting an existing SATA disk. Otherwise, proceed with caution to avoid data loss.

1. Confirm the device file with the following operation:

```bash
ls -l /sys/class/block | grep sata
# lrwxrwxrwx 1 root root 0 2025-11-25 08:03 sde -> ../../devices/platform/2a240000.sata/ata1/host1/target1:0:0/1:0:0:0/block/sde
```

The command output confirms that the SATA device is /dev/block/sde.

2. Partition the SATA disk:

```bash
# 1. Clear the partition table
sgdisk --zap-all /dev/block/sde

# 2. Create a GPT partition table
sgdisk --clear /dev/block/sde

# 3. Create a partition
sgdisk --new=0:0:0 --typecode=0:EBD0A0A2-B9E5-4433-87C0-68B6B72699C7 --change-name=0:"disk" /dev/block/sde
```

3. Format the SATA disk.

**ext4 filesystem**: If the system has already mounted the disk, perform the umount operation first, as follows:

```bash
mount | grep vold
# /dev/block/vold/public:8,65 on /mnt/media_rw/disk type ext4 (rw,dirsync,seclabel,nosuid,nodev,noatime)
# /dev/block/vold/public:8,65 on /mnt/pass_through/0/501b31dc-db21-4681-afcf-cc581e723022 type ext4 (rw,dirsync,seclabel,nosuid,nodev,noatime)

umount /mnt/pass_through/0/501b31dc-db21-4681-afcf-cc581e723022
umount /mnt/media_rw/disk
```

Perform the formatting operation:

```bash
mkfs.ext4 /dev/block/sde1
# mke2fs 1.46.6 (1-Feb-2023)
# /dev/block/sde1 contains a ext4 file system
#        last mounted on /storage/501b31dc-db21-4681-afcf-cc581e723022 on Tue Nov 25 10:14:41 2025
# Proceed anyway? (y,N) y
# Discarding device blocks: done
# Creating filesystem with 62514513 4k blocks and 15630336 inodes
# Filesystem UUID: f2c757db-aaee-4633-82e5-434ab49d432a
# Superblock backups stored on blocks:
#         32768, 98304, 163840, 229376, 294912, 819200, 884736, 1605632, 2654208,
#         4096000, 7962624, 11239424, 20480000, 23887872

# Allocating group tables: done
# Writing inode tables: done
# Creating journal (262144 blocks): done
# Writing superblocks and filesystem accounting information: done

# Reboot the device
reboot
```

After the device restarts, sde1 is mounted under the /mnt/media_rw/disk directory. However, the ext4 filesystem cannot specify uid and gid when mounting, so to ensure that apps can access it normally, the permissions need to be modified.

```bash
chmod 777 /mnt/media_rw/disk
```

**exfat filesystem**: Similarly, perform the umount operation first.

```bash
mount | grep vold
# /dev/block/vold/public:8,65 on /mnt/media_rw/disk type ext4 (rw,dirsync,seclabel,nosuid,nodev,noatime)
# /dev/block/vold/public:8,65 on /mnt/pass_through/0/f2c757db-aaee-4633-82e5-434ab49d432a type ext4 (rw,dirsync,seclabel,nosuid,nodev,noatime)

# Execute the umount operation
umount /mnt/pass_through/0/f2c757db-aaee-4633-82e5-434ab49d432a
umount /mnt/media_rw/disk
```

Perform the formatting operation:

```bash
mkfs.exfat /dev/block/sde1
# exfatprogs version : 1.1.1
# Creating exFAT filesystem(/dev/block/sde1, cluster size=131072)

# Writing volume boot record: done
# Writing backup volume boot record: done
# Fat table creation: done
# Allocation bitmap creation: done
# Upcase table creation: done
# Writing root directory entry: done
# Synchronizing...

# exFAT format complete!

# Reboot the device
reboot
```

#### 4.9.2 Mount Location and Read/Write

The SATA hard drive is mounted at /mnt/media_rw/disk. This directory can be read and written through a file manager.

<p align="center"><img src="images/1764066017936-d2f463ea-dccb-44d5-8e19-d66a5fbcd1ed.png" alt="Accessing the SATA disk through the file manager"></p>

<p align="center"><strong>Figure 4-18 Accessing the SATA disk through the file manager</strong></p>

### 4.10 IMU

The IMU module uses the LSM6DSOW module, which integrates a 3-axis digital accelerometer and a 3-axis digital gyroscope.

[app_test_sensor.zip](https://inhandnetworks.yuque.com/attachments/yuque/0/2026/zip/23194738/1775728167656-64469068-aa43-419e-bace-c7fd4b1c4fd9.zip) contains the APK and source code. After extraction, the APK file is located in the apk/release directory. Then install it via adb.

```bash
adb install app_test_sensor-release.apk
```

Then open the app, and the sensor data is displayed as follows:

<p align="center"><img src="images/1764058459426-64fc385c-c9fb-451d-a9e0-5aab1749d32e.png" alt="IMU sensor data"></p>

<p align="center"><strong>Figure 4-19 IMU sensor data</strong></p>

### 4.11 EEPROM

#### 4.11.1 Device Node

The read/write device node for the EEPROM is located at /sys/bus/nvmem/devices/5-00501/nvmem.

#### 4.11.2 Read Operation

```bash
android:/sys/bus/nvmem/devices/5-00501 # xxd nvmem
# 00000000: ffff ffff ffff ffff ffff ffff ffff ffff  ................
# 00000010: ffff ffff ffff ffff ffff ffff ffff ffff  ................
# 00000020: ffff ffff ffff ffff ffff ffff ffff ffff  ................
# 00000030: ffff ffff ffff ffff ffff ffff ffff ffff  ................
# 00000040: ffff ffff ffff ffff ffff ffff ffff ffff  ................
# 00000050: ffff ffff ffff ffff ffff ffff ffff ffff  ................
# 00000060: ffff ffff ffff ffff ffff ffff ffff ffff  ................
# 00000070: ffff ffff ffff ffff ffff ffff ffff ffff  ................
# 00000080: ffff ffff ffff ffff ffff ffff ffff ffff  ................
# 00000090: ffff ffff ffff ffff ffff ffff ffff ffff  ................
# 000000a0: ffff ffff ffff ffff ffff ffff ffff ffff  ................
# 000000b0: ffff ffff ffff ffff ffff ffff ffff ffff  ................
# 000000c0: ffff ffff ffff ffff ffff ffff ffff ffff  ................
# 000000d0: ffff ffff ffff ffff ffff ffff ffff ffff  ................
# 000000e0: ffff ffff ffff ffff ffff ffff ffff ffff  ................
# 000000f0: ffff ffff ffff ffff ffff ffff ffff ffff  ................
```

#### 4.11.3 Write Operation

```bash
echo -n -e "\x12\x34\x56\x78\x87\x65\x43\x21" > nvmem
xxd nvmem
# 00000000: 1234 5678 8765 4321 ffff ffff ffff ffff  .4Vx.eC!........
# 00000010: ffff ffff ffff ffff ffff ffff ffff ffff  ................
# 00000020: ffff ffff ffff ffff ffff ffff ffff ffff  ................
# 00000030: ffff ffff ffff ffff ffff ffff ffff ffff  ................
# 00000040: ffff ffff ffff ffff ffff ffff ffff ffff  ................
# 00000050: ffff ffff ffff ffff ffff ffff ffff ffff  ................
# 00000060: ffff ffff ffff ffff ffff ffff ffff ffff  ................
# 00000070: ffff ffff ffff ffff ffff ffff ffff ffff  ................
# 00000080: ffff ffff ffff ffff ffff ffff ffff ffff  ................
# 00000090: ffff ffff ffff ffff ffff ffff ffff ffff  ................
# 000000a0: ffff ffff ffff ffff ffff ffff ffff ffff  ................
# 000000b0: ffff ffff ffff ffff ffff ffff ffff ffff  ................
# 000000c0: ffff ffff ffff ffff ffff ffff ffff ffff  ................
# 000000d0: ffff ffff ffff ffff ffff ffff ffff ffff  ................
# 000000e0: ffff ffff ffff ffff ffff ffff ffff ffff  ................
# 000000f0: ffff ffff ffff ffff ffff ffff ffff ffff  ................
```

### 4.12 Buttons

#### 4.12.1 F3

The F3 button is mapped to the key value KEY_F12.

```bash
getevent -l -d /dev/input/event6

# EV_KEY       KEY_F12              DOWN
# EV_SYN       SYN_REPORT           00000000
# EV_KEY       KEY_F12              UP
# EV_SYN       SYN_REPORT           00000000
```

Meanwhile, the Android framework layer maps this key value to a broadcast:

```bash
# Broadcast action
android.intent.action.ENG_MODE_SWITCH

# Data carried by the broadcast
# key -- state
# value --- type int, 1/0
```

#### 4.12.2 F4

The F4 button is mapped to the key value KEY_POWER.

```bash
getevent -l -d /dev/input/event6
# EV_KEY       KEY_POWER            DOWN
# EV_SYN       SYN_REPORT           00000000
# EV_KEY       KEY_POWER            UP
# EV_SYN       SYN_REPORT           00000000
```

### 4.13 MCU

The MCU can control the background lights of buttons F1 and F2, read F1 and F2 button events, and also read DI (Digital Input) and output DO (Digital Output).

The Android firmware comes with a built-in mcu command tool to read/write MCU registers to get/control the corresponding peripheral information.

[serial-mcu-master.zip](https://inhandnetworks.yuque.com/attachments/yuque/0/2026/zip/23194738/1775728358056-101599a0-f120-455a-8632-c2abe48a5844.zip) contains the source code for the mcu command. It can be integrated into user programs.

MCU Register Information: [MADT MCU Registers](https://inhandnetworks.yuque.com/gmgm6g/cnqvbk/wt9plr7c550rz0g9)

MCU Register Protocol: [MDT MCU Protocol](https://inhandnetworks.yuque.com/gmgm6g/cnqvbk/wt9plr7c550rz0g9#pvAg)

#### 4.13.1 Register Read/Write

```bash
139|android:/ # mcu
base is mcu
open device /dev/ttyS10 for operation(fd:3), baudrate:115200, databits:8, stopbit:1, xonoff:0
(MCU)# help
Usage:
        read <count> <reg>
        write <count> <reg> [byte1 byte2 ...]
(MCU)#
```

> **Note**: Before writing to a register, the write protection needs to be unlocked first; otherwise, writing to the register fails.

```bash
(MCU)# write "01 19 FE"
02 A1 01 19 FE 47 03
```

#### 4.13.2 MCU Firmware Version

<p align="center"><img src="images/1764232815496-11d875a6-2a94-44cf-aacb-bfad051f3f55.png" alt="MCU firmware version register"></p>

<p align="center"><strong>Figure 4-20 MCU firmware version register</strong></p>

Read the firmware version number:

```bash
(MCU)# read "01 00"
02 A2 01 00 A3 03
(MCU)# 02 A2 01 00 03 A0 03
```

The firmware version number can be seen from the returned result as 0x03.

#### 4.13.3 Button Reading

<p align="center"><img src="images/1744350395348-d510780e-544d-49eb-81e5-4b12dbeba80e.png" alt="Key register description"></p>

<p align="center"><strong>Figure 4-21 Key register description</strong></p>

| Name | Description |
|------|------|
| Key1 (F1) | When a key is pressed, the corresponding bit is set to 1. After a successful read, the next read sets it to 0. |
| Key2 (F2) | Same as Key1 (F1). |

On the current device, only Key1 (F1) and Key2 (F2) events can be read.

The following shows reading an F1 button event.

```bash
(MCU)# read "01 07"
02 A2 01 07 A4 03
(MCU)# 02 A2 01 07 01 A5 03
```

The following shows reading an F2 button event.

```bash
(MCU)# read "01 07"
02 A2 01 07 A4 03
(MCU)# 02 A2 01 07 02 A6 03
```

#### 4.13.4 LED Control

##### LED Color

<p align="center"><img src="images/1764150836486-89929e12-a91f-4bae-af52-59e2e057896e.png" alt="LED color register"></p>

<p align="center"><strong>Figure 4-22 LED color register</strong></p>

<p align="center"><img src="images/1764150875292-6be7ce23-79c8-41ac-a99f-77f26878b554.png" alt="LED color register (continued)"></p>

<p align="center"><strong>Figure 4-23 LED color register (continued)</strong></p>

Key[1-4] Led Status & Color is used to view and set the button color (BGR format).

The following shows viewing the background light of the Key1 (F1) button.

```bash
read "03 0c"
02 A2 03 0C AD 03
(MCU)# 02 A2 03 0C FF FF FF 52 03
```

The read value is FF(B) FF(G) FF(R), indicating white.

The following sets the background light of the Key1 (F1) button to red.

```bash
write "03 0C 00 00 FF"
02 A1 03 0C 00 00 FF 51 03
```

The display effect is as follows:

<p align="center"><img src="images/1764151666815-45eacfda-f925-4475-b67b-559c0e486a4e.png" alt="LED color display effect"></p>

<p align="center"><strong>Figure 4-24 LED color display effect</strong></p>

##### LED Status

<p align="center"><img src="images/1764151833815-780a33fc-d5dd-42ab-9651-49302c6e271a.png" alt="LED status register"></p>

<p align="center"><strong>Figure 4-25 LED status register</strong></p>

The following shows viewing the status of the four LEDs.

```bash
(MCU)# read "01 0b"
02 A2 01 0B A8 03
(MCU)# 02 A2 01 0B 55 FD 03
```

The following sets the four LEDs to blink.

```bash
(MCU)# write "01 0b ff"
02 A1 01 0B FF 54 03
```

##### LED Brightness

The brightness of the LEDs of the 4 groups of keys is uniformly controlled by a register.

<p align="center"><img src="images/1764227091984-5e511430-07f2-4a33-9bba-5a8188a17147.png" alt="LED brightness register"></p>

<p align="center"><strong>Figure 4-26 LED brightness register</strong></p>

Query brightness:

```bash
(MCU)# read "01 0A"
02 A2 01 0A A9 03
(MCU)# 02 A2 01 0A 7F D6 03
```

Set the brightness to the maximum value:

```bash
(MCU)# write "01 0A FF"
02 A1 01 0A FF 55 03
```

#### 4.13.5 Input/Output

**Input**

<p align="center"><img src="images/1764147461833-5a92f9f3-f7bf-4d69-8776-62077a9c0f9a.png" alt="Input register"></p>

<p align="center"><strong>Figure 4-27 Input register</strong></p>

| Name | Description |
|------|------|
| IN1-IN6 | DI input |
| WD_stop | The CPU periodically (15 s) toggles a GPIO connected to the MCU. If the MCU does not detect the GPIO toggling continuously for 3 minutes, it resets the CPU. WD_stop instructs the MCU not to perform this check. This function is mainly used during firmware flashing, when the CPU cannot perform the signal toggling (feed the dog) operation, thus avoiding a reset. |

The following shows reading the DI register information:

```bash
(MCU)# read "01 08"
02 A2 01 08 AB 03
(MCU)# 02 A2 01 08 41 EA 03
```

The returned value is 41, indicating that the ignition signal IN1/IGT was read, and WD_stop was also read.

**Output**

<p align="center"><img src="images/1764147704412-9b2e3d85-caa7-4469-be27-9589a268fa94.png" alt="Output register"></p>

<p align="center"><strong>Figure 4-28 Output register</strong></p>

<p align="center"><img src="images/1764147716242-871d2f39-fb6f-4b4f-9aa4-d7ed3a1dd563.png" alt="Output register (continued)"></p>

<p align="center"><strong>Figure 4-29 Output register (continued)</strong></p>

Input active level control:

| Name | Description |
|------|------|
| FPG_C_IN4 | Controls the active level of the DI input. If 0, it means active low; if 1, it means active high. |
| FPG_C_IN5 | Same as above. |
| FPG_C_IN6 | Same as above. |

Output:

| Name | Description |
|------|------|
| FPG_OUT1_L_N | DO output. If the value is 1, it outputs low; otherwise, it outputs high impedance. |
| FPG_OUT2_L_N | Same as above. |
| FPG_OUT3_L_N | Same as above. |
| FPG_OUT4_L_N | Same as above. |
| FPG_POWER_HOLD | When the IGT signal value is 0, determines whether to continue supplying power to the CPU. If this value is 0, power is cut off immediately; if this value is 1, power continues to be supplied to the CPU. |
| CAN_PWR_EN | Determines whether to supply power to the CAN module after power is cut off from the CPU. If this value is 1, power is supplied to the CAN module. When the CAN module receives a wake-up signal frame, it sends an interrupt to the MCU, and the MCU then supplies power to the CPU. |
| PWR_EN | Controls whether to supply power to the CPU. This value should be 1. |

The following shows a register read operation.

```bash
read "01 2f"
02 A2 01 2F 8C 03
(MCU)# 02 A2 01 2F 1F 93 03
read "01 30"
02 A2 01 30 93 03
(MCU)# 02 A2 01 30 03 90 03
```

Register 2f returns a value of 1F, indicating that FPG_OUT1_L_N and FPG_OUT2_L_N are outputting low; CAN_PWR_EN is 1; PWR_EN is 1; FPG_POWER_HOLD is 1.

The following sets IN4-IN6 to active high input.

```bash
(MCU)# write "01 2f ff"
02 A1 01 2F FF 70 03

(MCU)# read "01 2f"
02 A2 01 2F 8C 03
(MCU)# 02 A2 01 2F FF 73 03
```

#### 4.13.6 Temperature

<p align="center"><img src="images/1764232542174-e30f3ca4-bbd4-4b7b-918d-303dad5c015c.png" alt="Temperature register"></p>

<p align="center"><strong>Figure 4-30 Temperature register</strong></p>

Read the temperature:

```bash
(MCU)# read "01 09"
02 A2 01 09 AA 03
(MCU)# 02 A2 01 09 25 8F 03
```

In the returned result `02 A2 01 09 25 8F 03`, 25 indicates a temperature of 25 degrees Celsius.

### 4.14 Startup Script

After the system starts up, it checks whether the file /sdcard/setup.sh exists. If it exists, the system executes this script.

Prepare the script and use the following command to place the file at /sdcard/setup.sh:

```bash
adb push setup.sh /sdcard/
```

Then, check and test whether the setup.sh script has any issues:

```bash
adb shell
sh /data/media/0/setup.sh
```

If there are no errors, the script executes successfully. The execution logs of the script can be viewed with the following command:

```bash
logcat -s setupsh
# Below is the execution result of the command.
# --------- beginning of main
# 02-05 05:26:08.258  1457  1457 V setupsh : setup.sh start...
# 02-05 05:26:08.312  1459  1459 V setupsh : setup.sh  end...
```

> **Note**: If the following error occurs, run the dos2unix command.

```bash
adb shell
sh /sdcard/setup.sh
# : inaccessible or not found
# : inaccessible or not found
# : inaccessible or not found
# : inaccessible or not found
```

The dos2unix command is as follows:

```bash
adb shell
dos2unix /sdcard/setup.sh
```

Below is the example code for [setup.sh](https://inhandnetworks.yuque.com/attachments/yuque/0/2026/sh/23194738/1775724759676-90b279aa-2eff-4d81-ad46-2cf4b8290dba.sh):

```bash
#!/system/bin/sh

export PATH=/system/bin:/system/xbin:$PATH
TAG="setupsh"

log -p v -t ${TAG} "setup.sh start..."

ip rule add from all lookup main

log -p v -t ${TAG} "setup.sh  end..."
```

> **Note**: Only versions released after February 5, 2026 support automatically executing /sdcard/setup.sh.

## 5. Typical Application

### Case 1: In-Vehicle Data Collection Terminal

**Scenario Description**: The MDT600 is used as an in-vehicle terminal in fleet management scenarios. The device reads vehicle bus data through CAN, obtains positioning through GNSS, captures the vehicle surroundings through AHD cameras, and detects the ignition status through the IGT signal. After the ignition is switched off, the device can continue to supply power through the FPG_POWER_HOLD function to complete data upload. The operator interacts through the touchscreen and the F1/F2 buttons.

**Network Topology**:

- Vehicle power supply is connected to PIN1 (VIN+) and PIN8 (VIN-) of the multi-function interface; the ignition signal line is connected to PIN2 (IGT).
- CAN1-H/CAN1-L (PIN15/PIN16) are connected to the vehicle CAN bus.
- The GNSS antenna is connected to the blue FAKRA C-coded connector on the rear of the device.
- AHD cameras are connected to the video interface.
- The engineering PC and the MDT600 are connected to the same WiFi network for application deployment and debugging (network ADB).

**Device Role**: The MDT600 acts as the in-vehicle edge computing terminal, responsible for vehicle bus data acquisition, positioning, video capture, local display and interaction, and vehicle power management.

**Configuration Steps**:

1. Complete the power wiring: connect the vehicle power supply to PIN1 (VIN+) and PIN8 (VIN-), and connect the ignition signal to PIN2 (IGT). See [1.3 Multi-function Interface](#13-multi-function-interface).
2. Connect CAN1-H/CAN1-L to the vehicle CAN bus. See [1.3 Multi-function Interface](#13-multi-function-interface).
3. Install the GNSS antenna (blue FAKRA C-coded connector). See [1.2 Appearance](#12-appearance).
4. Connect AHD cameras to the video interface. See [1.4 Video Interface](#14-video-interface).
5. Enable network ADB and deploy business applications. See [Scenario 1: Enabling Network ADB](#scenario-1-enabling-network-adb).
6. Verify CAN data transceiving with IhCANDemo_debug.apk. See [4.3 CAN](#43-can).
7. Verify GNSS positioning with gps_test.apk. See [4.7 GNSS](#47-gnss).
8. Verify multi-camera preview with app_test_locamera.apk. See [4.2 Camera](#42-camera).
9. Configure the FPG_POWER_HOLD register so that the device continues to supply power to the CPU after the IGT signal becomes 0. See [4.13.5 Input/Output](#4135-inputoutput).
10. Place the auto-start script at /sdcard/setup.sh so that business applications start automatically at boot. See [4.14 Startup Script](#414-startup-script).

**Reference Sections**:

- [2. Installation and First Use](#2-installation-and-first-use)
- [3. Common Scenarios](#3-common-scenarios)
- [4.13 MCU](#413-mcu)

## Appendix A Troubleshooting

### 1 ADB Connection Issues

| Symptom | Possible Cause | Troubleshooting Steps | Reference Section |
|------|------|------|------|
| USB ADB device not listed | USB debugging not enabled | 1. Enter 【Developer options】<br>2. Turn on "USB debugging" | [Enabling USB Debugging](#233-enabling-usb-debugging) |
| USB ADB device not listed | Driver not installed | 1. Reinstall the drivers with DriverAssistant_v5.13 | [Installing Drivers](#22-installing-drivers) |
| USB ADB device not listed | Cable connected to the USB port instead of the DEBUG port | 1. Reconnect the Type-C cable to the DEBUG port | [Physical Connection](#231-physical-connection) |
| adb connect fails | Device and PC not on the same LAN | 1. Connect the device and the PC to the same WiFi network | [Scenario 1: Enabling Network ADB](#scenario-1-enabling-network-adb) |
| adb connect fails | Wireless debugging disabled | 1. Enable "Wireless debugging" in 【Developer options】 | [Scenario 1: Enabling Network ADB](#scenario-1-enabling-network-adb) |
| USB devices cannot be used during ADB debugging | The DEBUG port and the USB port share the same host controller and are mutually exclusive | 1. Stop the debug session before using USB devices<br>2. Or switch to network ADB | [Debug Port and USB Port Mutual Exclusion](#236-debug-port-and-usb-port-mutual-exclusion) |
| Cellular network unavailable during USB ADB | The cellular modem and the USB port share the same USB host controller | 1. Use network ADB instead of USB ADB | [Scenario 1: Enabling Network ADB](#scenario-1-enabling-network-adb) |

### 2 Firmware Flashing and Upgrade Issues

| Symptom | Possible Cause | Troubleshooting Steps | Reference Section |
|------|------|------|------|
| Loader device not discovered | F3 button not held during power-on | 1. Power off the device<br>2. Press and hold F3 while powering on | [Scenario 2: Flashing Firmware](#scenario-2-flashing-firmware) |
| Loader device not discovered | `adb shell reboot loader` not executed | 1. Enter recovery mode<br>2. Execute `adb shell reboot loader` | [Scenario 2: Flashing Firmware](#scenario-2-flashing-firmware) |
| OTA upgrade not triggered | OTA package not renamed or not in the root directory | 1. Rename the package to update.zip<br>2. Place it in the root directory of the USB drive | [Scenario 3: Upgrading via OTA](#scenario-3-upgrading-via-ota) |
| OTA upgrade not triggered | USB debugging still enabled or the DEBUG port cable still connected | 1. Turn off "USB debugging"<br>2. Disconnect the PC from the DEBUG port | [Scenario 3: Upgrading via OTA](#scenario-3-upgrading-via-ota) |
| setup.sh reports "inaccessible or not found" | Script contains Windows line endings | 1. Execute `dos2unix /sdcard/setup.sh` | [Startup Script](#414-startup-script) |
| setup.sh not executed at startup | Firmware version does not support this feature | 1. Confirm the firmware version is later than the February 5, 2026 version<br>2. Upgrade the firmware if necessary | [Scenario 3: Upgrading via OTA](#scenario-3-upgrading-via-ota) |

### 3 Peripheral Issues

| Symptom | Possible Cause | Troubleshooting Steps | Reference Section |
|------|------|------|------|
| No data transceiving on RS232/RS485 | Wrong serial port device node | 1. RS232 uses /dev/ttyS8<br>2. RS485 uses /dev/ttyS1 | [RS232/RS485](#45-rs232rs485) |
| No data transceiving on RS232/RS485 | Wiring incorrect | 1. Check the wiring according to the PIN definitions | [Multi-function Interface](#13-multi-function-interface) |
| SATA disk not accessible | Disk not partitioned or formatted | 1. Confirm the device file<br>2. Partition and format the disk | [SATA](#49-sata) |
| App cannot write the SATA disk (ext4) | Directory permissions insufficient | 1. Execute `chmod 777 /mnt/media_rw/disk` | [SATA](#49-sata) |
| NFC card ID not displayed | NFC not enabled | 1. Click "Enable NFC" in the app before tapping the card | [NFC](#44-nfc) |
| Only the first camera feed displayed | System camera limitation | 1. Use the multi-camera preview app (app_test_locamera) | [Camera](#42-camera) |
| MCU register write fails | Write protection not unlocked | 1. Execute `write "01 19 FE"` to unlock write protection before writing | [Register Read/Write](#4131-register-readwrite) |
| CAN data transceiving fails | CAN bitrate inconsistent with the peer | 1. Set the can0 bitrate/dbitrate to be consistent with the peer, for example, the demo parameters | [CAN](#43-can) |

### 4 Ethernet Access Issues

| Symptom | Possible Cause | Troubleshooting Steps | Reference Section |
|------|------|------|------|
| Device not accessible in LAN mode | PC not in the same subnet | 1. LAN mode default IP address and subnet mask: 192.168.1.100 / 255.255.255.0<br>2. Configure the PC in the same subnet | [Scenario 4: Configuring the Ethernet Interface](#scenario-4-configuring-the-ethernet-interface) |

## Appendix B FAQ

### Question 1: Can the DEBUG port and the USB port be used simultaneously?

1. No. The DEBUG port and the USB port are mutually exclusive because they share the same host controller. When the debug function is in use, the USB port works as a device; when the USB port is in use, for example for external USB drives or mice, the USB port works as a host.
2. In addition, USB ADB may cause the cellular network to be unavailable, because the cellular modem and the USB port share the same USB host controller. Network ADB is recommended. See [Scenario 1: Enabling Network ADB](#scenario-1-enabling-network-adb).

### Question 2: What are the differences between hardware versions MB V1.3 and MB V1.4 in the multi-function interface pinout?

1. MB V1.4: PIN13 is RS485_B / RS232_TX, and PIN15 is CAN1-H.
2. MB V1.3: PIN13 is RS485B, and PIN15 is RS232_TX.

See [1.3 Multi-function Interface](#13-multi-function-interface).

### Question 3: Why is network ADB recommended over USB ADB?

1. USB ADB may cause the cellular network and the USB port to be unavailable, as the cellular modem and the USB port share the same USB host controller.
2. Network ADB avoids this problem. See [Scenario 1: Enabling Network ADB](#scenario-1-enabling-network-adb).

### Question 4: Which firmware versions support automatic execution of /sdcard/setup.sh?

1. Only versions released after February 5, 2026 support automatically executing /sdcard/setup.sh. See [4.14 Startup Script](#414-startup-script).

### Question 5: How many AHD cameras can be previewed simultaneously?

1. The MDT600 supports connecting up to 4 AHD cameras simultaneously.
2. The system camera only displays the feed from the first camera. For simultaneous preview of multiple cameras, use the provided app_test_locamera app. See [4.2 Camera](#42-camera).

### Question 6: What are the key mappings of the F3 and F4 buttons?

1. F3 is mapped to KEY_F12, and the Android framework broadcasts android.intent.action.ENG_MODE_SWITCH, carrying key (state) and value (int, 1/0).
2. F4 is mapped to KEY_POWER.

See [4.12 Buttons](#412-buttons).

