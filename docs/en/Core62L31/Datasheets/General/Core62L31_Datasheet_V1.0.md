<div style="width: 100%;height: 100%;background: url(images/封面图.png); background-size: 100% 100%;">
  <div style="height:75%;">
    <div style="width:35%; padding: 40px 40px">
      <img src="images/logo.png" alt="logo" />
    </div>
    <div style="font-size: 26px; font-weight: bold; color:#000;text-align: center; margin-bottom: 60px;">
      Low-Power, Cost-Effective SoM for Embedded Designs
    </div>
  </div>
  <div style="padding-left: 40px;">
    <div style="font-size: 40px; font-weight: bold; color:#000;margin-bottom: 30px;">
      Core62L31 System on Module
    </div>
    <div style="text-align: center;">
      <div style="display: flex; flex-wrap: wrap; gap: 16px; ">
        <div style="width: 220px;background-color: #4CAF50; color: white; padding: 8px 8px; border-radius: 6px; font-size: 18px;">· Low Power</div>
        <div style="width: 220px;background-color: #4CAF50; color: white; padding: 8px 8px; border-radius: 6px; font-size: 18px;">· Cost-Effective</div>
      </div>
      <div style="display: flex; flex-wrap: wrap; gap: 16px;margin-top:16px">
        <div style="width: 220px;background-color: #4CAF50; color: white; padding: 8px 8px; border-radius: 6px; font-size: 18px;">· Secure Boot</div>
        <div style="width: 220px;background-color: #4CAF50; color: white; padding: 8px 8px; border-radius: 6px; font-size: 18px;">· Rich Interfaces</div>
      </div>
    </div>
  </div>
</div>

<div style="page-break-after: always;"></div>

# <span style="color: green;">1. Product Overview</span>

**Core62L31 is a low-power, cost-effective system on module based on the TI AM62L family. The SoC uses a BGA package and targets HMI, industrial control, and edge gateways.**

**Features:**
- **System:** Single Arm Cortex-A53 at 1.25 GHz, with a dual-core version available; 1 GB DDR4 / 8 GB eMMC 5.1, capacity upgradeable
- **Display:** 1 × MIPI DSI (4-lane). The block diagram converts DSI to LVDS for the display
- **Industrial Interfaces:** 2 × RGMII/RMII, CAN-FD ×3, UART ×8, I²C ×4, SPI ×4, GPIO 20+
- **Expansion &amp; Security:** USB 2.0 ×2, MMC ×2, ADC ×4; secure boot supported
- **Mechanical &amp; Power:** 45 mm × 40 mm, 2 × HRS DF40 (200 pins in total), 3.3 V / 1 A


## <span style="color: green;">Block Diagram</span>

<div style="display: flex; justify-content: center; margin: 12px 0;">
  <div style="width: 96%;">
    <img src="images/block_diagram.png" alt="Core62L31 Block Diagram" style="width: 100%;" />
  </div>
</div>

<div style="font-size: 12px; line-height: 1.6;">
  Field devices connect through CAN-FD, UART, GPIO, and ADC. Core62L31 then outputs over RGMII or DSI.
</div>


<div style="page-break-after: always;"></div>


## <span style="color: green;">Typical Applications</span>

- **HMI:** Embedded display and interaction terminals
- **Industrial Control:** CAN-FD and UART access to field controllers and sensors
- **Edge Gateway:** Multi-device connectivity with RGMII network access

# <span style="color: green;">2. Product Dimensions</span>

- Module size: 45 mm × 40 mm
- 2 × HRS DF40 0.4 mm board-to-board connectors, 2 × 100 pins each, 200 pins in total

<div style="display: flex; align-items: center; justify-content: space-between; gap: 24px; margin: 16px 0;">
  <div style="width: 58%;">
    <img src="images/dimensions.png" alt="Core62L31 Dimensions" style="width: 100%;" />
  </div>
  <div style="width: 38%; font-size: 12px; line-height: 1.8;">
    <div>Notes:</div>
    <div>1. All dimensions are in millimeters (mm).</div>
    <div>2. All dimensions are approximate and for <span style="font-weight: bold;">reference only</span>.</div>
    <div>3. Dimensions shown <span style="font-weight: bold;">shall not be used for production or machining</span>.</div>
    <div>4. The drawing also marks 40 mm and 35 mm without stating what they measure. The outline is 45 mm × 40 mm. Details follow the formal mechanical drawing and manufacturing tolerances.</div>
    <div>5. Dimensions are subject to change without notice.</div>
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
    <tr><td style="white-space: nowrap;">SoC</td><td>TI AM62L31, BGA package</td></tr>
    <tr><td style="white-space: nowrap;">CPU</td><td>Single Arm Cortex-A53 at 1.25 GHz, with a dual-core version available. A cover feature card lists dual Cortex-A53 cores plus a Cortex-R5F. That does not match this table or the ordering information, and those items are not standard</td></tr>
    <tr><td style="white-space: nowrap;">Memory</td><td>1 GB DDR4, upgradeable. The source draft does not state the upgraded capacity</td></tr>
    <tr><td style="white-space: nowrap;">Storage</td><td>8 GB eMMC 5.1, upgradeable. The source draft does not state the upgraded capacity</td></tr>
    <tr><td colspan="2"><span style="color: green;"><strong>Power</strong></span></td></tr>
    <tr><td style="white-space: nowrap;">Power Input</td><td>3.3 V / 1 A</td></tr>
    <tr><td style="white-space: nowrap;">Power Architecture</td><td>The block diagram shows PMIC TPS6521402</td></tr>
    <tr><td colspan="2"><span style="color: green;"><strong>Security</strong></span></td></tr>
    <tr><td style="white-space: nowrap;">Secure Boot</td><td>Supported</td></tr>
    <tr><td colspan="2"><span style="color: green;"><strong>Mechanical</strong></span></td></tr>
    <tr><td style="white-space: nowrap;">Dimensions</td><td>45 mm × 40 mm</td></tr>
    <tr><td style="white-space: nowrap;">Connectors</td><td>2 × HRS DF40 0.4 mm (2 × 100 pin), 200 pins in total</td></tr>
  </tbody>
</table>


## <span style="color: green;">Interfaces</span>

<table style="width: 100%; table-layout: fixed;">
  <colgroup>
    <col style="width: 18%;">
    <col style="width: 20%;">
    <col style="width: 12%;">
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
    <tr><td style="white-space: nowrap;">Network</td><td style="white-space: nowrap;">RGMII / RMII</td><td style="white-space: nowrap;">2</td><td>The specification table lists 2 × RGMII/RMII. The block diagram connects them through FE PHYs and transformers to 2 × RJ45 10/100M</td></tr>
    <tr><td style="white-space: nowrap;">Display</td><td style="white-space: nowrap;">MIPI DSI</td><td style="white-space: nowrap;">1</td><td>4-lane. The block diagram converts DSI to LVDS for an LVDS connector. LVDS is not a second native display</td></tr>
    <tr><td style="white-space: nowrap;">High-Speed</td><td style="white-space: nowrap;">USB 2.0</td><td style="white-space: nowrap;">2</td><td>The block diagram connects them to a miniPCIe / 4G module site. The specification table does not list that module as standard</td></tr>
    <tr><td style="white-space: nowrap;">Storage</td><td style="white-space: nowrap;">MMC</td><td style="white-space: nowrap;">2</td><td>Compatible with eMMC 5.1, SD 3.0, and SDIO 3.0. 8 GB eMMC is on the module. The block diagram connects the interfaces to an SD slot and a Wi-Fi / BT module</td></tr>
    <tr><td style="white-space: nowrap;">Fieldbus</td><td style="white-space: nowrap;">CAN-FD</td><td style="white-space: nowrap;">3</td><td>The block diagram shows MCAN ×3 to CAN connectors ×3</td></tr>
    <tr><td style="white-space: nowrap;">Low-Speed</td><td style="white-space: nowrap;">UART</td><td style="white-space: nowrap;">8</td><td>Connected to UART connectors ×8 on the block diagram</td></tr>
    <tr><td style="white-space: nowrap;">Low-Speed</td><td style="white-space: nowrap;">SPI</td><td style="white-space: nowrap;">4</td><td>Connected to SPI connectors ×4 on the block diagram</td></tr>
    <tr><td style="white-space: nowrap;">Low-Speed</td><td style="white-space: nowrap;">I²C</td><td style="white-space: nowrap;">4</td><td>Connected to I²C connectors ×4 on the block diagram</td></tr>
    <tr><td style="white-space: nowrap;">Low-Speed</td><td style="white-space: nowrap;">GPIO</td><td style="white-space: nowrap;">20+</td><td>Connected to a GPIO connector on the block diagram</td></tr>
    <tr><td style="white-space: nowrap;">Analog</td><td style="white-space: nowrap;">ADC</td><td style="white-space: nowrap;">4</td><td>Connected to analog inputs ×4 on the block diagram</td></tr>
    <tr><td style="white-space: nowrap;">Audio</td><td style="white-space: nowrap;">McASP</td><td style="white-space: nowrap;">3</td><td>Connected to an audio codec on the block diagram</td></tr>
    <tr><td style="white-space: nowrap;">Control</td><td style="white-space: nowrap;">ePWM</td><td style="white-space: nowrap;">3</td><td>Connected to PWM output connectors ×3 on the block diagram</td></tr>
    <tr><td style="white-space: nowrap;">Control</td><td style="white-space: nowrap;">eCAP</td><td style="white-space: nowrap;">3</td><td>Connected to capture-input connectors ×3 on the block diagram</td></tr>
    <tr><td style="white-space: nowrap;">Control</td><td style="white-space: nowrap;">eQEP</td><td style="white-space: nowrap;">3</td><td>Connected to encoder connectors ×3 on the block diagram</td></tr>
    <tr><td style="white-space: nowrap;">Expansion</td><td style="white-space: nowrap;">Wi-Fi / BT</td><td style="white-space: nowrap;">—</td><td>A module site on the block diagram uses SDIO. The specification table does not list it as standard</td></tr>
  </tbody>
</table>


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
    <tr><td style="white-space: nowrap;">Operating System</td><td>TI Processor SDK Linux</td></tr>
    <tr><td style="white-space: nowrap;">Kernel</td><td>6.18.38</td></tr>
  </tbody>
</table>


<div style="page-break-after: always;"></div>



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
    <tr><td style="white-space: nowrap;">Module Connectors</td><td>HRS DF40C-100DP-0.4V ×2 (0.4 mm, 2 × 100 pin)</td></tr>
    <tr><td style="white-space: nowrap;">Recommended Carrier Connectors</td><td>DF40HC(3.0)-100DS-0.4V ×2 (3 mm mated height)</td></tr>
  </tbody>
</table>

## <span style="color: green;">Ordering Information</span>

<table style="width: 100%; table-layout: fixed;">
  <colgroup>
    <col style="width: 18%;">
    <col style="width: 28%;">
    <col style="width: 18%;">
    <col style="width: 20%;">
    <col style="width: 16%;">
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
    <tr><td style="white-space: nowrap;">Core62L31</td><td>TI AM62L31, single Cortex-A53</td><td style="white-space: nowrap;">1 GB DDR4</td><td style="white-space: nowrap;">8 GB eMMC 5.1</td><td style="white-space: nowrap;">1.25 GHz</td></tr>
  </tbody>
</table>


# <span style="color: green;">6. Contact Us</span>

- **Website:** [InHand Networks](https://www.inhand.com)
- **Copyright:** © InHand Networks. All rights reserved.
