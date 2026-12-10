<div style="width: 100%;height: 100%;background: url(images/product.png); background-size: 100% 100%;">
  <div style="height:75%;">
    <div style="width:35%; padding: 40px 40px">
      <img src="images/logo.png" alt="logo" />
    </div>
    <div style="font-size: 28px; font-weight: bold; color:#000;text-align: center; margin-bottom: 60px;">
      Multi-camera Hardware Sync, Empowering Edge Vision
    </div>
  </div>
  <div style="padding-left: 40px;">
    <div style="font-size: 40px; font-weight: bold; color:#000;margin-bottom: 30px;">
      Mo 88S AI Single Board Computer
    </div>
    <div style="text-align: center;">
      <div style="display: flex; flex-wrap: wrap; gap: 16px; ">
        <div style="width: 250px;background-color: #4CAF50; color: white; padding: 8px 8px; border-radius: 6px; font-size: 18px;">· Multi-camera Sync</div>
        <div style="width: 250px;background-color: #4CAF50; color: white; padding: 8px 8px; border-radius: 6px; font-size: 18px;">· Embodied Data Capture</div>
      </div>
      <div style="display: flex; flex-wrap: wrap; gap: 16px;margin-top:16px">
        <div style="width: 250px;background-color: #4CAF50; color: white; padding: 8px 8px; border-radius: 6px; font-size: 18px;">· Portable Edge Node</div>
        <div style="width: 250px;background-color: #4CAF50; color: white; padding: 8px 8px; border-radius: 6px; font-size: 18px; ">· On-device AI</div>
      </div>
    </div>
  </div>
</div>

<div style="page-break-after: always;"></div>

# <span style="color: green;">1. Product Overview</span>

**The Mo 88S is a 6 TOPS edge AI single-board computer based on the RK3588S2, with an onboard GMSL2 deserializer and a sync MCU, for synchronized multi-camera capture and portable edge inference.**

**Product Positioning:** Multi-camera hardware sync, empowering edge vision

**Product Features:**
- **AI Acceleration:** 6 TOPS NPU, 8 cores (4 × A76 + 4 × A55)
- **Multi-camera:** 1 × GMSL2 with power over coax, plus 1 × 4-lane MIPI
- **Hardware Sync:** MCU frame-level trigger and timestamp, Type-C sync clock
- **Flexible Power:** Type-C PD or 2S Li-ion battery, battery monitoring and low-battery protection
- **Secure and Stable:** Secure Boot, signed upgrade, read-only partition, external watchdog

## <span style="color: green;">Core Technical Specifications</span>

| Technical Indicator | Specification |
|----------|------|
| AI Inference | 6 TOPS (NPU) |
| Operating System | Debian 12 (Linux 6.1) |
| Wi-Fi | Wi-Fi 6 (802.11ax), dual-band 2.4/5 GHz |
| Bluetooth | Bluetooth 5.0 (BLE) |
| AI Framework | RKNN, supports ONNX / TFLite / PyTorch |
| Camera | 1 × GMSL2 coax, 1 × 4-lane MIPI CSI-2 |
| Dimensions | 100 × 65 mm |
| Weight | TBD |
| Power Supply | USB Type-C PD or 2S Li-ion battery |
| Power Consumption | 20 W (MAX) |
| Operating Temperature | 0 ~ 40 °C |
| Memory | LPDDR4X 8 GB |

# <span style="color: green;">2. Product Dimensions</span>

<div style="display: flex; flex-wrap: wrap; justify-content: space-between; align-items: flex-end; row-gap: 8px;">
  <div style="width: 48%; text-align: center;">
    <img src="images/prod_1.png" alt="Front View" style="max-width: 100%; max-height: 200px; width: auto; height: auto;" />
    <div style="font-size: 12px;">Front View</div>
  </div>
  <div style="width: 48%; text-align: center;">
    <img src="images/prod_2.png" alt="Back View" style="max-width: 100%; max-height: 200px; width: auto; height: auto;" />
    <div style="font-size: 12px;">Back View</div>
  </div>
  <div style="width: 48%; text-align: center;">
    <img src="images/prod_3.png" alt="Side View" style="max-width: 100%; max-height: 200px; width: auto; height: auto;" />
    <div style="font-size: 12px;">Side View</div>
  </div>
  <div style="width: 48%; text-align: center;">
    <img src="images/prod_4.png" alt="Interface View" style="max-width: 100%; max-height: 200px; width: auto; height: auto; display: block; margin-left: auto; margin-right: auto;" />
    <div style="font-size: 12px;">Interface View</div>
  </div>
</div>

<div style="margin-top: 16px;">
  <div>Note:</div>
  <div>1. All dimensions are in millimeters (mm).</div>
  <div>2. All dimensions are approximate values for <span style="font-weight: bold;">reference only</span>.</div>
  <div>3. The dimensions shown <span style="font-weight: bold;">shall not be used for production or processing</span>.</div>
  <div>4. Dimensions shall comply with part and manufacturing tolerance requirements.</div>
  <div>5. Dimensions are subject to change without notice.</div>
</div>


<div style="page-break-after: always;"></div>


# <span style="color: green;">3. Hardware Specifications</span>

| Category / Parameter | Specification |
|-----------|------|
| <span style="color: green;">**Hardware Platform**</span> | |
| CPU | Rockchip RK3588S2, 4 × Cortex-A76 @ 2.2 GHz + 4 × Cortex-A55 @ 1.8 GHz |
| GPU | Mali-G610 MP4 |
| AI Accelerator | NPU, 6 TOPS |
| ISP / Video | 48 MP ISP; H.265 / H.264 hardware codec (decode up to 8K@60, encode up to 8K@30) |
| RAM | LPDDR4X 8 GB |
| Storage | 64 GB eMMC |
| MCU | Independent MCU: camera trigger, sync clock output, external watchdog |
| <span style="color: green;">**Connectivity**</span> | |
| USB | 1 × USB Type-C (USB 3.0 dual role, PD power input, SBU sync clock output) |
| Display | 1 × Micro HDMI |
| Camera | 1 × GMSL2 coax (MCX, 6 Gbps, 12 V power over coax); 1 × 4-lane MIPI CSI-2 (30-pin FPC) |
| Camera Sync | MCU hardware trigger (both cameras), frame-level trigger timestamp |
| Audio | 2 × speaker outputs (Class-D, 4 Ω) |
| Storage Card | Micro SD |
| Expansion | 1 × expansion module interface (UART, 1PPS, 3.3 V) |
| Debug UART | 1 × TTL UART |
| Fan Connector | 1 × 4-pin PWM fan connector |
| Button | Keypad interface (12-pin FPC): power key + 3 function keys |
| LED | MCU status LED, USER (keypad) |
| <span style="color: green;">**Wireless**</span> | |
| Wi-Fi | Wi-Fi 6 (802.11ax), dual-band 2.4 / 5 GHz, 2 × 2 MIMO |
| Bluetooth | Bluetooth 5.0 (BLE) |
| Antenna | Wi-Fi / BLE: 2 × IPEX external antenna connectors |
| <span style="color: green;">**Security**</span> | |
| Secure Boot | Support |
| <span style="color: green;">**Power**</span> | |
| Power Input | USB Type-C PD: 15 V preferred, compatible with 5 / 9 / 12 V |
| Battery Input | 2S Li-ion (6.0 ~ 8.4 V) with NTC, no onboard charging |
| Power Consumption | 20 W (MAX, excluding external cameras) |
| <span style="color: green;">**Mechanical**</span> | |
| Dimensions (W × D) | 100 × 65 mm |
| Weight | TBD |
| Housing | PCB |
| Cooling | Heatsink + active fan |
| <span style="color: green;">**Others**</span> | |
| RTC | Support (battery backup) |
| Watchdog | MCU external hardware watchdog |
| <span style="color: green;">**Environmental**</span> | |
| Operating Temperature | 0 °C ~ 40 °C |
| Storage Temperature | -20 °C ~ 70 °C |

# <span style="color: green;">4. Software Specifications</span>

| Category / Parameter | Specification |
|-----------|------|
| <span style="color: green;">**Operating System**</span> | |
| OS | Debian 12 Bookworm |
| Kernel | Linux Kernel 6.1 |
| <span style="color: green;">**AI & Vision**</span> | |
| AI Runtime | RKNN, supports ONNX / TFLite / PyTorch |
| Capture SDK | Multi-camera streaming and recording, frame-level trigger timestamp |
| Camera Framework | V4L2 |
| Display Framework | DRM / KMS |
| <span style="color: green;">**Network Protocols**</span> | |
| IP Application | TCP/UDP, ICMP, DNS, DHCP |
| Wi-Fi Provisioning | Bluetooth provisioning via phone |
| <span style="color: green;">**Security**</span> | |
| Secure Boot | Support |
| Upgrade Signature | Signature verification before installation |
| System Protection | Read-only system partition |
| <span style="color: green;">**Development**</span> | |
| Languages | Python, C/C++ |
| Libraries | OpenCV, GStreamer |
| Package Manager | apt (Debian) |
| <span style="color: green;">**System Management**</span> | |
| Remote Access | SSH |
| Firmware Upgrade | Signed full image / OTA package; USB flashing |
| Factory Reset | Support |
| Debug | UART console, adb |

# <span style="color: green;">5. Ordering Information</span>

## <span style="color: green;">Model Code Rule</span>

**Model code:** Mo 88S-\<DRAM\>

\<DRAM\>: Memory

## <span style="color: green;">Product Models</span>

| Model | Region | \<DRAM\>: Memory |
|------|------|----------------|
| Mo 88S-8G | — | 8 GB |

Example: Mo 88S-8G is a Mo 88S board with 8 GB memory and 64 GB eMMC.

# <span style="color: green;">6. Contact Us</span>

- **Official Website:** [InHand Networks](https://www.inhand.com)
- **Copyright Notice:** © InHand Networks. All rights reserved.
