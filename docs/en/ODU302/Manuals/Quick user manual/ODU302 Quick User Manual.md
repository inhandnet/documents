# 1. Package Contents

After unpacking, please check the items one by one against Table 1. If anything is missing, please contact after-sales service (see Chapter 9).

![Accessories list](img/配件清单.png)
<p align="center"><strong>Figure 1 Accessories List</strong></p>

**Table 1 Package Contents**

| No. | Item | Qty. | Remarks |
|---|---|---|---|
| 1 | ODU302 | 1 | Outdoor 4G cellular router, whole unit |
| 2 | Pole mounting rings | 1 | Pole mounting assembly |
| 3 | Universal mounting bracket | 1 | Shared by wall mounting and pole mounting |
| 4 | Waterproof connectors | 2 | Waterproof connector + waterproof connector cap, for sealing the cable against water |
| 5 | Plug installation tool | 1 | Used when installing the waterproof cover or the pole mounting rings |
| 6 | Gland claw | 1 | Waterproof connector assembly, compresses the sealing ring |
| 7 | Sealing gasket | 1 | For thread sealing |
| 8 | Waterproof connector rubber plugs | 2 | For sealing the cable against water |
| 9 | Waterproof covers | 2 | For sealing the interface compartment against water |
| 10 | Screws + pin | 4 | 4 sets of screws, 1 pin |
| 11 | Ethernet cable | 1 | 1 m Ethernet cable |

**Note**: If the PoE power supply components (PoE power supply box + power cord) and the DC power adapter are required, please purchase them separately.

---

# 2. Appearance and Interfaces

The numbers in Table 2 correspond one to one with the numbers in Figure 2. Identify the interfaces by number during installation. All interfaces are located at the bottom of the device.

![Interface diagram](img/interface.png)
<p align="center"><strong>Figure 2 Interface Diagram</strong></p>

**Table 2 Interface and Component Description**

| No. | Name | Description |
|---|---|---|
| 1 | WAN/LAN1 port | 1 × 10/100 Mbps RJ45, switchable between WAN and LAN |
| 2 | LAN2 port (PoE-powered input) | 1 × 10/100 Mbps RJ45, supports IEEE 802.3af PoE powered input |
| 3 | Reset button (RST) | Pinhole button, press it with the SIM ejector pin; press and hold for 10 seconds while powered on to restore factory settings |
| 4 | SIM card slots | 2 × Nano SIM (tray-type holder), supports dual-SIM failover |
| 5 | Power and I/O terminal | 4PIN combined terminal, DC 9~36 V input, including IO1, IO2 and GND; 2 × configurable DI or DO |


![Overall appearance](img/ODU302-Front02.png)
<p align="center"><strong>Figure 3 Overall Appearance (Front)</strong></p>

The device measures 164 mm × 50 mm × 129.7 mm, weighs approximately 500 g, and has an ingress protection rating of IP65. It has 2 built-in 4G antennas and 1 Wi-Fi antenna, so no external antennas are required.

---

# 3. Indicator Status Description

The indicators are located at the lower front of the device (see Figure 3). After power-up, refer to Table 3 to determine the device status.

**Table 3 Indicator Status Description**

| LED Indicator | Status | Meaning |
| --- | --- | --- |
| System | Off | Powered off |
| | Steady red | System powered on |
| | Flashing red | System error |
| | Steady green | System operating normally |
| | Flashing blue | System upgrading |
| Wi-Fi | Off | Wi-Fi not enabled |
| | Flashing green | Wi-Fi driver loading |
| | Steady green | AP working normally |
| Cellular | Off | Cellular not enabled |
| | Flashing red | Dialing in progress |
| | Steady green | Signal value ≥20 |
| | Steady blue | Signal value 10~19 |
| | Steady red | Signal value 0~9 |
| Ethernet port | Off | Ethernet disconnected |
| | Steady red | Only the WAN port is connected |
| | Steady green | Only the LAN port is connected |
| | Steady blue | Both the LAN and WAN ports are connected |

---

# 4. Pre-Installation Preparation

## 4.1 Tool List

Please prepare all the tools in Table 4 before starting work.

**Table 4 Tool List**

| No. | Tool | Purpose |
|---|---|---|
| 1 | Ethernet cable | Connects the upstream network and the debugging terminal; prepare a separate one if it exceeds the 1 m cable supplied in the package |
| 2 | Phillips screwdriver | For installing the universal mounting bracket and expansion bolts |
| 3 | Power drill and drill bits | For drilling expansion bolt holes during wall mounting |
| 4 | Wrench | For tightening expansion bolts and hose clamps |
| 5 | Spirit level | For confirming that the device is installed level |
| 6 | SIM card | Nano-SIM, with data service enabled |
| 7 | Power supply | IEEE 802.3af PoE power supply or DC 9~36 V DC power supply |

## 4.2 Environmental Requirements

1. Please confirm the power supply condition: IEEE 802.3af PoE powered input, or DC 9~36 V terminal power supply.
2. The Ethernet cable supplied in the package is 1 m long; if it exceeds 1 m, please prepare another Ethernet cable separately.
3. Please install and operate the device in an environment with an operating temperature of −40 ℃ ~ +70 ℃ and relative humidity of 5% ~ 95% (non-condensing).
4. Please confirm that the ingress protection rating of the installation location meets IP65, and keep the unused interfaces' waterproof covers closed when no wiring is in progress.
5. Please confirm that the mounting surface can bear the load: the device weighs approximately 500 g.
6. Please confirm that the pole diameter is within the range of Ø0 mm ~ Ø100 mm (for pole mounting).
7. Please confirm that the wall for wall mounting is solid and flat; installation on hollow or soft walls is strictly prohibited (for wall mounting).
8. Please confirm that there is 4G cellular network coverage at the installation site.

## 4.3 Safety Notices

**WARNING**: The device supports dual power supply via PoE and DC. Do not plug or unplug the Ethernet cable and power terminal while energized, to avoid electric shock or port damage.

**WARNING**: The DC power input range is 9~36 V. Do not supply power outside this range; the terminal features over-current and reverse-connection protection. Please wire according to the polarity printed on the silkscreen (IO1, IO2, GND).

**CAUTION**: Before touching the device, first touch a grounded metal object to release static electricity, or wear an anti-static wrist strap, to prevent damage to the circuit from electrostatic discharge (ESD).

**CAUTION**: Power off before replacing or plugging/unplugging the SIM card, so as to avoid data loss or device damage.

**CAUTION**: When the WAN/LAN1 and LAN2 ports are not in use, please keep the waterproof covers tightened to prevent water ingress and device damage.

---

# 5. Hardware Installation Steps

## 5.1 Unpacking and Inspection

1. Open the packaging box and take out all items.
2. Check the items one by one against Table 1, and confirm that all 11 items are complete and undamaged.
3. Inspect the appearance of the device, and confirm that the enclosure has no cracks and the interfaces are not deformed.
4. If the items do not match, stop the installation and contact after-sales service (see Chapter 9).

## 5.2 SIM Card Installation

Before installation and deployment, please insert a valid SIM card.

1. Confirm that the device is in a powered-off state.
2. Take the supplied SIM ejector pin and push out the SIM card tray.
3. Place the Nano-SIM card into the card tray in the direction marked on the card slot, and push it in until it locks.
4. When using SIM card 2, you need to enable the dual-SIM function in the advanced settings of the 【Network >> Cellular】 page on the Web interface.

**CAUTION**: The SIM card must have data service enabled and must not be suspended.

## 5.3 Cable Connection

**WARNING**: Before connecting the Ethernet cable, please confirm that the PoE power supply box or DC power supply is not yet energized. Hot-plugging is strictly prohibited.

**CAUTION**: If the waterproof connector and waterproof cover are not tightened, water will ingress. All threaded joints must be fully tightened to maintain the IP65 ingress protection rating.

1. Thread the waterproof connector parts onto the Ethernet cable in the following order: waterproof connector cap → waterproof connector rubber plug (gripping the Ethernet cable) → waterproof connector.

![Waterproof connector installation steps](img/防水接头安装-1.jpg)
<p align="center"><strong>Figure 4 Order for Threading the Waterproof Connector Parts</strong></p>

2. Insert the Ethernet cable connector into the WAN/LAN1 port of the device, and listen for a "click" to confirm that it is fully seated.
3. Screw the waterproof connector onto the thread at the bottom of the device and tighten it fully.

![Waterproof connector mating](img/防水接头安装-2.jpg)
<p align="center"><strong>Figure 5 Waterproof Connector Mating with the Device Thread</strong></p>

If no upstream network or terminal device needs to be connected, the above steps may be skipped.

4. Thread the waterproof connector parts onto the Ethernet cable in the following order: gland claw → waterproof connector rubber plug (gripping the Ethernet cable).
5. Insert the Ethernet cable connector into the LAN2 port of the device, and listen for a "click" to confirm that it is fully seated. Screw the connector onto the thread at the bottom of the device and tighten it.

![Waterproof connector tightening](img/防水接头安装-3.jpg)
<p align="center"><strong>Figure 6 LAN2 Port Diagram</strong></p>

6. Connect the other end of the Ethernet cable at the LAN2 port to the PoE port of the PoE power supply box; when DC power is used, connect the DC 9~36 V power supply to the 4PIN terminal according to the silkscreen.

7. Install the outdoor waterproof cover on the unused interface and screw it tight; the plug installation tool can be used to tighten it.

![Waterproof cover installation](<img/Waterproof covers.png>)
<p align="center"><strong>Figure 7 Waterproof Cover Installation</strong></p>

## 5.4 Mounting and Securing

Select one of 5.4.1, 5.4.2 or 5.4.3 according to the on-site mounting method; only one section needs to be performed.

### 5.4.1 Pole Mounting

**CAUTION**: Before installation, please confirm that the pole diameter is within the range of Ø0 mm ~ Ø100 mm.

1. Thread the hose clamp through the mounting bracket, wrap it around the pole and tighten it.
2. Clip the universal mounting bracket onto the fitting at the LAN2 port at the bottom of the device and lock it.
3. Use a spirit level to check that the device is level; if there is any deviation, loosen the hose clamp, adjust it and tighten it again.
4. Adjust the orientation of the device so that the interfaces face downwards, reducing rainwater accumulation.

![Pole mounting](img/pole-mount.png)
<p align="center"><strong>Figure 8 Pole Mounting</strong></p>

### 5.4.2 Wall Mounting

**WARNING**: Before drilling, please confirm that there are no power lines, gas pipes or water pipes inside the wall. If the location of the lines is unknown, stop the work and contact a professional.

1. Place the universal mounting bracket against the wall and mark the drilling positions.
2. Drill holes at the marked positions.
3. Hammer in the expansion bolts and secure the bracket firmly.
4. Clip the universal mounting bracket onto the fitting at the LAN2 port at the bottom of the device and lock it.
5. Use a spirit level to check that the device is level; if there is any deviation, adjust it and tighten it again.

![Wall mounting](img/wall-mount.png)
<p align="center"><strong>Figure 9 Wall Mounting</strong></p>

### 5.4.3 Top Mounting (cabinet top mounting)

1. Drill an M30 standard through-hole on the cabinet mounting backplate to fit the threaded fitting at the bottom of the device.
2. Insert the threaded bottom end of the device through the backplate from the outer side into the cabinet interior.
3. Screw on the nut and tighten it fully to secure the device firmly to the backplate.
4. Route the Ethernet cable into the cabinet through the waterproof connector, and compress the sealing ring to prevent water ingress.

**CAUTION**: The cabinet backplate must have sufficient structural rigidity; reinforcing ribs should be added for thin sheet metal. The sealing gasket at the threaded joint must not be removed.

![Top mounting](img/Top-mount.png)
<p align="center"><strong>Figure 10 Top Mounting</strong></p>

## 5.5 Power-Up

**WARNING**: Please confirm that the rating of the power socket meets the requirements and that the socket is properly grounded.

1. Confirm that both ends of the PoE power supply box power cord or DC power cord are fully plugged in.
2. Turn on the power.
3. Observe the indicator panel and confirm that the system indicator lights up.
4. Wait 60 seconds, observe the status of each indicator, and refer to Table 3 for judgment.
5. If the system indicator does not light up, please check the connections at both ends of the power cord, the voltage polarity of the DC power supply, and the power supply of the socket.

---

# 6. First-Time Internet Configuration

## 6.1 Preparation Before Configuration

1. Use an Ethernet cable to connect the computer to the LAN2 port of the device.
2. Set the computer's IP address to obtain automatically (recommended), or set it to a static address in the 192.168.2.2 ~ 192.168.2.254 range (gateway 192.168.2.1, subnet mask 255.255.255.0).
3. Turn off the browser's proxy server settings.
4. Open the browser on the computer and enter the management address `http://192.168.2.1`.
5. Enter the account and password on the login page: the default username and password are on the device nameplate.

![login page](<img/login page.png>)
<p align="center"><strong>Figure 11 ODU302 Login Page</strong></p>

**CAUTION**: For security reasons, it is recommended to change the default login password after the first login and keep it safe.

## 6.2 Cellular Internet Access (4G, Recommended)

**Procedures**

1. Confirm that the SIM card has been inserted as in 5.2 and that power-up is complete.
2. Access `http://192.168.2.1` in the browser and log in.
3. Go to the 【Network >> Cellular】 page; dial-up is enabled by default on the device; check the dial-up parameters such as APN as needed.
4. Click 【Apply】 and wait for the device to access the network.
5. Go to the 【Status >> Network Connection】 page and confirm that the dial-up interface shows "Connected" and that an IP address has been assigned.
6. Refer to Table 3 to confirm that the signal indicator is steady green/blue.

**Verification Method**

1. On the 【Tools >> Ping Test】 page, test the connectivity of an external address (such as `8.8.8.8`).
2. Enter `ping 223.5.5.5` at the command line of the computer, and receive 4 replies with a packet loss rate of 0%.
3. Open the browser and access `http://www.baidu.com`; the page is displayed normally.
4. If all 3 items above are satisfied, the configuration is successful; if any one is not satisfied, please troubleshoot according to Chapter 7.

**CAUTION**: If an IoT SIM card is used, please confirm whether the address you are accessing is on the whitelist of the IoT SIM card.

## 6.3 Wired Internet Access (WAN)

**Procedures**

1. Use an Ethernet cable to connect the upstream network to the WAN/LAN1 port.
2. Access `http://192.168.2.1` in the browser and log in.
3. Go to the 【Network >> WAN/LAN Switch】 page and set the WAN/LAN1 port to WAN mode (the factory default is LAN mode).
4. Select the address acquisition method: Dynamic DHCP (recommended), Static IP or PPPoE dial-up, and fill in the corresponding parameters.
5. Click 【Apply】 and wait 30 seconds.
6. Refer to Table 3 to confirm that the Ethernet port indicator status is normal.

**Verification Method**

Same as the verification method in 6.2.

## 6.4 Device Manager Cloud Platform Access

1. Ensure the device has successfully accessed the Internet. Click **Service >> Device Remote Management Platform** in the navigation menu to set up access to the DM Cloud Platform.Server address: the address of the Device Manager. The addresses developed by InHand are as follows:
    - Device Manager: iot.inhandnetworks.com
    - InConnect: ics.inhandnetworks.com

2. Register or log in to the DM Cloud Platform account. Access the registration/login page via the link: [https://iot.inhandnetworks.com](https://iot.inhandnetworks.com).

3. Log in to the DM platform and click **Gateway >> Create** to add the device. Name the device and fill in the serial number to add the device to the cloud platform.

![Add Device](img/Add-Device.png)
<p align="center"><strong>Figure 12 Add Device to Platform</strong></p>

4. After adding the device and successfully connecting it to the platform, select the corresponding device from the **Gateways** list, then click **Web management** under **Action** to remotely access the device configuration page.

**Verification Method**:

1. On the **Status >> Device Manager** page, check whether the connection status between the router and the Device Manager is normal.
2. On the DM Cloud Platform, confirm that the device is online and data is being reported.

## 6.5 Restoring Factory Settings

1. Power on the device.
2. Take the supplied SIM ejector pin and insert it into the reset button hole.
3. Press and hold the reset button for 10 seconds, and release it after the system indicator turns steady blue.
4. Wait for the device to restart automatically; this takes about 60 seconds.
5. Access `http://192.168.2.1` again and confirm that the login page has returned to its default state.
6. Log in again with the default account and password on the nameplate, and configure the Internet access again as in 6.2 or 6.3.

**CAUTION**: Restoring factory settings clears all configured content, including Internet access parameters and customized settings. Before performing this operation, please confirm that you can provide the default password on the nameplate.

---

# 7. Quick Troubleshooting

**Table 5 Quick Troubleshooting Table**

| No. | Symptom | Possible Cause | Remedy |
|---|---|---|---|
| 1 | System indicator does not light up | Power not turned on; DC voltage outside 9~36 V or reversed polarity; PoE power supply box failure | Check the connections at both ends of the power cord; use a multimeter to confirm the voltage and polarity; replace the PoE power supply box and retry; if it still does not light up, contact after-sales service |
| 2 | Signal indicator flashes red and then there is no Internet access | SIM card not fully inserted; incorrect APN parameters; SIM card suspended due to arrears; weak signal | Re-plug the SIM card until it locks; check and modify the APN parameters; contact the carrier to confirm the card status; adjust the device position to improve the signal |
| 3 | Signal indicator is steady red | Signal value 0~9, weak signal | Adjust the installation position or orientation to avoid obstructions; confirm that there is 4G coverage at the installation site |
| 4 | Ethernet port indicator does not light up | Ethernet cable not fully inserted; damaged Ethernet cable; device at the other end not powered on | Re-plug the Ethernet cable until a "click"; replace the Ethernet cable; check the power supply of the device at the other end |
| 5 | Ethernet port indicator is steady but there is no Internet access | WAN/LAN1 is still in LAN mode; incorrect WAN parameter configuration | Switch to WAN mode as in step 3 of 6.3; check the DHCP/Static IP/PPPoE parameters |
| 6 | The computer cannot obtain an IP address | Ethernet cable connected to the wrong port; device has not finished starting | Move the Ethernet cable to the LAN2 port; wait 60 seconds and obtain the address again |
| 7 | Cannot access `192.168.2.1` | The computer and the device are on different subnets; the browser is using a proxy | Enter `ipconfig` at the command line to confirm the local IP; disable the browser proxy and retry; restore factory settings as in 6.4 and retry |
| 8 | SIM card not recognized | Card inserted in the wrong direction; card not pushed into place; not a Nano-SIM | Re-insert the card in the direction marked on the card slot and push it in until it locks; use a standard Nano-SIM card instead |
| 9 | Device restarts frequently | Unstable power supply; voltage out of range; SIM card failure | Check whether the supply voltage is within 9~36 V; try another power supply method to verify; check the SIM card status |
| 10 | Water marks inside the interface | Waterproof cover or waterproof connector not tightened; sealing ring missing | Disconnect the power immediately; wipe dry and reinstall the waterproof cover and waterproof connector and tighten them; if water still enters, contact after-sales service |

---

# 8. Safety and Compliance Notices

**WARNING**

1. Do not disassemble or modify this device yourself. Disassembly by non-professionals may cause electric shock and will void the warranty.
2. Do not install or use this device in an environment containing flammable or explosive gases or dust.
3. Do not expose the device directly to water; disconnect the power before cleaning, then wipe with a dry cloth.
4. The device is powered by IEEE 802.3af PoE or DC 9~36 V. Do not supply power beyond the rated range.
5. Do not carry out installation work on poles or walls during thunderstorms, and do not perform any operation on the device or cables.

**CAUTION**

1. Do not drop, strike or overload the device; the device weighs approximately 500 g, and the mounting bracket must be secured according to Chapter 5.
2. Do not block the heat-dissipation structure of the device enclosure; avoid direct sunlight and keep the device away from heat sources.
3. When the device is out of use for a long time, please disconnect the power and keep the waterproof covers closed.
4. Please dispose of the discarded device and packaging in accordance with local regulations, and do not discard them with household waste.

**Hardware Information**

| Item | Information |
|---|---|
| Model | ODU302 |
| Ingress protection rating | IP65 (dust-tight and protected against water jets) |
| Operating temperature | −40 ℃ ~ +70 ℃ |
| Storage temperature | −40 ℃ ~ +85 ℃ |
| Relative humidity | 5% ~ 95%, non-condensing |
| Dimensions | 164 mm × 50 mm × 129.7 mm |
| Weight | Approximately 500 g |
| Mechanical reliability | Shock IEC 60068-2-27; Vibration IEC 60068-2-6; Free fall IEC 60068-2-32 |


# 9. After-Sales and Technical Support Information

Email: support@inhandnetworks.com

URL: www.inhand.com