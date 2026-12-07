<div style="width: 100%;height: 100%;background: url(images/cover.png); background-size: 100% 100%;">
  <div style="height:75%;">
    <div style="width:35%; padding: 40px 40px">
      <img src="images/logo.png" alt="logo" />
    </div>
    <div style="font-size: 26px; font-weight: bold; color:#000;text-align: center; margin-bottom: 60px;">
      Edge AI Computing Platform for Robotics Development
    </div>
  </div>
  <div style="padding-left: 40px;">
    <div style="font-size: 32px; font-weight: bold; color:#000;margin-bottom: 24px;">
      RC3320 Robotics Edge AI Single Board Computer
    </div>
    <div style="text-align: center;">
      <div style="display: flex; flex-wrap: wrap; gap: 16px; ">
        <div style="width: 240px;background-color: #4CAF50; color: white; padding: 8px 8px; border-radius: 6px; font-size: 18px;">· RK3588 Octa-Core</div>
        <div style="width: 240px;background-color: #4CAF50; color: white; padding: 8px 8px; border-radius: 6px; font-size: 18px;">· 6 TOPS AI Computing</div>
      </div>
      <div style="display: flex; flex-wrap: wrap; gap: 16px;margin-top:16px">
        <div style="width: 240px;background-color: #4CAF50; color: white; padding: 8px 8px; border-radius: 6px; font-size: 18px;">· Rich Robotics I/O</div>
        <div style="width: 240px;background-color: #4CAF50; color: white; padding: 8px 8px; border-radius: 6px; font-size: 18px; ">· Customizable Design</div>
      </div>
    </div>
  </div>
</div>

<div style="page-break-after: always;"></div>

# <span style="color: green;">1. Product Overview</span>

**RC3320 is an edge AI single board computer custom-developed for Autonomous Mobile Robots (AMRs). Built on the Rockchip RK3588 platform, it integrates an octa-core CPU, GPU, and NPU, while providing rich communication, control, and peripheral power output interfaces.**

RC3320 can also serve as the cerebellum computing platform in embodied-robot brain–cerebellum architectures, as well as the primary computing platform for quadruped robots. Designed for robotics developers, it supports customization of board dimensions and interface configurations based on system requirements, with design parameters and verification criteria tailored to the customer's operating environment.

## <span style="color: green;">Product Features</span>

- **Edge AI Computing:** RK3588 octa-core CPU and tri-core NPU for local AI inference workloads.
- **Robotics Peripheral Connectivity:** 4 × isolated CAN-FD, 4 × isolated RS485, and digital I/O.
- **Multi-Network Connectivity:** 4 × Gigabit Ethernet ports, dual-band Wi-Fi, 4G, and optional 5G cellular.
- **Peripheral Power Supply:** Controllable 24 V, 12 V, and 5 V outputs for streamlined robot power integration.
- **Flexible Customization:** Customizable to meet robot mechanical space, interface, and environmental requirements.


<div style="page-break-after: always;"></div>


## <span style="color: green;">Core Technical Specifications</span>

<table style="width: 100%; table-layout: fixed;">
  <colgroup>
    <col style="width: 39%;">
    <col style="width: 61%;">
  </colgroup>
  <thead>
    <tr>
      <th style="white-space: nowrap;">Technical Indicator</th>
      <th>Specification</th>
    </tr>
  </thead>
  <tbody>
    <tr><td style="white-space: nowrap;">Processor</td><td>RK3588; 4 × Cortex-A76 + 4 × Cortex-A55</td></tr>
    <tr><td style="white-space: nowrap;">AI Computing Power</td><td>Tri-core NPU, up to 6 TOPS (INT8)¹</td></tr>
    <tr><td style="white-space: nowrap;">Memory &amp; Storage</td><td>8 GB LPDDR4X (16 GB optional); 64 GB eMMC 5.1</td></tr>
    <tr><td style="white-space: nowrap;">Network &amp; Bus</td><td>4 × Gigabit Ethernet; 4 × isolated CAN-FD; 4 × isolated RS485</td></tr>
    <tr><td style="white-space: nowrap;">Operating System</td><td>Ubuntu 22.04 LTS / Ubuntu 20.04 LTS</td></tr>
    <tr><td style="white-space: nowrap;">Robotics Software</td><td>Supports Docker; ROS 2 Humble / Foxy (container)</td></tr>
    <tr><td style="white-space: nowrap;">Power Input</td><td>24~60 V DC</td></tr>
    <tr><td style="white-space: nowrap;">Main PCB Dimensions</td><td>180 × 120.5 mm</td></tr>
    <tr><td style="white-space: nowrap;">Operating Temperature</td><td>-10~+60 °C</td></tr>
  </tbody>
</table>

<div style="font-size: 12px; margin-top: 8px;">
  <div>¹ NPU computing power is the nominal peak value of the chip; actual application performance depends on models, software adaptation, and operating conditions.</div>
</div>


<div style="page-break-after: always;"></div>


# <span style="color: green;">2. Product Dimensions &amp; Operating Conditions</span>

<div style="display: flex; align-items: end; justify-content: space-between; column-gap: 4%; margin: 12px 0;">
  <div style="width: 32%; text-align: center;">
    <img src="images/front_view.png" alt="RC3320 Front View" style="width: 100%;" />
    <div style="width: 100%; text-align: center; font-size: 12px; margin-top: 4px;">Front View</div>
  </div>
  <div style="width: 62%; text-align: center;">
    <img src="images/oblique_view.png" alt="RC3320 Oblique View" style="width: 100%;" />
    <div style="width: 100%; text-align: center; font-size: 12px; margin-top: 4px;">Oblique View</div>
  </div>
</div>

<div style="font-size: 12px; margin-bottom: 12px;">
  <div>Product photos are prototype illustrations. Interface locations, wireless configurations, and thermal components are subject to the confirmed delivery configuration.</div>
</div>

## <span style="color: green;">Technical Parameters</span>

<table style="width: 100%; table-layout: fixed;">
  <colgroup>
    <col style="width: 39%;">
    <col style="width: 61%;">
  </colgroup>
  <thead>
    <tr>
      <th style="white-space: nowrap;">Category / Parameter</th>
      <th>Specification</th>
    </tr>
  </thead>
  <tbody>
    <tr><td style="white-space: nowrap;">Main PCB Dimensions</td><td>180 × 120.5 mm</td></tr>
    <tr><td style="white-space: nowrap;">PCB Thickness</td><td>1.60 mm</td></tr>
    <tr><td style="white-space: nowrap;">Power Input</td><td>24~60 V DC; 24 V DC / 6.25 A (max.)</td></tr>
    <tr><td style="white-space: nowrap;">24 V Output</td><td>2 × controllable outputs, combined max. 3 A / 72 W</td></tr>
    <tr><td style="white-space: nowrap;">12 V Output</td><td>2 × controllable outputs, combined max. 3 A / 36 W</td></tr>
    <tr><td style="white-space: nowrap;">5 V Output</td><td>2 × controllable outputs, combined max. 3 A / 15 W</td></tr>
    <tr><td style="white-space: nowrap;">Operating Temperature</td><td>-10~+60 °C</td></tr>
    <tr><td style="white-space: nowrap;">Storage Temperature</td><td>-40~+80 °C</td></tr>
    <tr><td style="white-space: nowrap;">Operating Humidity</td><td>5~95% RH, non-condensing</td></tr>
    <tr><td style="white-space: nowrap;">Storage Humidity</td><td>5~95% RH, non-condensing</td></tr>
  </tbody>
</table>

<div style="font-size: 12px; margin-top: 8px; line-height: 1.6;">
  <div>Dimension Note: 180 × 120.5 mm is the main PCB outline excluding protruding connectors; see the dimension drawings on the next page for mounting holes and local assembly dimensions.</div>
  <div>Power Note: The two channels of each output voltage rail have a combined maximum current of 3 A; when multiple rails are used simultaneously, total load and thermal conditions must be confirmed per project.</div>
</div>

## <span style="color: green;">Product Dimensions (Unit: mm)</span>

<div style="display: flex; justify-content: center; margin: 12px 0;">
  <div style="width: 82%; text-align: center;">
    <img src="images/dimensions.png" alt="RC3320 Dimensions" style="width: 100%;" />
  </div>
</div>

<div style="font-size: 12px; margin-top: 8px; line-height: 1.6;">
  <div>Note: All dimensions are in millimeters (mm) and are approximate values for <span style="font-weight: bold;">reference only</span>; the dimensions shown <span style="font-weight: bold;">shall not be used for production or processing</span>; dimensions are subject to change without notice.</div>
</div>

<div style="page-break-after: always;"></div>

# <span style="color: green;">3. Hardware Specifications</span>

<table style="width: 100%; table-layout: fixed;">
  <colgroup>
    <col style="width: 39%;">
    <col style="width: 61%;">
  </colgroup>
  <thead>
    <tr>
      <th style="white-space: nowrap;">Category / Parameter</th>
      <th>Specification</th>
    </tr>
  </thead>
  <tbody>
    <tr><td colspan="2"><span style="color: green;"><strong>Computing &amp; Storage</strong></span></td></tr>
    <tr><td style="white-space: nowrap;">CPU</td><td>Rockchip RK3588, octa-core 64-bit processor<br/>4 × Cortex-A76 up to 2.4 GHz; 4 × Cortex-A55 up to 1.8 GHz</td></tr>
    <tr><td style="white-space: nowrap;">GPU</td><td>Arm Mali-G610 MC4; built-in high-performance 2D graphics acceleration engine</td></tr>
    <tr><td style="white-space: nowrap;">NPU</td><td>Tri-core architecture, up to 6 TOPS (INT8)¹</td></tr>
    <tr><td style="white-space: nowrap;">Memory</td><td>LPDDR4X, 8 GB; 16 GB optional</td></tr>
    <tr><td style="white-space: nowrap;">Onboard Storage</td><td>64 GB eMMC 5.1</td></tr>
    <tr><td style="white-space: nowrap;">SSD Expansion</td><td>Supports M.2 2242 / 2280 NVMe SSD</td></tr>
    <tr><td style="white-space: nowrap;">Video Codec</td><td>H.265 / VP9 / AVS2 decoding up to 8K@60fps<br/>H.264 encoding up to 8K@30fps; AV1 decoding up to 4K@60fps</td></tr>
    <tr><td colspan="2"><span style="color: green;"><strong>Wired Communication &amp; I/O</strong></span></td></tr>
    <tr><td style="white-space: nowrap;">Ethernet</td><td>4 × Gigabit Ethernet RJ45</td></tr>
    <tr><td style="white-space: nowrap;">RS485</td><td>4 × isolated RS485 via main wire harness</td></tr>
    <tr><td style="white-space: nowrap;">CAN-FD</td><td>4 × isolated CAN-FD; 4 × HY2.0-3P connectors</td></tr>
    <tr><td style="white-space: nowrap;">USB</td><td>2 × USB 2.0 Type-A</td></tr>
    <tr><td style="white-space: nowrap;">Digital Input</td><td>3 × DI, supports dry contact / NPN sensors</td></tr>
    <tr><td style="white-space: nowrap;">Digital Output</td><td>2 × DO, open-drain output, up to 500 mA per channel</td></tr>
    <tr><td style="white-space: nowrap;">Display</td><td>1 × HDMI</td></tr>
    <tr><td style="white-space: nowrap;">Audio</td><td>1 × MIC input; 1 × L/R stereo output via main wire harness</td></tr>
    <tr><td style="white-space: nowrap;">Debug</td><td>1 × Type-C debug port; 1 × UART debug port</td></tr>
    <tr><td colspan="2"><span style="color: green;"><strong>Wireless Communication</strong></span></td></tr>
    <tr><td style="white-space: nowrap;">4G Cellular</td><td>miniPCIe module, LTE Cat 4<br/>Max. DL 150 Mbps / UL 50 Mbps²</td></tr>
    <tr><td style="white-space: nowrap;">4G Bands</td><td>LTE FDD: B1 / B3 / B5 / B8<br/>LTE TDD: B34 / B38 / B39 / B40 / B41</td></tr>
    <tr><td style="white-space: nowrap;">5G Cellular (Optional)</td><td>miniPCIe module, 5G Sub-6 GHz, supports NSA / SA<br/>SA: DL 2 Gbps / UL 1 Gbps²<br/>NSA: DL 2.2 Gbps / UL 575 Mbps²<br/>LTE: DL 600 Mbps / UL 150 Mbps²</td></tr>
    <tr><td style="white-space: nowrap;">5G Bands</td><td>NSA: n41 / n77 / n78 / n79<br/>SA: n1 / n3 / n5 / n8 / n28 / n41 / n77 / n78 / n79</td></tr>
    <tr><td style="white-space: nowrap;">SIM / eSIM</td><td>Cellular module supports 1 × SIM / eSIM</td></tr>
    <tr><td style="white-space: nowrap;">Wi-Fi</td><td>Dual-band Wi-Fi, IEEE 802.11a/b/g/n/ac/ax<br/>Supports 2×2 MIMO and wireless roaming</td></tr>
    <tr><td style="white-space: nowrap;">Antenna Connectors</td><td>8 × SMA; actual assembly subject to wireless configuration</td></tr>
    <tr><td colspan="2"><span style="color: green;"><strong>Onboard Functions &amp; Auxiliary Interfaces</strong></span></td></tr>
    <tr><td style="white-space: nowrap;">IMU</td><td>Supports YIS130 attitude sensor</td></tr>
    <tr><td style="white-space: nowrap;">RTC</td><td>Supported; supercapacitor by default; reserved SH1.0-2P battery socket</td></tr>
    <tr><td style="white-space: nowrap;">Fan Headers</td><td>2 × 4-pin (1.25 mm pitch), 5 V power; supports PWM speed control and TACH feedback</td></tr>
    <tr><td style="white-space: nowrap;">User LEDs</td><td>Supports 4 × user-defined LEDs</td></tr>
  </tbody>
</table>

<div style="font-size: 12px; margin-top: 8px; line-height: 1.6;">
  <div>¹ NPU and video codec parameters represent platform capabilities; actual performance depends on system configuration and software adaptation.</div>
  <div>² Cellular speeds are nominal module peak rates; actual throughput varies with network, band, signal, and carrier configuration.</div>
  <div>Note: Cellular module, SIM / eSIM type, wireless bands, and antenna configuration are confirmed upon ordering.</div>
</div>

# <span style="color: green;">4. Software Specifications</span>

## <span style="color: green;">Base Software Environment</span>

<table style="width: 100%; table-layout: fixed;">
  <colgroup>
    <col style="width: 39%;">
    <col style="width: 61%;">
  </colgroup>
  <thead>
    <tr>
      <th style="white-space: nowrap;">Category / Parameter</th>
      <th>Specification</th>
    </tr>
  </thead>
  <tbody>
    <tr><td style="white-space: nowrap;">OS &amp; Kernel</td><td>Ubuntu 22.04 LTS Jammy / Ubuntu 20.04 LTS Focal<br/>Linux Kernel: 5.10.160</td></tr>
    <tr><td style="white-space: nowrap;">Architecture &amp; GPU Lib</td><td>arm64 / aarch64; libmali</td></tr>
    <tr><td style="white-space: nowrap;">Python</td><td>3.10.6 / 3.8.2</td></tr>
    <tr><td style="white-space: nowrap;">Container &amp; ROS 2</td><td>Supports Docker; ROS 2 Humble / Foxy (container environment)</td></tr>
  </tbody>
</table>

<div style="font-size: 12px; margin-top: 6px; margin-bottom: 12px;">
  <div>OS, component versions, and container images are confirmed per project delivery configuration. Robotics algorithms and application software are adapted to project requirements.</div>
</div>

## <span style="color: green;">AI Development &amp; Model Support</span>

Development can be carried out based on the official RK3588 AI ecosystem; adaptation scope for the following tools and reference models is confirmed per project.

<table style="width: 100%; table-layout: fixed;">
  <colgroup>
    <col style="width: 39%;">
    <col style="width: 61%;">
  </colgroup>
  <thead>
    <tr>
      <th style="white-space: nowrap;">Development Item</th>
      <th>Features &amp; Support Scope</th>
    </tr>
  </thead>
  <tbody>
    <tr><td style="white-space: nowrap;">AI Toolchain</td><td>RKNN-Toolkit2: model conversion, quantization, inference verification, accuracy analysis, and performance evaluation.</td></tr>
    <tr><td style="white-space: nowrap;">Model Import</td><td>Converts supported ONNX, PyTorch, TensorFlow / TensorFlow Lite, Caffe, and Darknet models to .rknn format for deployment.</td></tr>
    <tr><td style="white-space: nowrap;">Inference API</td><td>RKNN Runtime: C/C++; RKNN-Toolkit-Lite2: Python.</td></tr>
    <tr><td style="white-space: nowrap;">Precision &amp; Tuning</td><td>FP16, INT8, and INT8 / FP16 hybrid quantization; supports quantization error analysis and runtime memory evaluation (actual precision depends on model and operator support).</td></tr>
    <tr><td style="white-space: nowrap;">Reference Models</td><td>Detection: YOLOv5 / YOLOv8; Classification: MobileNet / ResNet;<br/>Segmentation: DeepLabv3 / YOLOv8-Seg; Pose: YOLOv8-Pose;<br/>OCR: PP-OCR; Speech Recognition: Whisper.</td></tr>
    <tr><td style="white-space: nowrap;">LLM Expansion</td><td>Optional adaptation of the standalone RKLLM toolchain to evaluate supported language and multimodal models; model size, context length, and memory requirements require dedicated verification.</td></tr>
    <tr><td style="white-space: nowrap;">Development Integration</td><td>Jointly confirm Toolkit, Runtime, NPU driver, and Python versions; complete application integration based on model input size, data format, pre-processing, and post-processing.</td></tr>
  </tbody>
</table>

<div style="font-size: 12px; margin-top: 8px; line-height: 1.6;">
  <div>Workflow: Prepare model &amp; validation dataset → Model conversion &amp; quantization → Accuracy &amp; performance evaluation → On-device deployment &amp; verification.</div>
  <div>Note: Model compatibility, end-to-end latency, memory footprint, and sustained runtime performance are subject to adaptation and verification under the confirmed RC3320 project configuration.</div>
</div>


<div style="page-break-after: always;"></div>


# <span style="color: green;">5. Customization &amp; Ordering Information</span>

RC3320 can be customized according to robotics developers' requirements. Mechanical, interface, and environmental requirements are defined during the design phase, with mutually confirmed product specifications and acceptance criteria serving as the basis for delivery.

<table style="width: 100%; table-layout: fixed;">
  <colgroup>
    <col style="width: 39%;">
    <col style="width: 61%;">
  </colgroup>
  <thead>
    <tr>
      <th style="white-space: nowrap;">Customization Item</th>
      <th>Customization Scope</th>
    </tr>
  </thead>
  <tbody>
    <tr><td style="white-space: nowrap;">Board Size &amp; Mechanics</td><td>Adjust board shape, outline dimensions, mounting holes, and connector positions to fit installation space.</td></tr>
    <tr><td style="white-space: nowrap;">Interfaces &amp; Harness</td><td>Customize Ethernet, CAN-FD, RS485, USB, digital I/O quantities, connector types, and wire harness pinouts.</td></tr>
    <tr><td style="white-space: nowrap;">Storage &amp; Connectivity</td><td>Select memory and SSD expansion options based on workload, and confirm cellular module, Wi-Fi, and antenna configurations.</td></tr>
    <tr><td style="white-space: nowrap;">Power &amp; Thermal</td><td>Define power output rails and thermal solutions based on robot power budget, peripheral loads, and mounting conditions.</td></tr>
    <tr><td style="white-space: nowrap;">Environmental Adaptation</td><td>Determine design parameters and validation plans according to temperature, humidity, vibration, and shock requirements.</td></tr>
  </tbody>
</table>

**Please confirm upon ordering:** memory capacity, wireless module and frequency bands, interface list, board dimensions, peripheral power load, software environment, and operating conditions.

## <span style="color: green;">6. Contact Us</span>

- **Official Website:** [InHand Networks](https://www.inhand.com)
- **Copyright Notice:** © InHand Networks. All rights reserved.
