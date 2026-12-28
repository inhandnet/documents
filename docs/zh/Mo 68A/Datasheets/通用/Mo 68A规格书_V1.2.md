<div style="width: 100%;height: 100%;background: url(images/68A.jpg); background-size: 100% 100%;">
  <div style="height:75%;">
    <div style="width:35%; padding: 40px 40px">
      <img src="images/logo.png" alt="logo" />
    </div>
    <div style="font-size: 28px; font-weight: bold; color:#000;text-align: center; margin-bottom: 60px;">
      拥抱边缘 AI，赋能智能视觉
    </div>
  </div>
  <div style="padding-left: 40px;">
    <div style="font-size: 40px; font-weight: bold; color:#000;margin-bottom: 30px;">
      Mo 68A AI 单板计算机
    </div>
    <div style="text-align: center;">
      <div style="display: flex; flex-wrap: wrap; gap: 16px; ">
        <div style="width: 200px;background-color: #4CAF50; color: white; padding: 8px 8px; border-radius: 6px; font-size: 18px;">· 开放 SDK</div>
        <div style="width: 200px;background-color: #4CAF50; color: white; padding: 8px 8px; border-radius: 6px; font-size: 18px;">· Linux 发行版</div>
      </div>
      <div style="display: flex; flex-wrap: wrap; gap: 16px;margin-top:16px">
        <div style="width: 200px;background-color: #4CAF50; color: white; padding: 8px 8px; border-radius: 6px; font-size: 18px;">· HAT 扩展接口</div>
        <div style="width: 200px;background-color: #4CAF50; color: white; padding: 8px 8px; border-radius: 6px; font-size: 18px; ">· 边缘 AI</div>
      </div>
    </div>
  </div>
</div>

<div style="page-break-after: always;"></div>

# <span style="color: green;">1. 产品概述</span>

**Mo 68A 是基于 TI TDA4VE88 SoC 的 8 TOPS 边缘 AI 单板计算机，采用兼容标准 SBC 外形规格，适用于 AI 视觉盒子、智能摄像头及边缘 AI 推理终端。**

**产品特点：**
- **边缘 AI：** 8 TOPS 端侧 AI 加速，TI TIDL 支持 TFLite / ONNX
- **视觉处理：** 两路 4-lane MIPI CSI-2，VPAC / DMPAC，4K@60fps 编解码
- **丰富接口：** 千兆以太网、PCIe 3.0、4 × USB 3.0、mini DP
- **SBC 兼容：** 标准外形，40-pin HAT 兼容，支持主流外壳配件
- **高级安全：** 安全启动、TrustZone、OP-TEE、硬件加密加速

## <span style="color: green;">核心技术指标</span>

| 技术指标      | 规格                                       |
|---------------|--------------------------------------------|
| AI 推理       | 8 TOPS，TI TIDL 支持 TFLite / ONNX 模型      |
| 视觉处理      | 两路 4-lane MIPI CSI-2 RX、VPAC / DMPAC，4K@60fps H.265 / H.264 硬件编解码 |
| 操作系统      | Debian 13 Trixie，Linux 6.12               |
| 网络          | 1 × 千兆以太网                             |
| 安全          | 安全启动，TrustZone，OP-TEE，AES-256       |
| 开发          | Python / C / C++，OpenCV，开放 SDK         |
| CPU           | 2 × Cortex-A72 @ 2.0 GHz                   |
| 内存          | LPDDR4 4 GB / 8 GB（默认）                 |
| 存储          | Micro SD                                   |
| 供电          | USB Type-C 5 V / 5 A DC，最大功耗 25 W      |
| 尺寸          | 85 × 56 mm                                 |
| 工作温度      | 0 ~ 50 ℃                                   |

# <span style="color: green;">2. 产品尺寸</span>

<div style="display: flex; align-items: end; flex-wrap: wrap; justify-content: space-between;row-gap: 16px;">
  <div style="width: 45%;">
    <img src="images/prod_1.png" width="100%" alt="正视图" />
    <div style="width: 100%; text-align: center; font-size: 12px;">正视图</div>
  </div>
  <div style="width: 45%;">
    <img src="images/prod_3.png" width="100%" alt="侧视图" />
    <div style="width: 100%; text-align: center; font-size: 12px;">侧视图</div>
  </div>
    <div style="width: 25%;">
    <img src="images/prod_2.png" width="100%" alt="接口图" />
    <div style="width: 100%; text-align: center; font-size: 12px;">接口图</div>
  </div>
  <div style="width: 45%;">
    <div>注意：</div>
    <div>1.所有尺寸单位为毫米（mm）。</div>
    <div>2.所有尺寸均为近似值，<span style="font-weight: bold;">仅供参考</span>。</div>
    <div>3.图示尺寸<span style="font-weight: bold;">不得用于生产加工</span>。</div>
    <div>4.尺寸需符合零件及制造公差要求。</div>
    <div>5.尺寸如有变更，恕不另行通知。</div>
  </div>
</div>


<div style="page-break-after: always;"></div>


# <span style="color: green;">3. 硬件规格</span>

| 类别/参数 | 规格 |
|--------------------------|------|
| <span style="color: green;">**硬件平台**</span> | |
| CPU | TI TDA4VE88，2 × Cortex-A72 @ 2.0 GHz |
| AI 加速器 | 2 × C7x DSP + 深度学习加速器，8 TOPS |
| ISP / 视觉 | On-chip ISP + VPAC（RGB-IR，WDR，LDC） |
| RAM | LPDDR4 4 GB / 8 GB（默认） |
| <span style="color: green;">**连接与接口**</span> | |
| 以太网 | 1 × 千兆以太网 |
| USB | 4 × USB 3.0 Type-A |
| PCIe | 1 × PCIe 3.0 |
| 显示 | 1 × mini DP，up to 2 × 4-lane MIPI DSI |
| 摄像头 | up to 2 × 4-lane MIPI CSI-2 |
| 音频 | I2S 经 40-pin 连接器引出 |
| 40-pin 连接器 | GPIO / I2C / I2S / SPI / UART / PCM，HAT-compatible |
| 风扇接口 | 1 × 4-pin 风扇接口（5 V，PWM，GND，TACH） |
| 按键 | 1 × 复位键 |
| 存储 | Micro SD |
| 调试串口 | 1 × TTL UART |
| LED | PWR，STATUS |
| <span style="color: green;">**安全性**</span> | |
| 安全启动 | 支持（ARM TrustZone + OP-TEE） |
| <span style="color: green;">**电源与功耗**</span> | |
| 输入电源 | USB Type-C 5 V / 5 A DC |
| 功耗 | 最大 25 W |
| <span style="color: green;">**机械规格**</span> | |
| 尺寸 | 85 × 56 mm |
| 重量 | 53 g |
| 结构形式 | PCB |
| 散热 | 主动风扇（可选） |
| <span style="color: green;">**其他**</span> | |
| RTC | 支持（带电池备份） |
| 看门狗 | 支持硬件看门狗 |
| <span style="color: green;">**环境**</span> | |
| 工作温度 | 0 ~ 50 ℃ |
| 存储温度 | -20 ~ 70 ℃ |

# <span style="color: green;">4. 软件规格</span>

| 类别/参数 | 规格 |
|--------------------------|------|
| <span style="color: green;">**操作系统**</span> | |
| 系统 | Debian 13 Trixie |
| 内核 | Linux Kernel 6.12 |
| <span style="color: green;">**AI 与视觉**</span> | |
| AI 运行时 | TI TIDL，支持 TFLite / ONNX |
| 视觉 SDK | TI EdgeAI SDK |
| 摄像头框架 | V4L2 |
| 显示框架 | DRM / KMS |
| <span style="color: green;">**网络特性**</span> | |
| IP 应用 | TCP / UDP，ICMP，DNS，DHCP |
| IP 路由 | 静态路由 |
| <span style="color: green;">**安全性**</span> | |
| 安全启动 | 支持 |
| TrustZone | 支持 |
| OP-TEE | 支持 |
| 加密加速器 | Hardware AES-256 |
| <span style="color: green;">**开发**</span> | |
| 编程语言 | Python，C / C++ |
| 库 | OpenCV，GStreamer，NumPy |
| 包管理器 | apt（Debian） |
| 开放 SDK | 支持客户自定义系统构建 |
| <span style="color: green;">**系统管理**</span> | |
| 远程访问 | SSH |
| 固件升级 | SD 卡烧录 |
| 调试 | UART 控制台 |


<div style="page-break-after: always;"></div>


# <span style="color: green;">5. 订购信息</span>

## <span style="color: green;">型号规则</span>

**型号模板：** Mo 68A-\<x\>-\<y\>

Mo 68A：基础型号

\<-x\>：内存

\<-y\>：MIPI 配置

## <span style="color: green;">产品型号</span>

| 产品系列 | 完整型号 | 内存 | MIPI 配置 |
|---------|-------|-----------|-----------|
| Mo 68A | Mo 68A-4G-DC | 4GB | DC：MIPI0 支持 DSI，MIPI1 支持 CSI |
| Mo 68A | Mo 68A-8G-DC | 8GB | DC：MIPI0 支持 DSI，MIPI1 支持 CSI |

**示例**<br/>
型号：Mo 68A-8G-DC<br/>
“Mo 68A” 为基础型号。<br/>
“-8G” 代表 8 GB 内存。<br/>
“-DC” 代表 MIPI0 支持 DSI，MIPI1 支持 CSI。

## <span style="color: green;">SKU 型号与包装清单</span>

| 产品系列 | 完整型号 | 标准包装 | 可选配件 |
|---------|---------|---------|---------|
| Mo 68A | Mo 68A-4G-DC | 电源适配器 ×1、AC 插头 ×1、MicroSD 卡 ×1、USB 串口线 ×1、RTC 电池 ×1、显示转换线 ×1 | IMX219 相机 ×1 |
| Mo 68A | Mo 68A-8G-DC | 电源适配器 ×1、AC 插头 ×1、MicroSD 卡 ×1、USB 串口线 ×1、RTC 电池 ×1、显示转换线 ×1 | IMX219 相机 ×1 |

# <span style="color: green;">6. 联系我们</span>

- **官网：** [映翰通官网](https://www.inhand.com.cn)
- **版权声明：** ©映翰通网络 保留所有权利
