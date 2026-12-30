# EC3320 Quick Start Guide

> **Applicable firmware:** Linux 5.10 + Ubuntu 22.04

---

## Part One: Quick Installation (Visual Step-by-Step)

> **What you need to do first:** Unbox → Mount the device → Connect power and Ethernet → (If using cellular) **Power off** to install the SIM card and attach the antennas → Power on → Set the PC to the same subnet → Log in via HDMI or SSH.  
> **Then:** Go to **Part Two** below for the packing list, LED meanings, wall mounting, and interface pinouts.

---

### Prerequisites (Before Wiring and Power-On)

| Item | Requirement |
|------|-------------|
| Power | **9–36 V DC** through the DC power input. **PWR solid red** means the device is powered on. |
| SIM card | **Power off** before installing or removing it. **Hot swapping is not supported.** |
| Antennas | Attach each antenna to the connector with the matching **label** on the enclosure, and tighten it. The standard quantity varies by model (see the ordering information in the datasheet). |
| USB storage | Before disconnecting it, run **sync** and leave the `/media/*` directory. |
| Grounding | Connect a green-yellow grounding wire (**16 AWG**) to the grounding screw. |

---

### Step 1: Check the Panels and Interfaces

After unboxing, compare the device with the panel layouts below.

The front panel has the **PWR / STATUS / USER / 4G/5G** LEDs, **Ethernet ports**, **4 serial ports**, a **CAN port**, **digital inputs and outputs**, **USB ports**, **HDMI ports**, and the **DC power input**. The right panel has the **antenna connectors**, **SIM card slot**, **grounding screw**, **RESET pinhole button**, and **ON/OFF button**.

<p align="center"><img src="./img/bXu8tvlaMDuH9WMP/1748507699769-785eb2d0-1feb-44c0-bd75-562c508da61d-074966.webp" alt="Front panel" width="70%"></p>

<p align="center"><img src="./img/bXu8tvlaMDuH9WMP/1748507707558-d9198bdf-19d1-4aaa-bd43-b86012f8bc75-106615.webp" alt="Right panel" width="70%"></p>

> For interface pinouts, see §2.5. For LED meanings, see §2.3.

---

### Step 2: Mount the Device on a DIN Rail or in a Cabinet

Hook the upper clips of the DIN rail mounting plate onto the top of the rail, and then slowly push the device forward until the bottom snaps into place.

<p align="center"><img src="./img/bXu8tvlaMDuH9WMP/1726621639249-b3ac993d-897c-4a80-8cd1-e2ad2f524001-139958.webp" alt="DIN rail mounting" width="100%"></p>

> For wall mounting, see §2.4.2.

---

### Step 3: Connect Power and Ethernet

Connect the DC power cable to the DC power input on the front panel, and then connect the Ethernet cable to the **ETH1** or **ETH2** port.

<p align="center"><img src="./img/bXu8tvlaMDuH9WMP/1748510018454-9f0a14fc-4a3f-4348-a8a3-548619a3b76f-153758.webp" alt="DC power input" width="70%"></p>

<p align="center"><img src="./img/bXu8tvlaMDuH9WMP/1748507720864-2a1b0709-f19c-4bba-8002-99417c573404-538810.webp" alt="Ethernet ports" width="70%"></p>

> For power specifications, see §2.6. For Ethernet LED behavior, see §2.5.1. For serial port pinouts, see §2.5.2.

---

### Step 4: (If Using Cellular) Power Off, Install the SIM Card, and Attach the Antennas

**Make sure the device is powered off.** Push the SIM ejector pin from the accessory box into the small hole next to the SIM card slot, and take out the tray. Place the Nano SIM card in the tray and push the tray back into the slot. Tighten the cellular, Wi-Fi, and GNSS antennas onto the matching connectors according to the labels on the enclosure.

<p align="center"><img src="./img/bXu8tvlaMDuH9WMP/1748510199214-968c752a-5f46-47ac-9118-80f571458b34-740868.webp" alt="SIM card slot" width="70%"></p>

<p align="center"><img src="./img/bXu8tvlaMDuH9WMP/1748569482979-24f59256-7085-4078-acc2-e6255ffdd8a8-760763.webp" alt="Antenna connectors" width="70%"></p>

> For the antenna labels and SIM card installation details, see §2.5.6.

---

### Step 5: Power On and Confirm That the Device Is Ready

After connecting power, check the LEDs on the front panel:

- **PWR solid red** → The device is powered on.
- **STATUS flashing green at about 1 Hz** → The system is running normally.
- **4G/5G solid green** → The cellular network is connected (if used).

<p align="center"><img src="./img/bXu8tvlaMDuH9WMP/1748508489416-b15b5a18-a3c6-4d33-9cf3-02b1523affe6-322761.webp" alt="LED indicators" width="70%"></p>

> For all LED meanings and flashing frequencies, see §2.3.

---

### Step 6: Log In from a PC (HDMI or SSH)

**Method 1: Local login via HDMI**

Connect the device to a monitor through **HDMI1** or **HDMI2**, and connect a keyboard and mouse to the USB 3.0 Host ports. Power on the device and wait for it to start. Find the default system username and password on the nameplate on the bottom of the device.

On the login screen, select the account shown as **System User** on the nameplate, enter the password, and log in.

<p align="center"><img src="./img/bXu8tvlaMDuH9WMP/1725868838155-cbb2837b-e079-4c9f-ab8f-f82201f955d4-891604.webp" alt="Nameplate with the system username and password" width="70%"></p>

<p align="center"><img src="./img/bXu8tvlaMDuH9WMP/1725342890143-ea95a961-841d-44fa-bedb-e79334972a9c-454757.webp" alt="Login screen" width="100%"></p>

<p align="center"><img src="./img/bXu8tvlaMDuH9WMP/1725869733689-f5dfd94f-ce8c-4f42-a6df-7e7ec32b8a98-680700.webp" alt="Desktop after login" width="100%"></p>

**Method 2: Remote login via SSH**

Make sure the device can be reached over the network. Find the default Ethernet address on the nameplate on the bottom of the device, and set the PC to the same subnet.

Open an SSH client (MobaXterm is used as an example), enter the device address, and connect.

<p align="center"><img src="./img/bXu8tvlaMDuH9WMP/1725869872365-80e4f591-735e-4a8c-9855-ce5ea9868975-445078.webp" alt="Nameplate with the default Ethernet address" width="70%"></p>

<p align="center"><img src="./img/bXu8tvlaMDuH9WMP/1725345810237-fa8e7147-66de-4bfc-bebf-84577e99c6a9-174470.webp" alt="SSH client" width="70%"></p>

Enter the default username and password when prompted.

<p align="center"><img src="./img/bXu8tvlaMDuH9WMP/1725427512036-06b2508d-df93-4bca-aed0-c6d9c4e46625-229025.webp" alt="SSH login" width="70%"></p>

<p align="center"><img src="./img/bXu8tvlaMDuH9WMP/1725427636737-fd46dbfe-deb4-4aa2-a589-81165abdccba-720974.webp" alt="SSH login successful" width="70%"></p>

> For details about the first login and factory reset, see §2.7.

---

### Installation Checklist

- ☐ The device is mounted (DIN rail or wall).
- ☐ Power and Ethernet are connected. If cellular is used, the SIM card and antennas are in place.
- ☐ **PWR is solid red** and **STATUS is flashing green**.
- ☐ Login via HDMI or SSH works.

If you cannot log in or the LEDs do not behave as described, check the wiring and the power supply. For factory reset, see §2.7.

---

## Part Two: Detailed Information

### 2.1 Packing List

**Standard Accessories**

| No. | Name | Qty | Unit | Remarks |
| :---: | --- | :---: | :---: | --- |
| 1 | EC3320 host | 1 | pc | — |
| 2 | Ethernet cable | 1 | pc | — |
| 3 | Wi-Fi antenna | 2 | pcs | — |
| 4 | Cellular antenna | 2 or 4 | pcs | EC3320-NRQ3: 4; EC3320-FQ09: 2; EC3320-EN00: none |
| 5 | GNSS antenna | 1 | pc | — |
| 6 | DIN rail mounting accessories | 1 | pc | — |
| 7 | SIM ejector pin | 1 | pc | — |
| 8 | Warranty card | 1 | pc | — |

**Optional Accessories**

| No. | Name | Remarks |
| :---: | --- | --- |
| 1 | Power adapter | With a regional AC power cord |
| 2 | Wall-mount kit | Sold separately |

> For the antennas supported by each model, see the ordering information in the *EC3320 Datasheet*.

---

### 2.2 Product Structure

#### 2.2.1 Front Panel

<p align="center"><img src="./img/bXu8tvlaMDuH9WMP/1748507699769-785eb2d0-1feb-44c0-bd75-562c508da61d-074966.webp" alt="Front panel" width="70%"></p>

The front panel has the PWR / STATUS / USER / 4G/5G LEDs, the DC power input, 2 Ethernet interfaces (ETH2 has two switch ports), 4 serial ports, 1 CAN port, 4 digital inputs, 4 digital outputs, 4 USB 3.0 Host Type-A ports, 1 USB 3.0 OTG Type-C port, and 2 HDMI ports.

#### 2.2.2 Right Panel

<p align="center"><img src="./img/bXu8tvlaMDuH9WMP/1748507707558-d9198bdf-19d1-4aaa-bd43-b86012f8bc75-106615.webp" alt="Right panel" width="70%"></p>

The right panel has the SIM card slot, system grounding screw, RESET pinhole button, ON/OFF button, speaker terminal, microphone port, and 7 antenna connectors.

#### 2.2.3 Other Interfaces

**USB 3.0 OTG Type-C**

<p align="center"><img src="./img/bXu8tvlaMDuH9WMP/1748509397824-b7524038-7674-4854-9a54-001894e674ce-687886.webp" alt="USB 3.0 OTG Type-C port" width="70%"></p>

The EC3320 has 1 USB 3.0 OTG Type-C port.

**Microphone Port**

<p align="center"><img src="./img/bXu8tvlaMDuH9WMP/1748576777503-e1349062-ca11-4f9c-b377-7e9fbd9ff4ed-617409.webp" alt="Microphone port" width="70%"></p>

The device has 1 microphone port for standard 3.5 mm audio input.

**Speaker Terminal**

<p align="center"><img src="./img/bXu8tvlaMDuH9WMP/1748576839518-0e3dfd09-b6b6-47aa-834d-d892ec426133-965104.webp" alt="Speaker terminal" width="70%"></p>

The device has 1 speaker output terminal (**SPK**) that supports **2 × 8 Ω / 5 W**.

**HDMI Ports**

<p align="center"><img src="./img/bXu8tvlaMDuH9WMP/1748576598188-bf18ff4f-3a31-41a8-bf46-8bc15c363408-834336.webp" alt="HDMI ports" width="70%"></p>

The device has 2 HDMI ports for external displays, with a maximum resolution of **4096 × 2304 @ 60 Hz** (4K @ 60 Hz).

**Grounding Screw**

<p align="center"><img src="./img/bXu8tvlaMDuH9WMP/1748577210024-5037d049-d939-4e80-9faa-41a805eb1299-927476.webp" alt="Grounding screw" width="70%"></p>

The device has 1 system grounding screw. Connect a green-yellow grounding wire (**16 AWG**) to it.

**Expansion Slots**

The EC3320 has the following internal expansion slots:

- 1 × M.2 M-KEY 2242/2280 (Hailo-8 AI module or NVMe SSD)
- 1 × M.2 B-KEY 2242 (SATA 3.0 SSD)

> **Note**: The M.2 B-KEY slot works in PCIe mode by default and does not detect SATA SSDs in this mode. To use a SATA SSD, open `https://<device IP>:9100` in a browser and log in to the web interface. Go to 【System】→【Basic】→"Disk Setting", select SATA, and save the setting. Then restart the device. For details, see the *EC3320 User Manual*.

---

### 2.3 LEDs and Buttons

#### 2.3.1 Status LEDs

<p align="center"><img src="./img/bXu8tvlaMDuH9WMP/1748508489416-b15b5a18-a3c6-4d33-9cf3-02b1523affe6-322761.webp" alt="LED indicators" width="70%"></p>

| Label | Name | Description |
| --- | --- | --- |
| PWR | Power LED | Red. On: the device is powered on. Off: the device is powered off. |
| STATUS | System status LED | Green. Flashing slowly at about **1 Hz**: the system is running normally. Off: the system is not running. |
| USER | User-programmable LED | Green. Controlled by user applications. |
| 4G/5G | Cellular connection LED | Green. Solid on: the cellular network is connected. Flashing: the cellular network is not connected. |

> **Flashing frequencies**: "Solid on" or "off" means the state lasts for at least about 3 s. Slow flashing is about 1 Hz, and fast flashing is about 5 Hz.

#### 2.3.2 Cellular LED

The **4G/5G** LED shows only the connection status of the cellular network. It does not show the signal strength.

| LED state | Meaning |
| --- | --- |
| Solid on | The cellular network is connected |
| Flashing | The cellular network is not connected |

#### 2.3.3 RESET and ON/OFF Buttons

**RESET Pinhole Button**

<p align="center"><img src="./img/bXu8tvlaMDuH9WMP/1748577082636-22f0a14a-9f8d-47e2-94cf-f4dc6cc0de9a-229506.webp" alt="RESET pinhole button" width="70%"></p>

The RESET button on the right panel (see §2.2.2) restores the factory settings. For the detailed steps, see §2.7.

**ON/OFF Button**

<p align="center"><img src="./img/bXu8tvlaMDuH9WMP/1748577162795-a0d87de5-ba59-416e-99be-9f9e55cd060f-009092.webp" alt="ON/OFF button" width="70%"></p>

- While the system is running, **press** the ON/OFF button briefly. The system asks whether to shut down. Confirm on the monitor to shut down. If no selection is made within 60 seconds, the system is forced to shut down.
- While the system is running, **press and hold** the ON/OFF button for more than 6 seconds to force a shutdown.
- While the system is off, **press** the ON/OFF button briefly to start it.

---

### 2.4 Mechanical Installation

#### 2.4.1 DIN Rail Mounting

The DIN rail mounting plate is attached to the bottom panel of the EC3320.

1. Hook the upper clips of the mounting plate onto the top edge of the DIN rail.
2. Slowly push the device toward the DIN rail until the bottom of the plate snaps into place.

<p align="center"><img src="./img/bXu8tvlaMDuH9WMP/1726621639249-b3ac993d-897c-4a80-8cd1-e2ad2f524001-139958.webp" alt="DIN rail mounting" width="100%"></p>

#### 2.4.2 Wall Mounting

The EC3320 can be mounted with a wall-mount kit, which is sold separately.

1. Fix the wall-mount kit to the bottom panel of the EC3320 with screws.
2. Fix the EC3320 to the wall or cabinet with screws.

<p align="center"><img src="./img/bXu8tvlaMDuH9WMP/1726621663940-2cb8fbf6-0d4f-49d9-97a0-084cfdea0066-021763.webp" alt="Wall mounting" width="100%"></p>

---

### 2.5 Connections and Cabling

#### 2.5.1 Ethernet

The EC3320 has 2 Ethernet interfaces. ETH1 is an independent interface, and ETH2 has two switch ports.

<p align="center"><img src="./img/bXu8tvlaMDuH9WMP/1748507720864-2a1b0709-f19c-4bba-8002-99417c573404-538810.webp" alt="Ethernet ports" width="70%"></p>

There are 2 LEDs above each Ethernet port.

**Green LED (speed)**

| State | Meaning |
| --- | --- |
| Off | Not connected, or connected at 10 Mbps or 100 Mbps |
| On | Connected at 1000 Mbps |

**Orange LED (activity)**

| State | Meaning |
| --- | --- |
| Off | Not connected, or no data activity |
| Blinking | Data activity on the port |

---

#### 2.5.2 Power and Serial Ports

**DC Power Input**

<p align="center"><img src="./img/bXu8tvlaMDuH9WMP/1748510018454-9f0a14fc-4a3f-4348-a8a3-548619a3b76f-153758.webp" alt="DC power input" width="70%"></p>

The EC3320 supports an input voltage of **9 V DC to 36 V DC**.

**Serial Ports**

The EC3320 has 4 serial ports. COM1 and COM2 are RS-232, and COM3 and COM4 are RS-485.

<p align="center"><img src="./img/bXu8tvlaMDuH9WMP/1748508323239-172cce60-30fd-475e-8d86-c3aafcf13267-789793.webp" alt="Serial port terminals" width="70%"></p>

|  | RS-232 | RS-485 |
| :---: | :---: | :---: |
| COM1 | RX1<br/>TX1<br/>GND |  |
| COM2 | RX2<br/>TX2<br/>GND |  |
| COM3 |  | B1<br/>A1<br/>GND |
| COM4 |  | B2<br/>A2<br/>GND |

---

#### 2.5.3 CAN Bus

The EC3320 has 1 CAN bus port that supports **CAN 2.0A/B** at up to **1 Mbps**.

<p align="center"><img src="./img/bXu8tvlaMDuH9WMP/1748508568723-ac6333ce-353e-4ab4-8933-436d1318f68a-691542.webp" alt="CAN port" width="70%"></p>

---

#### 2.5.4 Digital Inputs

The EC3320 has 4 isolated digital inputs that support dry and wet contacts.

<p align="center"><img src="./img/bXu8tvlaMDuH9WMP/1748508650980-7f9501ba-4765-49f5-a6eb-36fb7752de1b-687646.webp" alt="Digital inputs" width="70%"></p>

Wiring:

<p align="center"><img src="./img/bXu8tvlaMDuH9WMP/1725948514162-21f22022-ae60-4670-b98c-911053196ecd-565058.webp" alt="Digital input wiring" width="440"></p>

| Item | Specification |
| --- | --- |
| Input channels | 4 |
| Optical isolation | 2500 V<sub>DC</sub> |
| Input voltage (dry contact) | Logic 1: open<br/>Logic 0: close to ground |
| Input voltage (wet contact) | V<sub>IH(max.)</sub> = 60 V<sub>DC</sub><br/>V<sub>IH(min.)</sub> = 5 V<sub>DC</sub><br/>V<sub>IL(max.)</sub> = 2 V<sub>DC</sub> |

---

#### 2.5.5 Digital Outputs

The EC3320 has 4 isolated digital outputs in open-drain mode.

<p align="center"><img src="./img/bXu8tvlaMDuH9WMP/1748508662154-b6bd1498-42e6-48da-a0d9-23590679a5c1-011169.webp" alt="Digital outputs" width="70%"></p>

Wiring:

<p align="center"><img src="./img/bXu8tvlaMDuH9WMP/1725948492284-586df6db-55fa-4232-ac01-37b878b920b3-796717.webp" alt="Digital output wiring" width="440"></p>

| Item | Specification |
| --- | --- |
| Output channels | 4 |
| Optical isolation | 500 V<sub>DC</sub> |
| Supply voltage | Sink 40 V<sub>DC</sub> |
| Sink current | 0.2 A max. per channel |

---

#### 2.5.6 Cellular SIM Card and Antennas

**SIM Card**

The EC3320 has 1 SIM card slot that holds 2 Nano SIM cards. Insert at least 1 working SIM card to use the cellular function. **Power off the device before installing a SIM card.**

Push the SIM ejector pin from the accessory box into the hole of the tray, and take out the tray. Place the SIM card in the tray and push the tray back into the slot.

<p align="center"><img src="./img/bXu8tvlaMDuH9WMP/1748510199214-968c752a-5f46-47ac-9118-80f571458b34-740868.webp" alt="SIM card slot" width="70%"></p>

**Antennas**

The EC3320 has 7 antenna connectors. The number of antennas supplied varies by model.

<p align="center"><img src="./img/bXu8tvlaMDuH9WMP/1748569482979-24f59256-7085-4078-acc2-e6255ffdd8a8-760763.webp" alt="Antenna connectors" width="70%"></p>

| Label | Name |
| --- | --- |
| WiFi1 | Wi-Fi antenna |
| WiFi2 | Wi-Fi antenna |
| ANT1 | 4G LTE main antenna / 5G antenna |
| ANT2 | 4G LTE diversity antenna / 5G antenna |
| ANT3 | 5G antenna |
| ANT4 | 5G antenna |
| GNSS | GNSS antenna |

> For the antennas supported by each model, see the ordering information in the *EC3320 Datasheet*.

---

#### 2.5.7 USB

The EC3320 has 4 USB 3.0 Host Type-A ports. Each port supplies up to **5 W (5 V / 1 A)**.

<p align="center"><img src="./img/bXu8tvlaMDuH9WMP/1748509386055-0501f636-ad48-4274-bb9a-ef7c01beb6c5-219343.webp" alt="USB 3.0 Host ports" width="70%"></p>

For the USB 3.0 OTG Type-C port, see §2.2.3.

> **Note**: Before disconnecting a USB mass storage device, run the **sync** command to prevent data loss, and leave the `/media/*` directory. If you stay in `/media/usb*`, the automatic unmounting fails. In that case, run `umount /media/usb*` to unmount the device manually.

---

### 2.6 Power and Environmental Specifications (Quick Reference)

| Item | Specification |
| --- | --- |
| Input voltage | 9–36 V DC |
| Idle power | 5 W |
| Full-load power | 30 W |
| Operating temperature | -20 to 60 °C |
| Storage temperature | -40 to 85 °C |
| Operating humidity | 95% @ 40 °C (non-condensing) |

---

### 2.7 First Login and Factory Reset

#### 2.7.1 Local Login via HDMI

Connect the device to a monitor through HDMI1 or HDMI2, and connect a keyboard and mouse to the USB 3.0 Host ports. Power on the device and wait for it to start. Find the default system username and password on the nameplate on the bottom of the device.

<p align="center"><img src="./img/bXu8tvlaMDuH9WMP/1725868838155-cbb2837b-e079-4c9f-ab8f-f82201f955d4-891604.webp" alt="Nameplate with the system username and password" width="70%"></p>

On the login screen, select the account shown as **System User** on the nameplate, enter the password, and log in.

<p align="center"><img src="./img/bXu8tvlaMDuH9WMP/1725342890143-ea95a961-841d-44fa-bedb-e79334972a9c-454757.webp" alt="Login screen" width="100%"></p>

<p align="center"><img src="./img/bXu8tvlaMDuH9WMP/1725869733689-f5dfd94f-ce8c-4f42-a6df-7e7ec32b8a98-680700.webp" alt="Desktop after login" width="100%"></p>

#### 2.7.2 Remote Login via SSH

Make sure the device can be reached over the network. Find the default Ethernet address on the nameplate on the bottom of the device, and set the PC to the same subnet.

<p align="center"><img src="./img/bXu8tvlaMDuH9WMP/1725869872365-80e4f591-735e-4a8c-9855-ce5ea9868975-445078.webp" alt="Nameplate with the default Ethernet address" width="70%"></p>

Open an SSH client (MobaXterm is used as an example), enter the device address, and connect.

<p align="center"><img src="./img/bXu8tvlaMDuH9WMP/1725345810237-fa8e7147-66de-4bfc-bebf-84577e99c6a9-174470.webp" alt="SSH client" width="70%"></p>

Enter the default username and password when prompted.

<p align="center"><img src="./img/bXu8tvlaMDuH9WMP/1725427512036-06b2508d-df93-4bca-aed0-c6d9c4e46625-229025.webp" alt="SSH login" width="70%"></p>

<p align="center"><img src="./img/bXu8tvlaMDuH9WMP/1725427636737-fd46dbfe-deb4-4aa2-a589-81165abdccba-720974.webp" alt="SSH login successful" width="70%"></p>

#### 2.7.3 Factory Reset

> **Warning**: A factory reset erases all user data on the device, including user files, software that you installed, Docker images and containers, and all network and system settings. The data cannot be recovered. Back up important data first.

The RESET pinhole button is on the right panel (see §2.2.2).

1. **While the system is running**: Press and hold RESET for about 10 seconds until the STATUS LED changes from flashing to solid on, and then release it within 10 seconds. The device restores the factory settings. If the button is held for more than about 20 seconds in total, the reset is not performed.
2. **At power-on**: Press and hold RESET before powering on the device. Power on the device and keep holding the button for about 5 seconds until the STATUS LED turns solid on, and then release it within 5 seconds. The device restores the factory settings. If the button is held longer, the reset is not performed. If the LED has not turned solid on after about 10 seconds, the installed firmware does not support this method. In that case, start the system and use method 1.

---

### 2.8 Related Documents

| Need | Where to find it |
|------|------------------|
| Product introduction, configuration, and troubleshooting | *EC3320 User Manual* |
| Ordering information, antennas, and technical specifications | *EC3320 Datasheet* |
| Software downloads and announcements | [InHand website](https://www.inhand.com) |

---

### 2.9 Legal Information

**Copyright**

© 2026 InHand Networks. All rights reserved.

**Trademarks**

The InHand logo is a registered trademark of InHand Networks.

All other trademarks or registered trademarks in this manual belong to their respective owners.

**Disclaimer**

InHand Networks reserves the right to change this manual without prior notice when the product changes. InHand Networks is not responsible for any direct, indirect, intentional, or unintentional damage or hidden danger caused by improper installation or use.
