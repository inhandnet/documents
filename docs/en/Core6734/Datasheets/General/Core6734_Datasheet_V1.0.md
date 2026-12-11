<div style="width: 100%;height: 100%;background: url(images/cover.png); background-size: 100% 100%;">
  <div style="height:75%;">
    <div style="width:35%; padding: 40px 40px">
      <img src="images/logo.png" alt="logo" />
    </div>
    <div style="font-size: 26px; font-weight: bold; color:#000;text-align: center; margin-bottom: 60px;">
      High-Performance Multi-Display SoM for Edge Computing
    </div>
  </div>
  <div style="padding-left: 40px;">
    <div style="font-size: 40px; font-weight: bold; color:#000;margin-bottom: 30px;">
      Core6734 System on Module
    </div>
    <div style="text-align: center;">
      <div style="display: flex; flex-wrap: wrap; gap: 16px; ">
        <div style="width: 220px;background-color: #4CAF50; color: white; padding: 8px 8px; border-radius: 6px; font-size: 18px;">· Multi-Display</div>
        <div style="width: 220px;background-color: #4CAF50; color: white; padding: 8px 8px; border-radius: 6px; font-size: 18px;">· High Performance</div>
      </div>
      <div style="display: flex; flex-wrap: wrap; gap: 16px;margin-top:16px">
        <div style="width: 220px;background-color: #4CAF50; color: white; padding: 8px 8px; border-radius: 6px; font-size: 18px;">· CAN-FD</div>
        <div style="width: 220px;background-color: #4CAF50; color: white; padding: 8px 8px; border-radius: 6px; font-size: 18px;">· Rich Interfaces</div>
      </div>
    </div>
  </div>
</div>

<div style="page-break-after: always;"></div>

# <span style="color: green;">1. Product Overview</span>

**Core6734 is a high-performance system on module based on the TI AM6734. It provides three display outputs — LVDS, MIPI DSI, and DPI — for industrial HMI, multi-display terminals, industrial control, and edge computing gateways.**

**Features:**
- **System:** 4 × Cortex-A53 (up to 1.4 GHz) and 3 × Cortex-R5F (up to 800 MHz); 1 GB LPDDR4 / 8 GB eMMC, capacity upgradeable
- **Multi-Display:** Dual-link LVDS and 4-lane MIPI DSI up to 3840 × 1080@60; 24-bit DPI up to 1920 × 1080@60
- **Camera:** 4 × CSI-2 RX, up to 4 lanes each, up to 2.5 Gb/s per lane
- **Industrial Interfaces:** PCIe Gen3 ×1, USB 3.1 Gen1 ×1, USB 2.0 ×1, CAN-FD ×5, RS485 ×8
- **Mechanical &amp; Power:** 80 mm × 60 mm, 320-contact board-to-board connectors, 3.3 V / 4 A supply


## <span style="color: green;">Block Diagram</span>

<div style="display: flex; justify-content: center; margin: 12px 0;">
  <div style="width: 96%;">
    <img src="images/block_diagram.png" alt="Core6734 Block Diagram" style="width: 100%;" />
  </div>
</div>


<div style="page-break-after: always;"></div>


## <span style="color: green;">Typical Applications</span>

- **Industrial HMI:** Operator interface and status display
- **Multi-Display Terminals:** One module drives LVDS, MIPI DSI, and DPI at the same time
- **Industrial Control:** CAN-FD, RS485, and UART field communication
- **Edge Computing Gateway:** Local data processing, with Ethernet and PCIe access to field devices

# <span style="color: green;">2. Product Dimensions</span>

- Module size: 80 mm × 60 mm
- 2 × Amphenol BergStak 0.8 mm board-to-board connectors, 160 contacts each (2 rows × 80), 320 contacts in total

<div style="display: flex; align-items: center; justify-content: space-between; gap: 24px; margin: 16px 0;">
  <div style="width: 60%;">
    <img src="images/dimensions.png" alt="Core6734 Dimensions" style="width: 100%;" />
  </div>
  <div style="width: 35%; font-size: 12px; line-height: 1.8;">
    <div>Notes:</div>
    <div>1. All dimensions are in millimeters (mm).</div>
    <div>2. All dimensions are approximate and for <span style="font-weight: bold;">reference only</span>.</div>
    <div>3. Dimensions shown <span style="font-weight: bold;">shall not be used for production or machining</span>.</div>
    <div>4. Dimensions are subject to change without notice.</div>
  </div>
</div>


<div style="page-break-after: always;"></div>


# <span style="color: green;">3. Hardware Specifications</span>

<table style="width: 100%; table-layout: fixed;">
  <colgroup>
    <col style="width: 28%;">
    <col style="width: 72%;">
  </colgroup>
  <thead>
    <tr>
      <th style="white-space: nowrap;">Category / Parameter</th>
      <th>Specification</th>
    </tr>
  </thead>
  <tbody>
    <tr><td colspan="2"><span style="color: green;"><strong>Hardware Platform</strong></span></td></tr>
    <tr><td style="white-space: nowrap;">Processor</td><td>TI AM6734 (AMW, 18 mm × 18 mm, 594-ball)</td></tr>
    <tr><td style="white-space: nowrap;">CPU</td><td>4 × Arm Cortex-A53, up to 1.4 GHz. 1.4 GHz applies to speed grade K at VDD_CORE = 0.85 V; up to 1.25 GHz at 0.75 V</td></tr>
    <tr><td style="white-space: nowrap;">Real-Time Cores</td><td>3 × Cortex-R5F, up to 800 MHz (MCU domain ×1, MAIN domain ×1, Device Manager ×1). The Device Manager runs TI device-management firmware by default</td></tr>
    <tr><td style="white-space: nowrap;">Memory</td><td>1 GB LPDDR4, 32-bit, with inline ECC. The processor supports up to 8 GB; memory can be upgraded to 4 GB or 8 GB</td></tr>
    <tr><td style="white-space: nowrap;">Storage</td><td>8 GB eMMC 5.1, upgradeable to 32 GB</td></tr>
    <tr><td colspan="2"><span style="color: green;"><strong>Power</strong></span></td></tr>
    <tr><td style="white-space: nowrap;">Power Input</td><td>3.3 V, 4 A</td></tr>
    <tr><td style="white-space: nowrap;">Power Architecture</td><td>TPS6522312-Q1 (4 × BUCK + 3 × LDO) with TPS62875B2-Q1 for VDD_CORE; additional LDOs and load switches</td></tr>
    <tr><td colspan="2"><span style="color: green;"><strong>Mechanical</strong></span></td></tr>
    <tr><td style="white-space: nowrap;">Dimensions</td><td>80 mm × 60 mm</td></tr>
    <tr><td style="white-space: nowrap;">Connectors</td><td>2 × Amphenol BergStak 0.8 mm (2 × 80 pin), 320 contacts in total</td></tr>
  </tbody>
</table>


<div style="page-break-after: always;"></div>


## <span style="color: green;">Interfaces</span>

<table style="width: 100%; table-layout: fixed;">
  <colgroup>
    <col style="width: 20%;">
    <col style="width: 20%;">
    <col style="width: 10%;">
    <col style="width: 50%;">
  </colgroup>
  <thead>
    <tr>
      <th style="white-space: nowrap;">Category</th>
      <th style="white-space: nowrap;">Interface</th>
      <th style="white-space: nowrap;">Qty</th>
      <th>Description</th>
    </tr>
  </thead>
  <tbody>
    <tr><td style="white-space: nowrap;">Video Output</td><td style="white-space: nowrap;">OLDI / LVDS</td><td style="white-space: nowrap;">1</td><td>Dual-link (2 channels), up to 3840 × 1080@60</td></tr>
    <tr><td style="white-space: nowrap;">Video Output</td><td style="white-space: nowrap;">MIPI DSI</td><td style="white-space: nowrap;">1</td><td>4 lanes, up to 3840 × 1080@60. Shares one D-PHY with CSI-TX and cannot be used at the same time. Shown on the block diagram as reserved for expansion</td></tr>
    <tr><td style="white-space: nowrap;">Video Output</td><td style="white-space: nowrap;">DPI</td><td style="white-space: nowrap;">1</td><td>24-bit RGB, up to 1920 × 1080@60. Forms the third display output together with LVDS and DSI</td></tr>
    <tr><td style="white-space: nowrap;">Video Input</td><td style="white-space: nowrap;">CSI-2 RX</td><td style="white-space: nowrap;">4</td><td>1/2/3/4 lanes per port, up to 2.5 Gb/s per lane. Shown on the block diagram as reserved for expansion</td></tr>
    <tr><td style="white-space: nowrap;">Network</td><td style="white-space: nowrap;">RGMII / RMII</td><td style="white-space: nowrap;">1</td><td>10/100/1000 Mb/s. The block diagram connects RGMII1 to a switch</td></tr>
    <tr><td style="white-space: nowrap;">Network</td><td style="white-space: nowrap;">SGMII</td><td style="white-space: nowrap;">1</td><td>1 Gb/s. Shares two SerDes lanes with PCIe and USB 3.1 Gen1; the three cannot be used at the same time</td></tr>
    <tr><td style="white-space: nowrap;">Network</td><td style="white-space: nowrap;">RJ45</td><td style="white-space: nowrap;">—</td><td>The source draft lists 5 × 10/100 Mb/s, with the switch marked RTL8363NBI. That part is a 2+1 Gigabit switch (2 integrated PHYs + 1 RGMII/RMII expansion port) and cannot provide five 100 Mb/s ports. The number of external Ethernet ports will be revised to match the actual switch. This datasheet does not use 5 × 10/100 Mb/s</td></tr>
    <tr><td style="white-space: nowrap;">Fieldbus</td><td style="white-space: nowrap;">CAN-FD</td><td style="white-space: nowrap;">5</td><td>4 × MCAN on the AM6734 (MCU ×2 + MAIN ×2) plus 1 × SPI controller MCP2518FDT. The block diagram shows TCAN1042 ×4 transceivers and ×5 connectors. The transceiver count and the connector count do not match; the schematic prevails before release</td></tr>
    <tr><td style="white-space: nowrap;">Fieldbus</td><td style="white-space: nowrap;">RS485</td><td style="white-space: nowrap;">8</td><td>8 UART channels (WAKEUP ×1 + MCU ×1 + SoC ×6) brought out through SN65HVD1176 ×8. The processor has 9 UARTs in total</td></tr>
    <tr><td style="white-space: nowrap;">High-Speed</td><td style="white-space: nowrap;">PCIe</td><td style="white-space: nowrap;">1 lane</td><td>Gen3 (8 GT/s, negotiable to Gen2/Gen1), for an M.2 M-key NVMe device. Shares SerDes with USB 3.1 Gen1 and SGMII</td></tr>
    <tr><td style="white-space: nowrap;">High-Speed</td><td style="white-space: nowrap;">USB 2.0</td><td style="white-space: nowrap;">1</td><td>Host / Device / DRD. A miniPCIe 4G socket is reserved and uses USB 2.0</td></tr>
    <tr><td style="white-space: nowrap;">High-Speed</td><td style="white-space: nowrap;">USB 3.1 Gen1</td><td style="white-space: nowrap;">1</td><td>SuperSpeed 5 Gb/s. Shares SerDes with PCIe and SGMII</td></tr>
    <tr><td style="white-space: nowrap;">Storage</td><td style="white-space: nowrap;">eMMC</td><td style="white-space: nowrap;">1</td><td>8 GB on board, eMMC 5.1, 8-bit, up to HS400</td></tr>
    <tr><td style="white-space: nowrap;">Storage</td><td style="white-space: nowrap;">SD</td><td style="white-space: nowrap;">1</td><td>MMC1, SD 3.0 / SDIO 3.0, 4-bit, up to UHS-I</td></tr>
    <tr><td style="white-space: nowrap;">Storage</td><td style="white-space: nowrap;">SDIO</td><td style="white-space: nowrap;">1</td><td>MMC2. The block diagram connects it to a Wi-Fi / BT module</td></tr>
    <tr><td style="white-space: nowrap;">Low-Speed</td><td style="white-space: nowrap;">SPI</td><td style="white-space: nowrap;">2</td><td>Two chip selects per port. One port connects to MCP2518FDT; the other is shown on the block diagram as reserved for expansion. The processor has 5 SPI ports on chip</td></tr>
    <tr><td style="white-space: nowrap;">Low-Speed</td><td style="white-space: nowrap;">I2C</td><td style="white-space: nowrap;">3</td><td>Includes the RTC and the LVDS connector. The processor has 7 I2C ports on chip</td></tr>
    <tr><td style="white-space: nowrap;">Low-Speed</td><td style="white-space: nowrap;">UART</td><td style="white-space: nowrap;">9</td><td>Count on the processor. Eight of them are converted to RS485 on the block diagram</td></tr>
    <tr><td style="white-space: nowrap;">Low-Speed</td><td style="white-space: nowrap;">DI / DO</td><td style="white-space: nowrap;">8 / 8</td><td>GPIO ×16, isolated by optocouplers. The isolator part number is not set on the block diagram. Another specification table lists GPIO 30+. The processor provides up to about 147 GPIOs, multiplexed with other interfaces</td></tr>
    <tr><td style="white-space: nowrap;">Audio</td><td style="white-space: nowrap;">McASP</td><td style="white-space: nowrap;">1</td><td>Connected to the Wi-Fi / BT module on the block diagram</td></tr>
    <tr><td style="white-space: nowrap;">Expansion</td><td style="white-space: nowrap;">M.2 M-key</td><td style="white-space: nowrap;">1</td><td>NVMe SSD, PCIe 3.0 ×1</td></tr>
    <tr><td style="white-space: nowrap;">Expansion</td><td style="white-space: nowrap;">miniPCIe</td><td style="white-space: nowrap;">1</td><td>Reserved 4G module socket, USB 2.0</td></tr>
    <tr><td style="white-space: nowrap;">Expansion</td><td style="white-space: nowrap;">Wi-Fi / BT</td><td style="white-space: nowrap;">1</td><td>A module site is shown on the block diagram, connected to MMC2 and McASP. The source specification table does not list it as standard</td></tr>
  </tbody>
</table>



<div style="page-break-after: always;"></div>


# <span style="color: green;">4. Software Specifications</span>

<table style="width: 100%; table-layout: fixed;">
  <colgroup>
    <col style="width: 30%;">
    <col style="width: 70%;">
  </colgroup>
  <thead>
    <tr>
      <th style="white-space: nowrap;">Category / Parameter</th>
      <th>Specification</th>
    </tr>
  </thead>
  <tbody>
    <tr><td colspan="2"><span style="color: green;"><strong>Operating System</strong></span></td></tr>
    <tr><td style="white-space: nowrap;">Operating System</td><td>Debian 13 Trixie</td></tr>
    <tr><td style="white-space: nowrap;">Kernel</td><td>6.12.17</td></tr>
  </tbody>
</table>


# <span style="color: green;">5. Connectors &amp; Ordering Information</span>

## <span style="color: green;">Connectors</span>

<table style="width: 100%; table-layout: fixed;">
  <colgroup>
    <col style="width: 45%;">
    <col style="width: 55%;">
  </colgroup>
  <thead>
    <tr>
      <th style="white-space: nowrap;">Item</th>
      <th>Part Number</th>
    </tr>
  </thead>
  <tbody>
    <tr><td style="white-space: nowrap;">Module Connectors</td><td>Amphenol BergStak 61083-161402PLF ×2 (0.8 mm, 2 × 80 pin)</td></tr>
    <tr><td style="white-space: nowrap;">Recommended Carrier Connectors</td><td>61082-161402PLF ×2 (5 mm mated height)</td></tr>
  </tbody>
</table>

<div style="font-size: 12px; margin-top: 8px; line-height: 1.6;">
  <div>Connector characteristics: up to 12 Gb/s signal rate; stack height options 5 / 9 / 13 / 17 mm; 0.8 A/pin; −40 °C to +125 °C; 100 mating cycles.</div>
</div>

## <span style="color: green;">Ordering Information</span>

<table style="width: 100%; table-layout: fixed;">
  <colgroup>
    <col style="width: 18%;">
    <col style="width: 22%;">
    <col style="width: 20%;">
    <col style="width: 20%;">
    <col style="width: 20%;">
  </colgroup>
  <thead>
    <tr>
      <th style="white-space: nowrap;">Model</th>
      <th style="white-space: nowrap;">Processor</th>
      <th style="white-space: nowrap;">Memory</th>
      <th style="white-space: nowrap;">Storage</th>
      <th style="white-space: nowrap;">Clock</th>
    </tr>
  </thead>
  <tbody>
    <tr><td style="white-space: nowrap;">Core6734</td><td style="white-space: nowrap;">TI AM6734</td><td style="white-space: nowrap;">1 GB LPDDR4</td><td style="white-space: nowrap;">8 GB eMMC</td><td style="white-space: nowrap;">Up to 1.4 GHz</td></tr>
  </tbody>
</table>

<div style="font-size: 12px; margin-top: 8px; line-height: 1.6;">
  <div>Memory can be upgraded to 4 GB or 8 GB. eMMC can be upgraded to 32 GB.</div>
</div>



<div style="page-break-after: always;"></div>


# <span style="color: green;">6. Contact Us</span>

- **Website:** [InHand Networks](https://www.inhand.com)
- **Copyright:** © InHand Networks. All rights reserved.
