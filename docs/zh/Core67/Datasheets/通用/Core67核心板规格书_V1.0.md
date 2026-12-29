<div style="width: 100%;height: 100%;background: url(images/产品封面图.png); background-size: 100% 100%;">
  <div style="height:75%;">
    <div style="width:35%; padding: 40px 40px">
      <img src="images/logo.png" alt="logo" />
    </div>
    <div style="font-size: 28px; font-weight: bold; color:#000;text-align: center; margin-bottom: 60px;">
      面向工业边缘计算的多屏显示核心板
    </div>
  </div>
  <div style="padding-left: 40px;">
    <div style="font-size: 40px; font-weight: bold; color:#000;margin-bottom: 30px;">
      Core67 核心板
    </div>
    <div style="text-align: center;">
      <div style="display: flex; flex-wrap: wrap; gap: 16px; ">
        <div style="width: 200px;background-color: #4CAF50; color: white; padding: 8px 8px; border-radius: 6px; font-size: 18px;">· 多屏显示</div>
        <div style="width: 200px;background-color: #4CAF50; color: white; padding: 8px 8px; border-radius: 6px; font-size: 18px;">· 实时核</div>
      </div>
      <div style="display: flex; flex-wrap: wrap; gap: 16px;margin-top:16px">
        <div style="width: 200px;background-color: #4CAF50; color: white; padding: 8px 8px; border-radius: 6px; font-size: 18px;">· CAN FD</div>
        <div style="width: 200px;background-color: #4CAF50; color: white; padding: 8px 8px; border-radius: 6px; font-size: 18px;">· 五端口以太网</div>
      </div>
    </div>
  </div>
</div>

<div style="page-break-after: always;"></div>

# <span style="color: green;">1. 产品概述</span>

**Core67 是基于 TI AM6734 的核心板，通过两路 LVDS 和一路 MIPI DSI 最多可同时驱动三块显示屏。板载五端口以太网交换机，提供 5 路 CAN FD，另有两个实时核可运行用户固件。**

**产品特点：**
- **系统配置:** 4 × Arm Cortex-A53（最高 1.4 GHz），3 × Arm Cortex-R5F（最高 800 MHz），1 GB LPDDR4，8 GB eMMC
- **多屏显示:** 2 路 LVDS（可接 1 块双链路屏或 2 块单链路屏）和 1 路 4 通道 MIPI DSI
- **摄像头:** 4 路 MIPI CSI-2，每路最多 4 条数据通道
- **工业接口:** 5 路 CAN FD、9 路 UART、5 路 10/100 Mbps 以太网及 1 路可外接千兆以太网 PHY 的 RGMII
- **高速接口:** PCIe Gen3 ×1、USB 3.1 Gen1、USB 2.0
- **结构供电:** 80 mm × 60 mm，320 触点板对板连接，3.3 V 供电

## <span style="color: green;">原理框图</span>

<div style="display: flex; justify-content: center; margin: 6px 0;">
  <div style="width: 96%;">
    <img src="images/block_diagram.png" alt="Core67 原理框图" style="width: 100%;" />
  </div>
</div>

## <span style="color: green;">典型应用</span>

- **工业 HMI:** 设备操作界面与状态显示
- **多屏显示终端:** 通过同一块核心板驱动 LVDS 和 MIPI DSI 显示屏
- **工业控制:** 通过 CAN FD 和外接收发器的 RS-485 接口通信，利用实时核执行控制任务
- **边缘计算网关:** 通过多个以太网端口接入设备，在本地处理数据

# <span style="color: green;">2. 产品尺寸</span>

- 核心板尺寸：80 mm × 60 mm
- 2 个 Amphenol BergStak 0.8 mm 板对板连接器，每个 160 触点（2 排 × 80），板上共 320 触点
- 4 个安装孔，焊盘直径 4.65 mm，孔中心距为 76.94 mm × 51.01 mm

<div style="display: flex; align-items: center; justify-content: space-between; gap: 16px; margin: 8px 0;">
  <div style="width: 60%;">
    <img src="images/尺寸图.png" alt="Core67 产品尺寸图" style="width: 100%;" />
  </div>
  <div style="width: 35%; font-size: 12px; line-height: 1.8;">
    <div>注意：</div>
    <div>1. 图示为俯视图，所有尺寸单位为毫米（mm）。</div>
    <div>2. 所有尺寸均为近似值，<span style="font-weight: bold;">仅供参考</span>。</div>
    <div>3. 图示尺寸<span style="font-weight: bold;">不得用于生产或加工</span>。</div>
    <div>4. 外形尺寸为 80 mm × 60 mm，安装孔中心距为 76.94 mm × 51.01 mm。设计底板时请使用核心板 DXF 文件。</div>
    <div>5. 尺寸如有变更，将不另行通知。</div>
  </div>
</div>

# <span style="color: green;">3. 硬件规格</span>

<table style="width: 100%; table-layout: fixed;">
  <colgroup>
    <col style="width: 28%;">
    <col style="width: 72%;">
  </colgroup>
  <thead>
    <tr>
      <th style="white-space: nowrap;">类别 / 参数</th>
      <th>规格</th>
    </tr>
  </thead>
  <tbody>
    <tr><td colspan="2"><span style="color: green;"><strong>硬件平台</strong></span></td></tr>
    <tr><td style="white-space: nowrap;">处理器</td><td>TI AM6734（AMW 封装，18 mm × 18 mm，594 个焊球）</td></tr>
    <tr><td style="white-space: nowrap;">应用核</td><td>4 × Arm Cortex-A53，最高 1.4 GHz</td></tr>
    <tr><td style="white-space: nowrap;">实时核</td><td>3 × Arm Cortex-R5F，最高 800 MHz。其中 2 个运行用户固件，1 个运行 TI 设备管理程序</td></tr>
    <tr><td style="white-space: nowrap;">内存</td><td>1 GB LPDDR4，32 位，最高可选 8 GB</td></tr>
    <tr><td style="white-space: nowrap;">存储</td><td>8 GB eMMC 5.1，8 位，最高可选 32 GB</td></tr>
    <tr><td colspan="2"><span style="color: green;"><strong>电源</strong></span></td></tr>
    <tr><td style="white-space: nowrap;">主电源</td><td>3.3 V DC，4 A</td></tr>
    <tr><td style="white-space: nowrap;">SD 卡接口电源</td><td>5 V DC，仅在底板使用 SD 卡接口时需要</td></tr>
    <tr><td style="white-space: nowrap;">信号电平</td><td>大多数信号为 3.3 V，RGMII、MDIO 和 SDIO 为 1.8 V</td></tr>
    <tr><td colspan="2"><span style="color: green;"><strong>机械与环境</strong></span></td></tr>
    <tr><td style="white-space: nowrap;">尺寸</td><td>80 mm × 60 mm</td></tr>
    <tr><td style="white-space: nowrap;">板对板连接</td><td>2 × 160 触点，间距 0.8 mm，配合高度 5 mm</td></tr>
    <tr><td style="white-space: nowrap;">工作温度</td><td>−25 °C 至 85 °C</td></tr>
    <tr><td colspan="2"><span style="color: green;"><strong>供货周期</strong></span></td></tr>
    <tr><td style="white-space: nowrap;">产品生命周期</td><td>至少持续生产至 2037 年 1 月</td></tr>
  </tbody>
</table>

## <span style="color: green;">核心板连接器接口规格</span>

<table style="width: 100%; table-layout: fixed;">
  <colgroup>
    <col style="width: 16%;">
    <col style="width: 22%;">
    <col style="width: 12%;">
    <col style="width: 50%;">
  </colgroup>
  <thead>
    <tr>
      <th style="white-space: nowrap;">类别</th>
      <th style="white-space: nowrap;">接口</th>
      <th style="white-space: nowrap;">数量</th>
      <th>规格说明</th>
    </tr>
  </thead>
  <tbody>
    <tr><td style="white-space: nowrap;">视频输出</td><td style="white-space: nowrap;">LVDS</td><td style="white-space: nowrap;">2</td><td>可接 1 块双链路显示屏（最高 3840 × 1080，60 Hz），或 2 块单链路显示屏</td></tr>
    <tr><td style="white-space: nowrap;">视频输出</td><td style="white-space: nowrap;">MIPI DSI</td><td style="white-space: nowrap;">1</td><td>4 条数据通道，最高 3840 × 1080，60 Hz</td></tr>
    <tr><td style="white-space: nowrap;">视频输入</td><td style="white-space: nowrap;">MIPI CSI-2</td><td style="white-space: nowrap;">4</td><td>每路 1 至 4 条数据通道，每条最高 2.5 Gbit/s</td></tr>
    <tr><td style="white-space: nowrap;">网络</td><td style="white-space: nowrap;">以太网</td><td style="white-space: nowrap;">5</td><td>10/100 Mbps，由板载交换机提供，底板需配置网络变压器和连接器</td></tr>
    <tr><td style="white-space: nowrap;">网络</td><td style="white-space: nowrap;">RGMII</td><td style="white-space: nowrap;">1</td><td>10/100/1000 Mbps，用于连接底板上的以太网 PHY</td></tr>
    <tr><td style="white-space: nowrap;">现场总线</td><td style="white-space: nowrap;">CAN FD</td><td style="white-space: nowrap;">5</td><td>处理器提供 4 路，板载控制器提供 1 路。底板需配置收发器</td></tr>
    <tr><td style="white-space: nowrap;">高速接口</td><td style="white-space: nowrap;">PCIe</td><td style="white-space: nowrap;">1</td><td>Gen3，单通道（×1）</td></tr>
    <tr><td style="white-space: nowrap;">高速接口</td><td style="white-space: nowrap;">USB 3.1 Gen1</td><td style="white-space: nowrap;">1</td><td>5 Gbit/s，含 USB 2.0</td></tr>
    <tr><td style="white-space: nowrap;">高速接口</td><td style="white-space: nowrap;">USB 2.0</td><td style="white-space: nowrap;">1</td><td>480 Mbit/s</td></tr>
    <tr><td style="white-space: nowrap;">存储</td><td style="white-space: nowrap;">SD</td><td style="white-space: nowrap;">1</td><td>4 位，SD 3.0</td></tr>
    <tr><td style="white-space: nowrap;">存储</td><td style="white-space: nowrap;">SDIO</td><td style="white-space: nowrap;">1</td><td>4 位，SDIO 3.0，1.8 V</td></tr>
    <tr><td style="white-space: nowrap;">低速接口</td><td style="white-space: nowrap;">UART</td><td style="white-space: nowrap;">9</td><td>其中 1 路为系统控制台，使用 RS-485 时需外接收发器</td></tr>
    <tr><td style="white-space: nowrap;">低速接口</td><td style="white-space: nowrap;">SPI</td><td style="white-space: nowrap;">2</td><td>每路提供 2 个片选信号</td></tr>
    <tr><td style="white-space: nowrap;">低速接口</td><td style="white-space: nowrap;">I2C</td><td style="white-space: nowrap;">3</td><td>可通过复用引脚扩展</td></tr>
    <tr><td style="white-space: nowrap;">音频</td><td style="white-space: nowrap;">McASP</td><td style="white-space: nowrap;">1</td><td>可通过复用引脚扩展</td></tr>
    <tr><td style="white-space: nowrap;">低速接口</td><td style="white-space: nowrap;">GPIO</td><td style="white-space: nowrap;">109</td><td>最多 109 个，引脚与其他功能复用</td></tr>
  </tbody>
</table>

部分接口共用引脚，无法同时使用全部接口。引脚定义、信号电平及复用功能请参阅 Core67 引脚定义表。

# <span style="color: green;">4. 软件规格</span>

<table style="width: 100%; table-layout: fixed;">
  <colgroup>
    <col style="width: 28%;">
    <col style="width: 72%;">
  </colgroup>
  <thead>
    <tr>
      <th style="white-space: nowrap;">类别 / 参数</th>
      <th>规格</th>
    </tr>
  </thead>
  <tbody>
    <tr><td style="white-space: nowrap;">操作系统</td><td>Debian 13（arm64），采用只读根文件系统并叠加可写层</td></tr>
    <tr><td style="white-space: nowrap;">Linux 内核</td><td>6.12.57，支持实时抢占的 TI Linux 内核</td></tr>
    <tr><td style="white-space: nowrap;">启动固件</td><td>U-Boot 2025.01、TF-A 2.13、OP-TEE 4.7</td></tr>
    <tr><td style="white-space: nowrap;">系统更新</td><td>使用 RAUC 进行带签名验证的 A/B 更新。若新版本无法启动，系统自动回退至上一版本</td></tr>
    <tr><td style="white-space: nowrap;">系统完整性</td><td>启动镜像签名及 dm-verity 完整性校验</td></tr>
    <tr><td style="white-space: nowrap;">容器</td><td>Docker</td></tr>
    <tr><td style="white-space: nowrap;">实时核</td><td>Linux 通过 remoteproc 加载固件，通过 RPMsg 传递消息</td></tr>
    <tr><td style="white-space: nowrap;">SDK</td><td>源代码与固件：<a href="https://github.com/inhandnet/Core67">github.com/inhandnet/Core67</a></td></tr>
  </tbody>
</table>

SDK V1.0.0 默认通过 LVDS 通道 1 驱动一块 1024 × 600 显示屏。MIPI DSI、LVDS 通道 2 和摄像头默认未启用。

# <span style="color: green;">5. 评估套件</span>

Core67-EVK 评估套件包括一块 Core67 核心板和一块 Core67-EVM 评估底板。

<table style="width: 100%; table-layout: fixed;">
  <colgroup>
    <col style="width: 28%;">
    <col style="width: 72%;">
  </colgroup>
  <thead>
    <tr>
      <th style="white-space: nowrap;">功能</th>
      <th>Core67-EVM 评估底板配置</th>
    </tr>
  </thead>
  <tbody>
    <tr><td style="white-space: nowrap;">以太网</td><td>1 个 10/100/1000 Mbps 网口和 5 个 10/100 Mbps 网口，均为 RJ45 接口</td></tr>
    <tr><td style="white-space: nowrap;">串口与 CAN</td><td>8 路 RS-485、6 路 CAN FD、调试 UART</td></tr>
    <tr><td style="white-space: nowrap;">无线通信</td><td>Wi-Fi 模块、用于蜂窝通信模块的 Mini PCIe 插槽、Micro SIM 卡座</td></tr>
    <tr><td style="white-space: nowrap;">显示与摄像头</td><td>2 路 LVDS、1 路 MIPI DSI、4 路 MIPI CSI-2</td></tr>
    <tr><td style="white-space: nowrap;">USB 与存储</td><td>USB 3.0 Type-A 接口、microSD 卡座、用于 NVMe 固态硬盘的 M.2 Key M 插槽</td></tr>
    <tr><td style="white-space: nowrap;">音频</td><td>3.5 mm 耳麦接口</td></tr>
    <tr><td style="white-space: nowrap;">电源输入</td><td>12 V DC</td></tr>
  </tbody>
</table>

# <span style="color: green;">6. 连接器与订购信息</span>

## <span style="color: green;">连接器</span>

<table style="width: 100%; table-layout: fixed;">
  <colgroup>
    <col style="width: 28%;">
    <col style="width: 72%;">
  </colgroup>
  <thead>
    <tr>
      <th style="white-space: nowrap;">项目</th>
      <th>型号</th>
    </tr>
  </thead>
  <tbody>
    <tr><td style="white-space: nowrap;">核心板连接器</td><td>Amphenol BergStak 61083-161402PLF ×2（0.8 mm，2 × 80 pin）</td></tr>
    <tr><td style="white-space: nowrap;">底板连接器</td><td>Amphenol 61082-161402PLF ×2（配合高度 5 mm）</td></tr>
  </tbody>
</table>

## <span style="color: green;">订购信息</span>

<table style="width: 100%; table-layout: fixed;">
  <colgroup>
    <col style="width: 25%;">
    <col style="width: 25%;">
    <col style="width: 25%;">
    <col style="width: 25%;">
  </colgroup>
  <thead>
    <tr>
      <th style="white-space: nowrap;">型号</th>
      <th style="white-space: nowrap;">处理器</th>
      <th style="white-space: nowrap;">内存</th>
      <th style="white-space: nowrap;">存储</th>
    </tr>
  </thead>
  <tbody>
    <tr><td style="white-space: nowrap;">Core67</td><td style="white-space: nowrap;">TI AM6734</td><td style="white-space: nowrap;">1 GB LPDDR4</td><td style="white-space: nowrap;">8 GB eMMC</td></tr>
  </tbody>
</table>

<div style="font-size: 12px; margin-top: 8px; line-height: 1.6;">
  <div>如需更大容量的内存或存储，请联系我们。</div>
</div>

## <span style="color: green;">7. 联系我们</span>

- **官网：** [映翰通官网](https://www.inhand.com)
- **版权声明：** ©映翰通网络 保留所有权利

<div style="font-size: 12px;">Core67 核心板规格书，V1.1，2026 年 12 月</div>
