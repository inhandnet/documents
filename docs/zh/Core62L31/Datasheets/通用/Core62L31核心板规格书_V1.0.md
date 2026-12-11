<div style="width: 100%;height: 100%;background: url(images/封面图.png); background-size: 100% 100%;">
  <div style="height:75%;">
    <div style="width:35%; padding: 40px 40px">
      <img src="images/logo.png" alt="logo" />
    </div>
    <div style="font-size: 28px; font-weight: bold; color:#000;text-align: center; margin-bottom: 60px;">
      低功耗高性价比核心板，为嵌入式赋能
    </div>
  </div>
  <div style="padding-left: 40px;">
    <div style="font-size: 40px; font-weight: bold; color:#000;margin-bottom: 30px;">
      Core62L31 核心板
    </div>
    <div style="text-align: center;">
      <div style="display: flex; flex-wrap: wrap; gap: 16px; ">
        <div style="width: 200px;background-color: #4CAF50; color: white; padding: 8px 8px; border-radius: 6px; font-size: 18px;">· 低功耗</div>
        <div style="width: 200px;background-color: #4CAF50; color: white; padding: 8px 8px; border-radius: 6px; font-size: 18px;">· 高性价比</div>
      </div>
      <div style="display: flex; flex-wrap: wrap; gap: 16px;margin-top:16px">
        <div style="width: 200px;background-color: #4CAF50; color: white; padding: 8px 8px; border-radius: 6px; font-size: 18px;">· 安全启动</div>
        <div style="width: 200px;background-color: #4CAF50; color: white; padding: 8px 8px; border-radius: 6px; font-size: 18px;">· 接口丰富</div>
      </div>
    </div>
  </div>
</div>

<div style="page-break-after: always;"></div>

# <span style="color: green;">1. 产品概述</span>

**Core62L31 是基于 TI AM62L 系列的低功耗高性价比核心板，SoC 采用 BGA 封装，面向 HMI 人机交互、工业控制与边缘网关。**

**产品特点：**
- **系统配置:** 单核 Arm Cortex-A53 @ 1.25 GHz，可扩展双核；1 GB DDR4 / 8 GB eMMC 5.1，容量可升级
- **显示:** 1 × MIPI DSI（4-lane）。框图经 DSI 转 LVDS 接显示
- **工业接口:** 2 × RGMII/RMII、CAN-FD ×3、UART ×8、I²C ×4、SPI ×4、GPIO 20+
- **扩展与安全:** USB 2.0 ×2、MMC ×2，ADC ×4；支持安全启动
- **结构供电:** 45 mm × 40 mm，2 × HRS DF40（共 200 pin），3.3 V / 1 A


## <span style="color: green;">原理框图</span>

<div style="display: flex; justify-content: center; margin: 12px 0;">
  <div style="width: 96%;">
    <img src="images/block_diagram.png" alt="Core62L31 原理框图" style="width: 100%;" />
  </div>
</div>

<div style="font-size: 12px; line-height: 1.6;">
  现场设备经 CAN-FD、UART、GPIO、ADC 接入 Core62L31，再经 RGMII 网络或 DSI 显示输出。
</div>

## <span style="color: green;">典型应用</span>

- **HMI 人机交互:** 嵌入式显示与交互终端
- **工业控制:** 经 CAN-FD、UART 接入现场控制器与传感器
- **边缘网关:** 多设备互联，经 RGMII 接入网络

# <span style="color: green;">2. 产品尺寸</span>

- 核心板尺寸：45 mm × 40 mm
- 2 × HRS DF40 0.4 mm 板对板连接器，每个 2 × 100 pin，板上共 200 pin

<div style="display: flex; align-items: center; justify-content: space-between; gap: 24px; margin: 16px 0;">
  <div style="width: 58%;">
    <img src="images/尺寸图.png" alt="Core62L31 产品尺寸图" style="width: 100%;" />
  </div>
  <div style="width: 38%; font-size: 12px; line-height: 1.8;">
    <div>注意：</div>
    <div>1. 所有尺寸单位为毫米（mm）。</div>
    <div>2. 所有尺寸均为近似值，<span style="font-weight: bold;">仅供参考</span>。</div>
    <div>3. 图示尺寸<span style="font-weight: bold;">不得用于生产或加工</span>。</div>
    <div>4. 尺寸图另标 40 mm 与 35 mm，未注明含义。外形以 45 mm × 40 mm 为准，细节以正式机械图纸与制造公差为准。</div>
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
    <tr><td style="white-space: nowrap;">SoC</td><td>TI AM62L31，BGA 封装</td></tr>
    <tr><td style="white-space: nowrap;">CPU</td><td>单核 Arm Cortex-A53 @ 1.25 GHz，支持扩展为双核版本。封面特点卡写「双核 Cortex-A53 + Cortex-R5F」，与规格表及订购信息不一致，不列为标配</td></tr>
    <tr><td style="white-space: nowrap;">内存</td><td>1 GB DDR4，支持升级。源稿未给出升级后的容量</td></tr>
    <tr><td style="white-space: nowrap;">存储</td><td>8 GB eMMC 5.1，支持升级。源稿未给出升级后的容量</td></tr>
    <tr><td colspan="2"><span style="color: green;"><strong>电源</strong></span></td></tr>
    <tr><td style="white-space: nowrap;">电源输入</td><td>3.3 V / 1 A</td></tr>
    <tr><td style="white-space: nowrap;">电源架构</td><td>框图 PMIC 为 TPS6521402</td></tr>
    <tr><td colspan="2"><span style="color: green;"><strong>安全</strong></span></td></tr>
    <tr><td style="white-space: nowrap;">安全启动</td><td>支持</td></tr>
    <tr><td colspan="2"><span style="color: green;"><strong>机械</strong></span></td></tr>
    <tr><td style="white-space: nowrap;">尺寸</td><td>45 mm × 40 mm</td></tr>
    <tr><td style="white-space: nowrap;">连接器</td><td>2 × HRS DF40 0.4 mm（2 × 100 pin），共 200 pin</td></tr>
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
    <tr><td style="white-space: nowrap;">网络</td><td style="white-space: nowrap;">RGMII / RMII</td><td style="white-space: nowrap;">2</td><td>规格表为 2 × RGMII/RMII。框图经 FE PHY 与变压器接到 2 × RJ45 10/100M</td></tr>
    <tr><td style="white-space: nowrap;">显示</td><td style="white-space: nowrap;">MIPI DSI</td><td style="white-space: nowrap;">1</td><td>4-lane。框图经 DSI-to-LVDS 接到 LVDS 连接器，LVDS 不是第二路原生显示</td></tr>
    <tr><td style="white-space: nowrap;">高速接口</td><td style="white-space: nowrap;">USB 2.0</td><td style="white-space: nowrap;">2</td><td>框图接到 miniPCIe / 4G 模块位。规格表未将该模块列为标配</td></tr>
    <tr><td style="white-space: nowrap;">存储</td><td style="white-space: nowrap;">MMC</td><td style="white-space: nowrap;">2</td><td>兼容 eMMC 5.1、SD 3.0 与 SDIO 3.0。板上 8 GB eMMC。框图将接口接到 SD 卡槽与 Wi-Fi / BT 模块</td></tr>
    <tr><td style="white-space: nowrap;">现场总线</td><td style="white-space: nowrap;">CAN-FD</td><td style="white-space: nowrap;">3</td><td>框图为 MCAN ×3，接到 CAN 连接器 ×3</td></tr>
    <tr><td style="white-space: nowrap;">低速接口</td><td style="white-space: nowrap;">UART</td><td style="white-space: nowrap;">8</td><td>框图接到 UART 连接器 ×8</td></tr>
    <tr><td style="white-space: nowrap;">低速接口</td><td style="white-space: nowrap;">SPI</td><td style="white-space: nowrap;">4</td><td>框图接到 SPI 连接器 ×4</td></tr>
    <tr><td style="white-space: nowrap;">低速接口</td><td style="white-space: nowrap;">I²C</td><td style="white-space: nowrap;">4</td><td>框图接到 I²C 连接器 ×4</td></tr>
    <tr><td style="white-space: nowrap;">低速接口</td><td style="white-space: nowrap;">GPIO</td><td style="white-space: nowrap;">20+</td><td>框图接到 GPIO 连接器</td></tr>
    <tr><td style="white-space: nowrap;">模拟</td><td style="white-space: nowrap;">ADC</td><td style="white-space: nowrap;">4</td><td>框图接到模拟输入 ×4</td></tr>
    <tr><td style="white-space: nowrap;">音频</td><td style="white-space: nowrap;">McASP</td><td style="white-space: nowrap;">3</td><td>框图接到 Audio Codec</td></tr>
    <tr><td style="white-space: nowrap;">控制</td><td style="white-space: nowrap;">ePWM</td><td style="white-space: nowrap;">3</td><td>框图接到 PWM 输出连接器 ×3</td></tr>
    <tr><td style="white-space: nowrap;">控制</td><td style="white-space: nowrap;">eCAP</td><td style="white-space: nowrap;">3</td><td>框图接到捕获输入连接器 ×3</td></tr>
    <tr><td style="white-space: nowrap;">控制</td><td style="white-space: nowrap;">eQEP</td><td style="white-space: nowrap;">3</td><td>框图接到编码器连接器 ×3</td></tr>
    <tr><td style="white-space: nowrap;">扩展</td><td style="white-space: nowrap;">Wi-Fi / BT</td><td style="white-space: nowrap;">—</td><td>框图有模块位，接 SDIO。规格表未列为标配</td></tr>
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
    <tr><td style="white-space: nowrap;">操作系统</td><td>TI Processor SDK Linux</td></tr>
    <tr><td style="white-space: nowrap;">内核</td><td>6.18.38</td></tr>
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
    <tr><td style="white-space: nowrap;">核心板连接器</td><td>HRS DF40C-100DP-0.4V ×2（0.4 mm，2 × 100 pin）</td></tr>
    <tr><td style="white-space: nowrap;">推荐底板连接器</td><td>DF40HC(3.0)-100DS-0.4V ×2（配合高度 3 mm）</td></tr>
  </tbody>
</table>

## <span style="color: green;">订购信息</span>

<table style="width: 100%; table-layout: fixed;">
  <colgroup>
    <col style="width: 18%;">
    <col style="width: 28%;">
    <col style="width: 18%;">
    <col style="width: 22%;">
    <col style="width: 14%;">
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
    <tr><td style="white-space: nowrap;">Core62L31</td><td>TI AM62L31，单核 Cortex-A53</td><td style="white-space: nowrap;">1 GB DDR4</td><td style="white-space: nowrap;">8 GB eMMC 5.1</td><td style="white-space: nowrap;">1.25 GHz</td></tr>
  </tbody>
</table>



# <span style="color: green;">6. 联系我们</span>

- **官网：** [映翰通官网](https://www.inhand.com.cn)
- **版权声明：** ©映翰通网络 保留所有权利
