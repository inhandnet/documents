<div style="width: 100%;height: 100%;background: url(images/product.png); background-size: 100% 100%;">
  <div style="height:75%;">
    <div style="width:35%; padding: 40px 40px">
      <img src="images/logo.png" alt="logo" />
    </div>
    <div style="font-size: 28px; font-weight: bold; color:#000;text-align: center; margin-bottom: 60px;">
      多相机硬件同步，赋能边缘视觉
    </div>
  </div>
  <div style="padding-left: 40px;">
    <div style="font-size: 40px; font-weight: bold; color:#000;margin-bottom: 30px;">
      Mo 88S AI 单板计算机
    </div>
    <div style="text-align: center;">
      <div style="display: flex; flex-wrap: wrap; gap: 16px; ">
        <div style="width: 200px;background-color: #4CAF50; color: white; padding: 8px 8px; border-radius: 6px; font-size: 18px;">· 多相机同步采集</div>
        <div style="width: 200px;background-color: #4CAF50; color: white; padding: 8px 8px; border-radius: 6px; font-size: 18px;">· 具身智能数采</div>
      </div>
      <div style="display: flex; flex-wrap: wrap; gap: 16px;margin-top:16px">
        <div style="width: 200px;background-color: #4CAF50; color: white; padding: 8px 8px; border-radius: 6px; font-size: 18px;">· 便携边缘终端</div>
        <div style="width: 200px;background-color: #4CAF50; color: white; padding: 8px 8px; border-radius: 6px; font-size: 18px; ">· 端侧AI推理</div>
      </div>
    </div>
  </div>
</div>

<div style="page-break-after: always;"></div>

# <span style="color: green;">1. 产品概述</span>

**Mo 88S 是基于 RK3588S2 的 6 TOPS 边缘 AI 单板计算机，板载 GMSL2 解串器与同步 MCU，用于多相机同步采集与便携边缘推理。**

**产品定位：** 多相机硬件同步，赋能边缘视觉

**产品特点：**
- **AI 加速:** 6 TOPS NPU，8 核（4 × A76 + 4 × A55）
- **多相机接入:** 1 × GMSL2 同轴供电，另有 1 × 4-lane MIPI
- **硬件同步:** MCU 帧级触发与时间戳，Type-C 同步时钟
- **灵活供电:** Type-C PD 或 2S 锂电池，电量监测与低电保护
- **安全稳定:** 安全启动、签名升级、只读分区、外部看门狗

## <span style="color: green;">核心技术指标</span>

| 技术指标 | 规格 |
|----------|------|
| AI 推理 | 6 TOPS（NPU） |
| 操作系统 | Debian 12（Linux 6.1） |
| Wi-Fi | Wi-Fi 6（802.11ax），双频 2.4/5 GHz |
| 蓝牙 | 蓝牙 5.0（BLE） |
| AI 框架 | RKNN，支持 ONNX / TFLite / PyTorch |
| 摄像头 | 1 × GMSL2 同轴，1 × 4-lane MIPI CSI-2 |
| 尺寸 | 100 × 65 mm |
| 重量 | 待定 |
| 供电 | USB Type-C PD 或 2S 锂电池 |
| 功耗 | 20W（MAX） |
| 工作温度 | 0 ~ 40 ℃ |
| 内存 | LPDDR4X 8GB |

# <span style="color: green;">2. 产品尺寸</span>

<div style="display: flex; flex-wrap: wrap; justify-content: space-between; align-items: flex-end; row-gap: 8px;">
  <div style="width: 48%; text-align: center;">
    <img src="images/prod_1.png" alt="正视图" style="max-width: 100%; max-height: 200px; width: auto; height: auto;" />
    <div style="font-size: 12px;">正视图</div>
  </div>
  <div style="width: 48%; text-align: center;">
    <img src="images/prod_2.png" alt="背视图" style="max-width: 100%; max-height: 200px; width: auto; height: auto;" />
    <div style="font-size: 12px;">背视图</div>
  </div>
  <div style="width: 48%; text-align: center;">
    <img src="images/prod_3.png" alt="侧视图" style="max-width: 100%; max-height: 200px; width: auto; height: auto;" />
    <div style="font-size: 12px;">侧视图</div>
  </div>
  <div style="width: 48%; text-align: center;">
    <img src="images/prod_4.png" alt="接口图" style="max-width: 100%; max-height: 200px; width: auto; height: auto; display: block; margin-left: auto; margin-right: auto;" />
    <div style="font-size: 12px;">接口图</div>
  </div>
</div>

<div style="margin-top: 16px;">
  <div>注意：</div>
  <div>1.所有尺寸单位为毫米（mm）。</div>
  <div>2.所有尺寸均为近似值，<span style="font-weight: bold;">仅供参考</span>。</div>
  <div>3.图示尺寸<span style="font-weight: bold;">不得用于生产加工</span>。</div>
  <div>4.尺寸需符合零件及制造公差要求。</div>
  <div>5.尺寸如有变更，恕不另行通知。</div>
</div>


<div style="page-break-after: always;"></div>


# <span style="color: green;">3. 硬件规格</span>

| 类别/参数 | 规格 |
|-----------|------|
| <span style="color: green;">**硬件平台**</span> | |
| 处理器 | Rockchip RK3588S2，4 × Cortex-A76 @ 2.2 GHz + 4 × Cortex-A55 @ 1.8 GHz |
| GPU | Mali-G610 MP4 |
| AI 加速器 | NPU，6 TOPS |
| ISP / 视频 | 4800 万像素 ISP；H.265 / H.264 硬件编解码（解码最高 8K@60，编码最高 8K@30） |
| 内存 | LPDDR4X 8 GB |
| 存储 | 64 GB eMMC |
| MCU | 独立 MCU：相机触发、同步时钟输出、外部看门狗 |
| <span style="color: green;">**连接与联网**</span> | |
| USB | 1 × USB Type-C（USB 3.0 双角色、PD 供电输入、SBU 同步时钟输出） |
| 显示 | 1 × Micro HDMI |
| 摄像头 | 1 × GMSL2 同轴（MCX，6 Gbps，12 V 同轴供电）；1 × 4-lane MIPI CSI-2（30-pin FPC） |
| 相机同步 | MCU 硬件触发（两路相机均支持），帧级触发时间戳 |
| 音频 | 2 × 喇叭输出（D 类，4 Ω） |
| 存储卡 | Micro SD |
| 扩展接口 | 1 × 扩展模块接口（UART、1PPS、3.3 V） |
| 调试串口 | 1 × TTL UART |
| 风扇接口 | 1 × 4-pin PWM 风扇接口 |
| 按键 | 按键板接口（12-pin FPC）：电源键 + 3 个功能键 |
| LED | MCU 状态灯，USER（按键板） |
| <span style="color: green;">**无线**</span> | |
| Wi-Fi | Wi-Fi 6（802.11ax），双频 2.4 / 5 GHz，2 × 2 MIMO |
| 蓝牙 | 蓝牙 5.0（BLE） |
| 天线接口 | Wi-Fi / BLE：2 × IPEX 外接天线座 |
| <span style="color: green;">**安全性**</span> | |
| 安全启动 | 支持 |
| <span style="color: green;">**电源**</span> | |
| 输入电源 | USB Type-C PD：优先 15 V，兼容 5 / 9 / 12 V |
| 电池输入 | 2S 锂电池（6.0 ~ 8.4 V），带 NTC，板上不充电 |
| 功耗 | 20 W（MAX，不含外接相机） |
| <span style="color: green;">**机械特性**</span> | |
| 尺寸 (W × D) | 100 × 65 mm |
| 重量 | 待定 |
| 外壳 | PCB |
| 散热 | 散热器 + 主动风扇 |
| <span style="color: green;">**其他**</span> | |
| RTC | 支持（带电池备份） |
| 看门狗 | MCU 外部硬件看门狗 |
| <span style="color: green;">**环境**</span> | |
| 工作温度 | 0 °C ~ 40 °C |
| 存储温度 | -20 °C ~ 70 °C |

# <span style="color: green;">4. 软件规格</span>

| 类别/参数 | 规格 |
|-----------|------|
| <span style="color: green;">**操作系统**</span> | |
| 系统 | Debian 12 Bookworm |
| 内核 | Linux Kernel 6.1 |
| <span style="color: green;">**AI 与视觉**</span> | |
| AI 运行时 | RKNN，支持 ONNX / TFLite / PyTorch |
| 采集 SDK | 多路相机取流与录制，帧级触发时间戳 |
| 摄像头框架 | V4L2 |
| 显示框架 | DRM / KMS |
| <span style="color: green;">**网络协议**</span> | |
| IP 应用 | TCP/UDP，ICMP，DNS，DHCP |
| Wi-Fi 配网 | 手机蓝牙配网 |
| <span style="color: green;">**安全性**</span> | |
| 安全启动 | 支持 |
| 升级包签名 | 安装前校验签名 |
| 系统保护 | 只读系统分区 |
| <span style="color: green;">**开发**</span> | |
| 语言 | Python，C/C++ |
| 库 | OpenCV，GStreamer |
| 包管理器 | apt（Debian） |
| <span style="color: green;">**系统管理**</span> | |
| 远程访问 | SSH |
| 固件升级 | 签名整包 / OTA 升级包；USB 烧录 |
| 恢复出厂 | 支持 |
| 调试 | UART 控制台，adb |

# <span style="color: green;">5. 订购信息</span>

## <span style="color: green;">型号规则</span>

**Model code:** Mo 88S-\<DRAM\>

\<DRAM\>: 内存

## <span style="color: green;">产品型号</span>

| 型号 | 区域 | \<DRAM\>: 内存 |
|------|------|----------------|
| Mo 88S-8G | — | 8 GB |

示例：Mo 88S-8G 配备 8 GB 内存、64 GB eMMC 的 Mo 88S 主板。

# <span style="color: green;">6. 联系我们</span>

- **官网：** [映翰通官网](https://www.inhand.com.cn)
- **版权声明：** ©映翰通网络 保留所有权利
