<div style="width: 100%;height: 100%;background: url(images/产品封面图.png); background-size: 100% 100%;">
  <div style="height:75%;">
    <div style="width:35%; padding: 40px 40px">
      <img src="images/logo.png" alt="logo" />
    </div>
    <div style="font-size: 28px; font-weight: bold; color:#000;text-align: center; margin-bottom: 60px;">
      高性能多屏显示核心板，为边缘计算赋能
    </div>
  </div>
  <div style="padding-left: 40px;">
    <div style="font-size: 40px; font-weight: bold; color:#000;margin-bottom: 30px;">
      Core67 核心板
    </div>
    <div style="text-align: center;">
      <div style="display: flex; flex-wrap: wrap; gap: 16px; ">
        <div style="width: 200px;background-color: #4CAF50; color: white; padding: 8px 8px; border-radius: 6px; font-size: 18px;">· 多屏显示</div>
        <div style="width: 200px;background-color: #4CAF50; color: white; padding: 8px 8px; border-radius: 6px; font-size: 18px;">· 高性能</div>
      </div>
      <div style="display: flex; flex-wrap: wrap; gap: 16px;margin-top:16px">
        <div style="width: 200px;background-color: #4CAF50; color: white; padding: 8px 8px; border-radius: 6px; font-size: 18px;">· CAN-FD</div>
        <div style="width: 200px;background-color: #4CAF50; color: white; padding: 8px 8px; border-radius: 6px; font-size: 18px;">· 接口丰富</div>
      </div>
    </div>
  </div>
</div>

<div style="page-break-after: always;"></div>

# <span style="color: green;">1. 产品概述</span>

**Core67 是基于 TI AM67 的高性能核心板，支持 LVDS、MIPI DSI 与 DPI 三路显示，适用于工业 HMI、多屏显示、工业控制与边缘计算网关。**

**产品特点：**
- **系统配置:** 4 × Cortex-A53（最高 1.4 GHz）与 3 × Cortex-R5F（最高 800 MHz），1 GB LPDDR4 / 8 GB eMMC，容量可升级
- **多屏显示:** 双链路 LVDS 与 4-lane MIPI DSI 最高 3840 × 1080@60，24-bit DPI 最高 1920 × 1080@60
- **摄像头:** 4 × CSI-2 RX，每路最多 4 lane，每 lane 最高 2.5 Gb/s
- **工业接口:** PCIe Gen3 ×1、USB 3.1 Gen1 ×1、USB 2.0 ×1、CAN-FD ×5、RS485 ×8
- **结构供电:** 80 mm × 60 mm，320 触点板对板连接器，3.3 V / 4 A 供电


## <span style="color: green;">原理框图</span>

<div style="display: flex; justify-content: center; margin: 12px 0;">
  <div style="width: 96%;">
    <img src="images/block_diagram.png" alt="Core67 原理框图" style="width: 100%;" />
  </div>
</div>

## <span style="color: green;">典型应用</span>

- **工业 HMI:** 设备操作界面与状态显示
- **多屏显示终端:** 一块核心板同时驱动 LVDS、MIPI DSI、DPI 三路显示
- **工业控制:** CAN-FD、RS485、UART 现场通信
- **边缘计算网关:** 本地数据处理，经以太网与 PCIe 接入现场设备

# <span style="color: green;">2. 产品尺寸</span>

- 核心板尺寸：80 mm × 60 mm
- 2 个 Amphenol BergStak 0.8 mm 板对板连接器，每个 160 触点（2 排 × 80），板上共 320 触点

<div style="display: flex; align-items: center; justify-content: space-between; gap: 24px; margin: 16px 0;">
  <div style="width: 60%;">
    <img src="images/尺寸图.png" alt="Core67 产品尺寸图" style="width: 100%;" />
  </div>
  <div style="width: 35%; font-size: 12px; line-height: 1.8;">
    <div>注意：</div>
    <div>1. 所有尺寸单位为毫米（mm）。</div>
    <div>2. 所有尺寸均为近似值，<span style="font-weight: bold;">仅供参考</span>。</div>
    <div>3. 图示尺寸<span style="font-weight: bold;">不得用于生产或加工</span>。</div>
    <div>4. 尺寸如有变更，将不另行通知。</div>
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
    <tr><td style="white-space: nowrap;">处理器</td><td>TI AM67（AMW，18 mm × 18 mm，594 ball）</td></tr>
    <tr><td style="white-space: nowrap;">CPU</td><td>4 × Arm Cortex-A53，最高 1.4 GHz。1.4 GHz 对应速度等级 K、VDD_CORE = 0.85 V；0.75 V 时最高 1.25 GHz</td></tr>
    <tr><td style="white-space: nowrap;">实时核</td><td>3 × Cortex-R5F，最高 800 MHz（MCU 域 ×1、MAIN 域 ×1、Device Manager ×1）。Device Manager 默认运行 TI 设备管理固件</td></tr>
    <tr><td style="white-space: nowrap;">内存</td><td>1 GB LPDDR4，32-bit，带 inline ECC。处理器最高支持 8 GB，可升级为 4 GB 或 8 GB</td></tr>
    <tr><td style="white-space: nowrap;">存储</td><td>8 GB eMMC 5.1，可升级为 32 GB</td></tr>
    <tr><td colspan="2"><span style="color: green;"><strong>电源</strong></span></td></tr>
    <tr><td style="white-space: nowrap;">电源输入</td><td>3.3 V，4 A</td></tr>
    <tr><td style="white-space: nowrap;">电源架构</td><td>TPS6522312-Q1（4 × BUCK + 3 × LDO），配合 TPS62875B2-Q1 提供 VDD_CORE；另有 LDO 与负载开关</td></tr>
    <tr><td colspan="2"><span style="color: green;"><strong>机械</strong></span></td></tr>
    <tr><td style="white-space: nowrap;">尺寸</td><td>80 mm × 60 mm</td></tr>
    <tr><td style="white-space: nowrap;">连接器</td><td>2 × Amphenol BergStak 0.8 mm（2 × 80 pin），共 320 触点</td></tr>
  </tbody>
</table>

## <span style="color: green;">接口规格</span>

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
    <tr><td style="white-space: nowrap;">视频输出</td><td style="white-space: nowrap;">OLDI / LVDS</td><td style="white-space: nowrap;">1</td><td>双链路（2 channel），最高 3840 × 1080@60</td></tr>
    <tr><td style="white-space: nowrap;">视频输出</td><td style="white-space: nowrap;">MIPI DSI</td><td style="white-space: nowrap;">1</td><td>4 lane，最高 3840 × 1080@60。与 CSI-TX 共用同一组 D-PHY，不能同时使用。框图标为预留可扩展</td></tr>
    <tr><td style="white-space: nowrap;">视频输出</td><td style="white-space: nowrap;">DPI</td><td style="white-space: nowrap;">1</td><td>24-bit RGB，最高 1920 × 1080@60。与 LVDS、DSI 组成三路显示</td></tr>
    <tr><td style="white-space: nowrap;">视频输入</td><td style="white-space: nowrap;">CSI-2 RX</td><td style="white-space: nowrap;">4</td><td>每路 1/2/3/4 lane，每 lane 最高 2.5 Gb/s。框图标为预留可扩展</td></tr>
    <tr><td style="white-space: nowrap;">网络</td><td style="white-space: nowrap;">RGMII / RMII</td><td style="white-space: nowrap;">1</td><td>10/100/1000 Mb/s。框图经 RGMII1 连接交换芯片</td></tr>
    <tr><td style="white-space: nowrap;">网络</td><td style="white-space: nowrap;">SGMII</td><td style="white-space: nowrap;">1</td><td>1 Gb/s。与 PCIe、USB 3.1 Gen1 合用 2 条 SerDes，三者不能同时使用</td></tr>
    <tr><td style="white-space: nowrap;">网络</td><td style="white-space: nowrap;">RJ45</td><td style="white-space: nowrap;">—</td><td>源稿写 5 × 10/100 Mb/s，交换芯片标为 RTL8363NBI。该料号是 2+1 口千兆交换（2 个集成 PHY + 1 个 RGMII/RMII 扩展口），不能提供 5 路百兆。对外网口数量待按实际交换芯片改定，本规格不采用 5 × 10/100 Mb/s</td></tr>
    <tr><td style="white-space: nowrap;">现场总线</td><td style="white-space: nowrap;">CAN-FD</td><td style="white-space: nowrap;">5</td><td>AM67 片内 4 × MCAN（MCU ×2 + MAIN ×2）+ SPI 控制器 MCP2518FDT ×1。框图收发器为 TCAN1042 ×4，连接器为 ×5，收发器数量与连接器数量不一致，定稿前以原理图为准</td></tr>
    <tr><td style="white-space: nowrap;">现场总线</td><td style="white-space: nowrap;">RS485</td><td style="white-space: nowrap;">8</td><td>8 路 UART（WAKEUP ×1 + MCU ×1 + SoC ×6）经 SN65HVD1176 ×8 引出。处理器共 9 路 UART</td></tr>
    <tr><td style="white-space: nowrap;">高速接口</td><td style="white-space: nowrap;">PCIe</td><td style="white-space: nowrap;">1 lane</td><td>Gen3（8 GT/s，可协商 Gen2/Gen1），接 M.2 M-key NVMe。与 USB 3.1 Gen1、SGMII 合用 SerDes</td></tr>
    <tr><td style="white-space: nowrap;">高速接口</td><td style="white-space: nowrap;">USB 2.0</td><td style="white-space: nowrap;">1</td><td>Host / Device / DRD。miniPCIe 4G 位预留，走 USB 2.0</td></tr>
    <tr><td style="white-space: nowrap;">高速接口</td><td style="white-space: nowrap;">USB 3.1 Gen1</td><td style="white-space: nowrap;">1</td><td>SuperSpeed 5 Gb/s，与 PCIe、SGMII 合用 SerDes</td></tr>
    <tr><td style="white-space: nowrap;">存储</td><td style="white-space: nowrap;">eMMC</td><td style="white-space: nowrap;">1</td><td>板上 8 GB，eMMC 5.1，8-bit，最高 HS400</td></tr>
    <tr><td style="white-space: nowrap;">存储</td><td style="white-space: nowrap;">SD</td><td style="white-space: nowrap;">1</td><td>MMC1，SD 3.0 / SDIO 3.0，4-bit，最高 UHS-I</td></tr>
    <tr><td style="white-space: nowrap;">存储</td><td style="white-space: nowrap;">SDIO</td><td style="white-space: nowrap;">1</td><td>MMC2，框图接 Wi-Fi / BT 模块</td></tr>
    <tr><td style="white-space: nowrap;">低速接口</td><td style="white-space: nowrap;">SPI</td><td style="white-space: nowrap;">2</td><td>每路双片选。一路接 MCP2518FDT，一路框图标为预留可扩展。处理器片内为 5 路 SPI</td></tr>
    <tr><td style="white-space: nowrap;">低速接口</td><td style="white-space: nowrap;">I2C</td><td style="white-space: nowrap;">3</td><td>含 RTC 与 LVDS 连接器。处理器片内为 7 路</td></tr>
    <tr><td style="white-space: nowrap;">低速接口</td><td style="white-space: nowrap;">UART</td><td style="white-space: nowrap;">9</td><td>处理器数量。其中 8 路在框图中转为 RS485</td></tr>
    <tr><td style="white-space: nowrap;">低速接口</td><td style="white-space: nowrap;">DI / DO</td><td style="white-space: nowrap;">8 / 8</td><td>GPIO ×16，经光耦隔离。隔离器件型号在框图中未定。规格表另写 GPIO 30+；处理器最多约 147 个 GPIO，与其他接口复用</td></tr>
    <tr><td style="white-space: nowrap;">音频</td><td style="white-space: nowrap;">McASP</td><td style="white-space: nowrap;">1</td><td>框图接 Wi-Fi / BT 模块</td></tr>
    <tr><td style="white-space: nowrap;">扩展</td><td style="white-space: nowrap;">M.2 M-key</td><td style="white-space: nowrap;">1</td><td>NVMe SSD，PCIe 3.0 ×1</td></tr>
    <tr><td style="white-space: nowrap;">扩展</td><td style="white-space: nowrap;">miniPCIe</td><td style="white-space: nowrap;">1</td><td>4G 模块位，预留，USB 2.0</td></tr>
    <tr><td style="white-space: nowrap;">扩展</td><td style="white-space: nowrap;">Wi-Fi / BT</td><td style="white-space: nowrap;">1</td><td>框图有模块位，接 MMC2 与 McASP。源稿规格表未列为标配</td></tr>
  </tbody>
</table>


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
    <tr><td colspan="2"><span style="color: green;"><strong>操作系统</strong></span></td></tr>
    <tr><td style="white-space: nowrap;">操作系统</td><td>Debian 13 Trixie</td></tr>
    <tr><td style="white-space: nowrap;">内核</td><td>6.12.17</td></tr>
  </tbody>
</table>


<div style="page-break-after: always;"></div>



# <span style="color: green;">5. 连接器与订购信息</span>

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
    <tr><td style="white-space: nowrap;">推荐底板连接器</td><td>61082-161402PLF ×2（配合高度 5 mm）</td></tr>
  </tbody>
</table>

<div style="font-size: 12px; margin-top: 8px; line-height: 1.6;">
  <div>连接器特性：支持 12 Gb/s 信号速率；堆叠高度可选 5 / 9 / 13 / 17 mm；0.8 A/pin；-40 °C ~ +125 °C；100 次插拔。</div>
</div>

## <span style="color: green;">订购信息</span>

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
      <th style="white-space: nowrap;">型号</th>
      <th style="white-space: nowrap;">处理器</th>
      <th style="white-space: nowrap;">内存</th>
      <th style="white-space: nowrap;">存储</th>
      <th style="white-space: nowrap;">主频</th>
    </tr>
  </thead>
  <tbody>
    <tr><td style="white-space: nowrap;">Core6734</td><td style="white-space: nowrap;">TI AM6734</td><td style="white-space: nowrap;">1 GB LPDDR4</td><td style="white-space: nowrap;">8 GB eMMC</td><td style="white-space: nowrap;">最高 1.4 GHz</td></tr>
  </tbody>
</table>

<div style="font-size: 12px; margin-top: 8px; line-height: 1.6;">
  <div>内存可升级为 4 GB 或 8 GB，eMMC 可升级为 32 GB。</div>
</div>


## <span style="color: green;">6. 联系我们</span>

- **官网：** [映翰通官网](https://www.inhand.com.cn)
- **版权声明：** ©映翰通网络 保留所有权利
