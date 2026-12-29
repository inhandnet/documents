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
      Core67 System on Module
    </div>
    <div style="text-align: center;">
      <div style="display: flex; flex-wrap: wrap; gap: 16px;">
        <div style="width: 220px;background-color: #4CAF50; color: white; padding: 8px 8px; border-radius: 6px; font-size: 18px;">· Multi-Display</div>
        <div style="width: 220px;background-color: #4CAF50; color: white; padding: 8px 8px; border-radius: 6px; font-size: 18px;">· Real-Time Cores</div>
      </div>
      <div style="display: flex; flex-wrap: wrap; gap: 16px;margin-top:16px">
        <div style="width: 220px;background-color: #4CAF50; color: white; padding: 8px 8px; border-radius: 6px; font-size: 18px;">· CAN FD</div>
        <div style="width: 220px;background-color: #4CAF50; color: white; padding: 8px 8px; border-radius: 6px; font-size: 18px;">· 5-Port Ethernet</div>
      </div>
    </div>
  </div>
</div>

<div style="page-break-after: always;"></div>

# <span style="color: green;">1. Product Overview</span>

**Core67 is a system on module based on the TI AM6734. It can drive up to three displays simultaneously through two LVDS interfaces and one MIPI DSI interface. The module features an onboard five-port Ethernet switch, provides five CAN FD channels, and includes two real-time cores available for user firmware.**

**Key Features:**
- **Processing:** 4 × Arm Cortex-A53 cores (up to 1.4 GHz) and 3 × Arm Cortex-R5F cores (up to 800 MHz); 1 GB LPDDR4 and 8 GB eMMC
- **Multi-Display:** 2 × LVDS (supporting one dual-link display or two single-link displays) and 1 × 4-lane MIPI DSI
- **Camera:** 4 × MIPI CSI-2 interfaces, each supporting up to 4 data lanes
- **Industrial Interfaces:** 5 × CAN FD, 9 × UART, 5 × 10/100 Mbps Ethernet ports, and 1 × RGMII interface for an external Gigabit Ethernet PHY
- **High-Speed Interfaces:** PCIe Gen3 ×1, USB 3.1 Gen1, and USB 2.0
- **Mechanical & Power:** 80 mm × 60 mm, 320-contact board-to-board connection, 3.3 V DC power supply

## <span style="color: green;">Block Diagram</span>

<div style="display: flex; justify-content: center; margin: 6px 0;">
  <div style="width: 96%;">
    <img src="images/block_diagram.png" alt="Core67 Block Diagram" style="width: 100%;" />
  </div>
</div>

## <span style="color: green;">Typical Applications</span>

- **Industrial HMI:** Equipment operation interfaces and status displays
- **Multi-Display Terminals:** Driving LVDS and MIPI DSI displays from a single module
- **Industrial Control:** Communication through CAN FD and RS-485 interfaces with external transceivers; real-time cores can execute control tasks
- **Edge Computing Gateways:** Connecting multiple devices through Ethernet ports and processing data locally

# <span style="color: green;">2. Product Dimensions</span>

- **Module dimensions:** 80 mm × 60 mm
- **Board-to-board connectors:** 2 × Amphenol BergStak 0.8 mm connectors, each with 160 contacts (2 rows × 80), for 320 contacts in total
- **Mounting holes:** 4 holes, 4.65 mm pad diameter; hole center spacing is 76.94 mm × 51.01 mm

<div style="display: flex; align-items: center; justify-content: space-between; gap: 16px; margin: 8px 0;">
  <div style="width: 60%;">
    <img src="images/dimensions.png" alt="Core67 Product Dimensions" style="width: 100%;" />
  </div>
  <div style="width: 35%; font-size: 12px; line-height: 1.8;">
    <div>Notes:</div>
    <div>1. The drawing is a top view. All dimensions are in millimeters (mm).</div>
    <div>2. All dimensions are approximate and for <span style="font-weight: bold;">reference only</span>.</div>
    <div>3. Dimensions shown <span style="font-weight: bold;">must not be used for production or machining</span>.</div>
    <div>4. Overall dimensions are 80 mm × 60 mm, and mounting-hole center spacing is 76.94 mm × 51.01 mm. Use the Core67 DXF file when designing the carrier board.</div>
    <div>5. Dimensions are subject to change without notice.</div>
  </div>
</div>

# <span style="color: green;">3. Hardware Specifications</span>

<table style="width: 100%; table-layout: fixed;">
  <colgroup><col style="width: 28%;"><col style="width: 72%;"></colgroup>
  <thead><tr><th style="white-space: nowrap;">Category / Parameter</th><th>Specification</th></tr></thead>
  <tbody>
    <tr><td colspan="2"><span style="color: green;"><strong>Hardware Platform</strong></span></td></tr>
    <tr><td style="white-space: nowrap;">Processor</td><td>TI AM6734 (AMW package, 18 mm × 18 mm, 594 balls)</td></tr>
    <tr><td style="white-space: nowrap;">Application Cores</td><td>4 × Arm Cortex-A53, up to 1.4 GHz</td></tr>
    <tr><td style="white-space: nowrap;">Real-Time Cores</td><td>3 × Arm Cortex-R5F, up to 800 MHz. Two cores run user firmware; one runs the TI Device Manager.</td></tr>
    <tr><td style="white-space: nowrap;">Memory</td><td>1 GB LPDDR4, 32-bit; options up to 8 GB</td></tr>
    <tr><td style="white-space: nowrap;">Storage</td><td>8 GB eMMC 5.1, 8-bit; options up to 32 GB</td></tr>
    <tr><td colspan="2"><span style="color: green;"><strong>Power</strong></span></td></tr>
    <tr><td style="white-space: nowrap;">Main Power Supply</td><td>3.3 V DC, 4 A</td></tr>
    <tr><td style="white-space: nowrap;">SD Interface Power</td><td>5 V DC, required only when the SD card interface is used on the carrier board</td></tr>
    <tr><td style="white-space: nowrap;">Signal Levels</td><td>Most signals are 3.3 V; RGMII, MDIO, and SDIO are 1.8 V</td></tr>
    <tr><td colspan="2"><span style="color: green;"><strong>Mechanical & Environmental</strong></span></td></tr>
    <tr><td style="white-space: nowrap;">Dimensions</td><td>80 mm × 60 mm</td></tr>
    <tr><td style="white-space: nowrap;">Board-to-Board Connection</td><td>2 × 160 contacts, 0.8 mm pitch, 5 mm mated height</td></tr>
    <tr><td style="white-space: nowrap;">Operating Temperature</td><td>−25 °C to 85 °C</td></tr>
    <tr><td colspan="2"><span style="color: green;"><strong>Product Lifecycle</strong></span></td></tr>
    <tr><td style="white-space: nowrap;">Product Availability</td><td>Planned to remain in production until at least January 2037</td></tr>
  </tbody>
</table>

## <span style="color: green;">Core Board Connector Interface Specifications</span>

<table style="width: 100%; table-layout: fixed;">
  <colgroup><col style="width: 16%;"><col style="width: 22%;"><col style="width: 12%;"><col style="width: 50%;"></colgroup>
  <thead><tr><th style="white-space: nowrap;">Category</th><th style="white-space: nowrap;">Interface</th><th style="white-space: nowrap;">Qty.</th><th>Description</th></tr></thead>
  <tbody>
    <tr><td>Video Output</td><td>LVDS</td><td>2</td><td>Supports one dual-link display (up to 3840 × 1080 at 60 Hz) or two single-link displays</td></tr>
    <tr><td>Video Output</td><td>MIPI DSI</td><td>1</td><td>4 data lanes, up to 3840 × 1080 at 60 Hz</td></tr>
    <tr><td>Video Input</td><td>MIPI CSI-2</td><td>4</td><td>1 to 4 data lanes per interface, up to 2.5 Gbit/s per lane</td></tr>
    <tr><td>Network</td><td>Ethernet</td><td>5</td><td>10/100 Mbps, provided by the onboard switch; the carrier board must provide Ethernet transformers and connectors</td></tr>
    <tr><td>Network</td><td>RGMII</td><td>1</td><td>10/100/1000 Mbps, for connection to an Ethernet PHY on the carrier board</td></tr>
    <tr><td>Fieldbus</td><td>CAN FD</td><td>5</td><td>4 channels from the processor and 1 channel from the onboard controller. CAN transceivers must be provided on the carrier board.</td></tr>
    <tr><td>High-Speed Interface</td><td>PCIe</td><td>1</td><td>Gen3, single lane (×1)</td></tr>
    <tr><td>High-Speed Interface</td><td>USB 3.1 Gen1</td><td>1</td><td>5 Gbit/s, including USB 2.0 support</td></tr>
    <tr><td>High-Speed Interface</td><td>USB 2.0</td><td>1</td><td>480 Mbit/s</td></tr>
    <tr><td>Storage</td><td>SD</td><td>1</td><td>4-bit, SD 3.0</td></tr>
    <tr><td>Storage</td><td>SDIO</td><td>1</td><td>4-bit, SDIO 3.0, 1.8 V</td></tr>
    <tr><td>Low-Speed Interface</td><td>UART</td><td>9</td><td>One channel is used as the system console. An external transceiver is required for RS-485 operation.</td></tr>
    <tr><td>Low-Speed Interface</td><td>SPI</td><td>2</td><td>Two chip-select signals per interface</td></tr>
    <tr><td>Low-Speed Interface</td><td>I2C</td><td>3</td><td>Can be expanded through pin multiplexing</td></tr>
    <tr><td>Audio</td><td>McASP</td><td>1</td><td>Can be expanded through pin multiplexing</td></tr>
    <tr><td>Low-Speed Interface</td><td>GPIO</td><td>109</td><td>Up to 109 GPIOs; pins are multiplexed with other functions</td></tr>
  </tbody>
</table>

Some interfaces share pins and therefore cannot all be used simultaneously. For pin assignments, signal levels, and multiplexing functions, refer to the Core67 Pin Assignment Table.

# <span style="color: green;">4. Software Specifications</span>

<table style="width: 100%; table-layout: fixed;">
  <colgroup><col style="width: 28%;"><col style="width: 72%;"></colgroup>
  <thead><tr><th style="white-space: nowrap;">Category / Parameter</th><th>Specification</th></tr></thead>
  <tbody>
    <tr><td>Operating System</td><td>Debian 13 (arm64), using a read-only root file system with a writable overlay</td></tr>
    <tr><td>Linux Kernel</td><td>6.12.57, TI Linux kernel with real-time preemption support</td></tr>
    <tr><td>Boot Firmware</td><td>U-Boot 2025.01, TF-A 2.13, OP-TEE 4.7</td></tr>
    <tr><td>System Updates</td><td>Signed A/B updates using RAUC. If the new version fails to boot, the system automatically rolls back to the previous version.</td></tr>
    <tr><td>System Integrity</td><td>Boot image signature verification and dm-verity integrity checking</td></tr>
    <tr><td>Container</td><td>Docker</td></tr>
    <tr><td>Real-Time Cores</td><td>Linux loads firmware through remoteproc and exchanges messages through RPMsg</td></tr>
    <tr><td>SDK</td><td>Source code and firmware: <a href="https://github.com/inhandnet/Core67">github.com/inhandnet/Core67</a></td></tr>
  </tbody>
</table>

SDK V1.0.0 drives one 1024 × 600 display through LVDS Channel 1 by default. MIPI DSI, LVDS Channel 2, and the camera interfaces are disabled by default.

# <span style="color: green;">5. Evaluation Kit</span>

The Core67-EVK evaluation kit includes one Core67 module and one Core67-EVM evaluation carrier board.

<table style="width: 100%; table-layout: fixed;">
  <colgroup><col style="width: 28%;"><col style="width: 72%;"></colgroup>
  <thead><tr><th style="white-space: nowrap;">Function</th><th>Core67-EVM Carrier Board Configuration</th></tr></thead>
  <tbody>
    <tr><td>Ethernet</td><td>1 × 10/100/1000 Mbps port and 5 × 10/100 Mbps ports, all with RJ45 connectors</td></tr>
    <tr><td>Serial & CAN</td><td>8 × RS-485, 6 × CAN FD, and a debug UART</td></tr>
    <tr><td>Wireless Connectivity</td><td>Wi-Fi module, Mini PCIe slot for a cellular module, and Micro SIM card holder</td></tr>
    <tr><td>Display & Camera</td><td>2 × LVDS, 1 × MIPI DSI, and 4 × MIPI CSI-2</td></tr>
    <tr><td>USB & Storage</td><td>USB 3.0 Type-A port, microSD card slot, and M.2 Key M slot for an NVMe SSD</td></tr>
    <tr><td>Audio</td><td>3.5 mm headset jack</td></tr>
    <tr><td>Power Input</td><td>12 V DC</td></tr>
  </tbody>
</table>

# <span style="color: green;">6. Connectors & Ordering Information</span>

## <span style="color: green;">Connectors</span>

<table style="width: 100%; table-layout: fixed;">
  <colgroup><col style="width: 28%;"><col style="width: 72%;"></colgroup>
  <thead><tr><th style="white-space: nowrap;">Item</th><th>Part Number</th></tr></thead>
  <tbody>
    <tr><td>Module Connectors</td><td>Amphenol BergStak 61083-161402PLF ×2 (0.8 mm, 2 × 80 pins)</td></tr>
    <tr><td>Carrier Board Connectors</td><td>Amphenol 61082-161402PLF ×2 (5 mm mated height)</td></tr>
  </tbody>
</table>

## <span style="color: green;">Ordering Information</span>

<table style="width: 100%; table-layout: fixed;">
  <colgroup><col style="width: 25%;"><col style="width: 25%;"><col style="width: 25%;"><col style="width: 25%;"></colgroup>
  <thead><tr><th>Model</th><th>Processor</th><th>Memory</th><th>Storage</th></tr></thead>
  <tbody><tr><td>Core67</td><td>TI AM6734</td><td>1 GB LPDDR4</td><td>8 GB eMMC</td></tr></tbody>
</table>

<div style="font-size: 12px; margin-top: 8px; line-height: 1.6;">
  Please contact us for memory or storage options with higher capacity.
</div>

# <span style="color: green;">7. Contact Us</span>

- **Website:** [InHand Networks](https://www.inhand.com)
- **Copyright:** © InHand Networks. All rights reserved.

<div style="font-size: 12px;">Core67 System on Module Datasheet, V1.1, December 2026</div>
