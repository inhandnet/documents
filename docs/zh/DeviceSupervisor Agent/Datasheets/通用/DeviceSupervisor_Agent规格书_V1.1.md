<div style="position: relative; width: 100%; height: 100%;">
<img src="images/DSA规格书封面.jpg" alt="DeviceSupervisor Agent 封面图" style="position: absolute; top: 0; left: 0; width: 100%; height: 100%; z-index: 0;" />
<div style="position: relative; height: 75%; z-index: 1;">
<div style="font-size: 40px; font-weight: bold; color:#000; padding-left: 40px; padding-top: 40px;">
DeviceSupervisor™ Agent (DSA)
</div>
<div style="font-size: 28px; font-weight: bold; color:#000; padding-left: 40px; margin-top: 16px;">
工业边缘代理软件 · 产品数据手册
</div>
<div style="font-size: 16px; color:#000; padding-left: 40px; margin-top: 20px; line-height: 1.8;">
<div><strong>版本</strong>：V1.1</div>
<div><strong>基于软件版本</strong>：DSA V3.1.10</div>
<div><strong>发布日期</strong>：2026年9月</div>
<div><strong>供应商</strong>：InHand Networks</div>
</div>
</div>
</div>

<div style="page-break-after: always;"></div>

<style>
/* DSA pagination: keep the heading and its table as one print block. */
.dsa-keep {
  page-break-inside: avoid !important;
  break-inside: avoid !important;
}
h2, h3, h4 {
  page-break-after: avoid !important;
  break-after: avoid-page !important;
}
table, tr {
  page-break-inside: avoid !important;
  break-inside: avoid !important;
}
thead {
  display: table-header-group;
}
/* Use more of the printable page while keeping the font size unchanged. */
.dsa-keep table {
  margin-top: 6px !important;
  margin-bottom: 8px !important;
}
.dsa-keep th,
.dsa-keep td {
  padding-top: 5px !important;
  padding-bottom: 5px !important;
  line-height: 1.4 !important;
}
/* Reduce vertical whitespace only for the selected combined blocks. */
.dsa-tight h2,
.dsa-tight h3 {
  margin-top: 12px !important;
  margin-bottom: 8px !important;
}
.dsa-tight p {
  margin-top: 6px !important;
  margin-bottom: 6px !important;
}
/* Hide any horizontal rule inserted by the Markdown renderer. */
hr {
  display: none !important;
  border: 0 !important;
  height: 0 !important;
  margin: 0 !important;
  padding: 0 !important;
}
.dsa-tight th,
.dsa-tight td {
  padding-top: 3px !important;
  padding-bottom: 3px !important;
  line-height: 1.3 !important;
}
/* The longest PLC table must fit on a single A4 content page. */
.dsa-compact-table th,
.dsa-compact-table td {
  padding-top: 4px !important;
  padding-bottom: 4px !important;
  line-height: 1.3 !important;
}
/* Architecture: use the available page height; keep the module names on one line. */
.dsa-architecture table {
  table-layout: fixed !important;
  width: 100% !important;
}
.dsa-architecture th:first-child,
.dsa-architecture td:first-child { width: 29% !important; }
.dsa-architecture th,
.dsa-architecture td {
  padding-left: 6px !important;
  padding-right: 6px !important;
}
/* Two northbound tables fit together by using compact typography and deliberate columns. */
.dsa-dense table {
  table-layout: fixed !important;
  width: 100% !important;
  margin-top: 4px !important;
  margin-bottom: 6px !important;
}
.dsa-dense th,
.dsa-dense td {
  font-size: 94% !important;
  line-height: 1.18 !important;
  padding: 2px 6px !important;
  overflow-wrap: anywhere;
}
.dsa-northbound table:nth-of-type(1) th:nth-child(1),
.dsa-northbound table:nth-of-type(1) td:nth-child(1) { width: 32% !important; }
.dsa-northbound table:nth-of-type(1) th:nth-child(2),
.dsa-northbound table:nth-of-type(1) td:nth-child(2) { width: 18% !important; }
.dsa-northbound table:nth-of-type(2) th:nth-child(1),
.dsa-northbound table:nth-of-type(2) td:nth-child(1) { width: 39% !important; }
.dsa-northbound table:nth-of-type(2) th:nth-child(2),
.dsa-northbound table:nth-of-type(2) td:nth-child(2) { width: 14% !important; }
/* Storage/data-management tables remain separate keep-together blocks. */
.dsa-data-type th:first-child,
.dsa-data-type td:first-child { width: 23% !important; }
.dsa-alarm th:first-child,
.dsa-alarm td:first-child { width: 25% !important; }
.dsa-storage th:nth-child(1),
.dsa-storage td:nth-child(1) { width: 29% !important; }
.dsa-storage th:nth-child(2),
.dsa-storage td:nth-child(2) { width: 47% !important; }
/* Compact trigger-mode table so section 7.1 can use remaining space after section 6. */
.dsa-trigger th:first-child,
.dsa-trigger td:first-child { width: 25% !important; }
.dsa-trigger h2,
.dsa-trigger h3 {
  margin-top: 8px !important;
  margin-bottom: 5px !important;
}
.dsa-trigger th,
.dsa-trigger td {
  padding-top: 2px !important;
  padding-bottom: 2px !important;
}

/* Print layout refinement: use space efficiently without reducing the body font. */
h2 {
  margin-top: 16px !important;
  margin-bottom: 9px !important;
}
h3, h4 {
  margin-top: 12px !important;
  margin-bottom: 7px !important;
}
h2, h3, h4 {
  break-inside: avoid !important;
  page-break-inside: avoid !important;
}
p, li {
  orphans: 2;
  widows: 2;
}
.dsa-keep th,
.dsa-keep td {
  vertical-align: middle;
}
.dsa-keep table {
  page-break-before: avoid !important;
  break-before: avoid-page !important;
}
.dsa-tight h2,
.dsa-tight h3 {
  margin-top: 10px !important;
  margin-bottom: 6px !important;
}
.dsa-tight table {
  margin-top: 5px !important;
  margin-bottom: 6px !important;
}
/* Compact short lists so following sections can use the remaining page area. */
.dsa-list p,
.dsa-list ul,
.dsa-list ol {
  margin-top: 5px !important;
  margin-bottom: 6px !important;
}
.dsa-list li {
  margin-top: 0 !important;
  margin-bottom: 2px !important;
}
/* Feature table: shrink the index column and give feature names more room. */
.dsa-features table,
.dsa-plc table,
.dsa-performance table,
.dsa-support table {
  width: 100% !important;
  table-layout: fixed !important;
}
.dsa-features col:nth-child(1),
.dsa-features th:nth-child(1),
.dsa-features td:nth-child(1) {
  width: 8% !important;
  white-space: nowrap;
}
.dsa-features col:nth-child(2),
.dsa-features th:nth-child(2),
.dsa-features td:nth-child(2) {
  width: 23% !important;
}
.dsa-features th,
.dsa-features td,
.dsa-plc th,
.dsa-plc td {
  padding-left: 7px !important;
  padding-right: 7px !important;
  word-break: normal !important;
  overflow-wrap: break-word;
}
/* PLC brand names: leave space for complete brand words. */
.dsa-features col:nth-child(3) { width: 69% !important; }
.dsa-plc col:nth-child(2) { width: 76% !important; }
.dsa-plc col:first-child,
.dsa-plc th:first-child,
.dsa-plc td:first-child {
  width: 24% !important;
}
.dsa-plc th,
.dsa-plc td {
  padding-top: 3px !important;
  padding-bottom: 3px !important;
}
/* Sections 8 and 9: compact table/list boundaries, not type size. */
.dsa-data-type table,
.dsa-alarm table,
.dsa-storage table {
  margin-top: 3px !important;
  margin-bottom: 4px !important;
}
.dsa-data-type h3,
.dsa-alarm h3,
.dsa-storage h2,
.dsa-storage h3 {
  margin-top: 8px !important;
  margin-bottom: 5px !important;
}
.dsa-alarm p {
  margin-top: 4px !important;
  margin-bottom: 4px !important;
}
/* Performance data: keep numerical ranges and units on one line. */
.dsa-performance th,
.dsa-performance td {
  padding: 3px 7px !important;
  line-height: 1.3 !important;
  white-space: nowrap;
}
.dsa-performance col:first-child,
.dsa-performance th:first-child,
.dsa-performance td:first-child {
  width: 30% !important;
}
.dsa-performance col:last-child,
.dsa-performance th:last-child,
.dsa-performance td:last-child {
  width: 19% !important;
}
.dsa-performance blockquote {
  margin-top: 6px !important;
  margin-bottom: 6px !important;
}
.dsa-support col:first-child,
.dsa-support th:first-child,
.dsa-support td:first-child {
  width: 25% !important;
  white-space: nowrap;
}
.dsa-support th,
.dsa-support td {
  padding: 3px 7px !important;
  line-height: 1.3 !important;
}
</style>

## 1. 产品概述

**DeviceSupervisor™ Agent (DSA)** 是由 InHand Networks 开发的工业边缘代理软件，适用于 InHand IG 系列工业网关、EC 系列边缘计算机及 SGB 系列产品。通过“零代码/低代码”的方式，DSA 帮助客户在工业边缘侧快速部署以下能力：

- **南向数据采集** —— 一站式接入 80+ 种工业设备协议
- **北向协议转换** —— 通过标准工业协议将采集到的数据提供给上层系统
- **云平台集成** —— 实时向主流工业物联网云平台传输数据
- **边缘智能** —— 通过 Python 脚本在边缘侧实现数据过滤、聚合、告警和分析

DSA 提供低延迟数据接入管理和智能分析服务，帮助客户快速识别业务趋势，提高运营效率和可持续性。

### 1.1 产品定位

> **“一款集成式边缘代理软件，运行于兼容的 InHand 边缘硬件平台，原生深度支持中国工业协议，并通过零代码/低代码工作流交付。”**

<div class="dsa-keep" style="page-break-inside: avoid; break-inside: avoid;">

### 1.2 目标市场

| 行业 | 典型应用场景 |
|---|---|
| **智慧电力** | 变电站 SCADA/远动、抄表、DTU/FTU、光伏/储能监控 |
| **智慧能源** | BMS 电池管理、微电网协调、EMS 能源管理 |
| **智能制造** | PLC 数据采集、CNC 接入、设备 OEE 分析、工业云接入 |
| **楼宇自动化** | BACnet/Modbus 数据采集、HVAC 控制、电力监控 |
| **智慧环保** | HJ212 排放监测、污染源追踪、水务遥测 |
| **智慧水务** | 水表数据采集、SL651 水资源遥测、泵站远程运维 |
| **智慧交通** | 隧道监控、路侧设备接入、电动汽车充电站管理 |
| **石油与天然气** | 基于 Modbus/OPC UA 的罐区监控、油田数据采集 |

</div><!-- /dsa-keep -->


<div class="dsa-keep dsa-tight dsa-features" style="page-break-inside: avoid; break-inside: avoid;">

## 2. 核心功能

### 2.1 十大产品亮点

| 序号 | 功能 | 描述 |
|---|---|---|
| 1 | **丰富的南向协议库** | 支持 **80+ 种南向工业协议**，覆盖 PLC、CNC、机器人、SCADA、智能电表和传感器 |
| 2 | **全面的北向协议转换** | 支持 **10+ 种北向协议服务端**（Modbus / OPC UA / IEC 104 / BACnet / DNP3 / SNMP 等），降低上层系统集成复杂度 |
| 3 | **多云平台并发发布** | 同时支持 **AWS IoT、Azure IoT、阿里云 IoT、Siemens Insights Hub、InHand iSCADA / XEnergy**——一个网关可并行向多个云平台发布数据 |
| 4 | **轻量、灵活的部署方式** | 在 EC 系列产品上以 APP/插件形式安装/卸载；内存占用低，易于管理 |
| 5 | **Python 边缘智能** | 通过 **QuickFunction** 添加 Python 脚本，实现边缘侧数据过滤、格式转换、分析以及云到设备控制 |
| 6 | **100ms 高频采集** | 支持按控制器和按标签设置轮询间隔；关键数据最快可达 **100ms** 采集一次 |
| 7 | **海量标签扩展能力** | 单个网关最多支持 **190,000 个标签**（EC942 硬件）；支持多设备并发轮询 |
| 8 | **Excel 批量配置** | 支持通过 CSV/Excel 批量导入/导出设备和标签；提供设备模板，实现快速部署 |
| 9 | **本地历史存储 + 告警引擎** | 内置 SQLite 时序数据库；支持 5 级告警（通知/警告/轻微/严重/危急）；支持断电数据保护 |
| 10 | **实时通信诊断** | 南向控制器支持在线查看/下载通信报文，便于快速进行现场故障排查 |

</div><!-- /dsa-keep -->


<div class="dsa-keep dsa-tight dsa-architecture" style="page-break-inside: avoid; break-inside: avoid;">

## 3. 系统架构

DSA 采用分层模块化架构，由五个主要模块组成。下图以 IG / EC 平台为例（支持型号见第 11 章）：

<img src="images/DSA_Architecture_CN.png" alt="DSA 系统架构图" style="width:94%; height:auto; display:block; margin:4px auto 5px auto;" />

### 3.1 模块说明

| 模块 | 功能 |
|---|---|
| **① 南向数据采集** | 80+ 种协议驱动；支持以太网 / RS485 / RS232；支持多设备并发轮询 |
| **② DataHub** | 内部 MQTT 事件总线，用于数据映射、运算、分组、历史存储和告警 |
| **③ QuickFunction** | Python 脚本引擎，支持周期、消息和启动三种触发模式 |
| **④ 北向协议转换** | 支持 10+ 种北向服务端协议，可并发输出多种协议 |
| **⑤ 北向云服务** | 支持多云平台并发发布，包括 MQTT、Sparkplug B、阿里云、AWS、Azure 等 |

</div><!-- /dsa-keep -->


<div class="dsa-keep dsa-compact-table dsa-tight dsa-plc" style="page-break-inside: avoid; break-inside: avoid;">

## 4. 南向协议列表（80+）

### 4.1 PLC 协议（40+）

| 品牌 | 支持的协议 |
|---|---|
| **Rockwell / Allen-Bradley** | EtherNet/IP（CompactLogix / Micro / MicroLogix / 无连接模式）、SLC Net |
| **Siemens** | ISO on TCP（S200 / S200 Smart / S1200 / S1500）、PPI、基于 TCP 的 PPI、读取/写入（Fetch/Write） |
| **Mitsubishi** | FX Links（串口/TCP）、FX 串口协议（经 TCP 传输）、MC 1E/3E/3C、基于 TCP 的 MC 3C、MC R、Mitsubishi 编程端口 |
| **Omron** | C-Mode（串口/TCP）、EtherNet/IP CompactLogix、FINS TCP/UDP、HostLink（串口/TCP） |
| **Beckhoff** | ADS |
| **Delta** | Delta TCP、Delta 串口、Delta 串口 ASCII、Delta 串口协议（经 TCP 传输） |
| **FATEK** | FATEK 编程端口（串口/TCP） |
| **Fuji** | SPB（串口/TCP）、SPH Net |
| **General Electric** | SRTP |
| **Inovance** | Inovance 串口、Inovance TCP、Inovance 串口协议（经 TCP 传输） |
| **KEBA** | KEBA 套接字协议（KEBA Socket） |
| **Keyence** | KEYENCE MC 3E |
| **Panasonic** | Mewtocol（串口/TCP）、Panasonic MC 3E、Nano（串口/TCP） |
| **VIGOR** | VIGOR 串口、VIGOR 串口协议（经 TCP 传输） |
| **XINJE** | XINJE TCP（专用）、XINJE TCP（Modbus）、XINJE 串口、XINJE 串口协议（经 TCP 传输） |
| **Yokogawa** | Link TCP |
| **通用协议** | Modbus RTU / ASCII / TCP / 基于 TCP 的 RTU / RTU 从站、OPC DA、OPC UA、OPC UA PubSub、Euromap-63（注塑机）、Web API |

</div><!-- /dsa-keep -->

<div class="dsa-keep dsa-tight dsa-list" style="page-break-inside: avoid; break-inside: avoid;">

### 4.2 电力协议（中国电力标准）

- **DLT645-1997**（中国电能表标准）
- **DLT645-2007**（中国电能表标准）
- **DLT645-2007（基于 TCP 传输）**
- **DLT698**（新一代中国电能表标准）
- **DNP3 TCP / UDP / RTU**（北美主流协议）
- **IEC 101**（串行遥测/遥控）
- **IEC 103**（NR Electric 版本）
- **IEC 104**（以太网遥测/遥控）
- **IEC 61850**（数字化变电站 MMS 报文通信）

</div><!-- /dsa-keep -->

<div class="dsa-keep dsa-tight dsa-list" style="page-break-inside: avoid; break-inside: avoid;">

### 4.3 楼宇自动化协议

- **BACnet IP**
- **BACnet MS/TP**

</div><!-- /dsa-keep -->

<div class="dsa-keep dsa-tight dsa-list" style="page-break-inside: avoid; break-inside: avoid;">

### 4.4 CNC 与机器人

- **ABB 机器人**
- **EFORT 机器人**
- **FANUC 机器人**
- **FANUC CNC 0i**

</div><!-- /dsa-keep -->

<div class="dsa-keep dsa-tight dsa-list" style="page-break-inside: avoid; break-inside: avoid;">

### 4.5 环保与水务

- **HJ212-2005 串口协议**（中国环境保护标准）
- **HJ212-2017 串口协议**（中国环境保护标准）

</div><!-- /dsa-keep -->

<div class="dsa-keep dsa-tight dsa-list" style="page-break-inside: avoid; break-inside: avoid;">

### 4.6 仪表

- **CJT188-2004**（中国水表标准）

</div><!-- /dsa-keep -->

<div class="dsa-keep dsa-tight dsa-list" style="page-break-inside: avoid; break-inside: avoid;">

### 4.7 自定义协议

- **Easy COM** —— 串口自定义协议采集
- **Easy TCP** —— 以太网自定义协议采集
- **虚拟控制器（Virtual Controller）** —— 供脚本/第三方应用使用的虚拟控制器

</div><!-- /dsa-keep -->

<div class="dsa-keep dsa-tight dsa-dense dsa-northbound" style="page-break-inside: avoid; break-inside: avoid;">

## 5. 北向协议转换列表（10+）

通过标准工业协议将采集到的数据提供给上层系统（SCADA / DCS / HMI）：

| 北向协议 | 接口 | 描述 |
|---|---|---|
| **Modbus TCP 从站** | TCP | 标准 Modbus TCP 从站，供主站轮询 |
| **Modbus RTU 从站** | RS232/485 | 标准 Modbus RTU 从站 |
| **OPC UA 服务器** | TCP | 标准 OPC UA 服务器，供客户端轮询 |
| **IEC 104 服务器** | TCP | 同时支持 TCP 客户端和服务器模式 |
| **IEC 101 服务器** | RS232/485、TCP | 提供 RS232/RS485/TCP 透明传输 |
| **IEC 61850 服务器** | TCP | 支持具备报告功能的 IEC 61850 MMS 协议 |
| **BACnet IP 服务器** | UDP | 用于外部数据采集的 BACnet IP 协议 |
| **BACnet MS/TP 服务器** | RS232/485 | 用于外部数据采集的 BACnet MS/TP 协议 |
| **DNP3 远方终端站（Outstation）** | TCP/UDP | 同时支持 TCP 和 UDP |
| **SNMP 代理（Agent）** | UDP | 支持通过 SNMP 协议读取外部数据 |
| **SL651-2014** | TCP | 中国水利部标准；数据可转发至多个中心 |
| **HJ212 客户端（Client）** | TCP | 使用 HJ212-2017 协议将数据转发至多个中心 |


## 6. 北向云服务列表

| 云平台 | 类型 | 描述 |
|---|---|---|
| **标准 MQTT** | 通用 | 对接任意标准 MQTT 消息代理服务器 |
| **MQTT Sparkplug B** | 标准协议 | 基于 MQTT 3.1.1 构建的工业物联网数据传输规范 |
| **InHand iSCADA 云平台** | InHand | 与 InHand iSCADA 云平台深度集成 |
| **InHand XEnergy** | InHand | 与 InHand XEnergy 云平台深度集成 |
| **InHand XEnergy（IEC 104）** | InHand | 通过 IEC 104 协议对接 XEnergy |
| **阿里云 IoT** | 阿里巴巴 | 对接阿里云 IoT 平台 |
| **AWS IoT** | 亚马逊 | 对接 AWS IoT Core |
| **Azure IoT** | 微软 | 对接 Azure IoT Hub |
| **Siemens MindSphere（Insights Hub）** | 西门子 | 对接 Siemens MindSphere / Insights Hub |

</div><!-- /dsa-keep -->

<div class="dsa-keep dsa-tight dsa-dense dsa-trigger" style="page-break-inside: avoid; break-inside: avoid;">

## 7. 边缘计算能力（QuickFunction）

### 7.1 三种触发模式

| 触发模式 | 应用场景 |
|---|---|
| **周期触发** | 按固定时间间隔（秒/分钟/小时）执行；适用于定时数据处理、聚合和上报 |
| **本地订阅消息触发** | 订阅内部 MQTT 事件总线；收到消息时触发，适用于事件驱动工作流 |
| **启动触发** | DSA 启动时执行一次；适用于初始化任务 |

</div><!-- /dsa-keep -->

<div class="dsa-keep" style="page-break-inside: avoid; break-inside: avoid;">

### 7.2 QuickFunction API 参考

| API 类别 | 主要功能 |
|---|---|
| **数据发布** | 向云端发布测量点/告警/自定义数据（发布型 QuickFunction） |
| **数据写入** | 更新控制器测量点的数值（write） |
| **数据读取** | 获取控制器测量点数据（recall） |
| **全局参数** | 读取全局参数、控制器连接状态、云连接状态和全局配置 |
| **文件 I/O** | 在脚本中读取/写入文件 |
| **时序数据库** | LwTSDB 通用 API：insert / find / delete |
| **Sparkplug B** | 发布 NBIRTH / NDATA；订阅 NCMD |

</div><!-- /dsa-keep -->

<div class="dsa-keep" style="page-break-inside: avoid; break-inside: avoid;">

### 7.3 内部 MQTT 事件总线

| 参数 | EC 系列 | IG 系列 |
|---|---|---|
| MQTT Broker 地址 | 127.0.0.1 | 127.0.0.1 |
| 端口 | （Docker 网络） | 9009 |
| 南向读取主题 | `ds2/eventbus/south/read/{driverServiceId}` | 同上 |

</div><!-- /dsa-keep -->


<div class="dsa-keep" style="page-break-inside: avoid; break-inside: avoid;">

## 8. 数据管理能力

### 8.1 标签配置

| 功能 | 描述 |
|---|---|
| **控制器管理** | 添加/编辑/复制/删除/禁用/启用控制器 |
| **标签管理** | 添加/导入/导出/删除标签；支持 Excel 批量配置 |
| **设备模板** | 将常用设备配置保存为模板；一键部署相同配置的设备 |
| **数据映射与运算** | 数据类型转换、字节序调整、算术运算、数值映射 |
| **数据分组** | 按业务/场景对标签分组，便于上报和查询 |
| **实时通信报文** | 在线查看/下载南向控制器通信报文，用于运维故障排查 |

</div><!-- /dsa-keep -->

<div class="dsa-keep dsa-tight dsa-dense dsa-data-type" style="page-break-inside: avoid; break-inside: avoid;">

### 8.2 数据类型支持

| 类型 | 字节序 |
|---|---|
| 16 位整数 | AB、BA（默认 AB） |
| 32 位整数 | ABCD、CDAB、DCBA、BADC（默认 ABCD） |
| 32 位浮点数 | ABCD、CDAB、DCBA、BADC（默认 ABCD） |
| 64 位整数 | ABCDEFGH、GHEFCDAB、HGEFDCBA、BADCFEHG（默认 ABCDEFGH） |
| 64 位浮点数 | ABCDEFGH、GHEFCDAB、HGEFDCBA、BADCFEHG（默认 ABCDEFGH） |

</div><!-- /dsa-keep -->

<div class="dsa-keep dsa-tight dsa-list" style="page-break-inside: avoid; break-inside: avoid;">

### 8.3 历史数据

- 内置 **SQLite3 时序数据库**，按分组存储历史数据
- 支持按标签配置存储频率
- 支持历史数据 CSV 导出

</div><!-- /dsa-keep -->

<div class="dsa-keep dsa-tight dsa-dense dsa-alarm" style="page-break-inside: avoid; break-inside: avoid;">

### 8.4 告警引擎

| 参数 | 描述 |
|---|---|
| **告警级别** | 5 个级别：通知 / 警告 / 轻微 / 严重 / 危急 |
| **比较运算符** | `=`、`!=`、`>`、`≥`、`<`、`≤` |
| **逻辑运算符** | 无逻辑 / AND（逻辑与）/ OR（逻辑或） |
| **告警标签** | 对告警项进行分组；MQTT 上报时可按标签选择 |
| **历史告警** | 历史告警记录包括触发/恢复时间及对应数值 |
| **CSV 导入/导出** | 批量管理告警规则 |

逻辑运算符：AND（`&&`）、OR（`||`）。

</div><!-- /dsa-keep -->


<div class="dsa-keep dsa-tight dsa-dense dsa-storage" style="page-break-inside: avoid; break-inside: avoid;">

## 9. 数据存储与故障恢复

### 9.1 存储配置

| 项目 | 参数 | 默认值 |
|---|---|---|
| 日志级别 | DEBUG / INFO / WARNING / ERROR | INFO |
| 历史告警最大数量 | 单条告警的最大记录数 | 2000 |
| 离线数据存储位置 | USB / SD 卡 / 网关存储 | Gateway Storage |
| 离线数据最大数量 | 最大记录数 | 10000 |
| 离线数据上报间隔 | ms | 200 |
| 离线数据上报超时 | ms | 1000 |
| 离线数据上报策略 | 离线优先 / 实时优先 | 离线优先 |
| 离线数据重传策略 | 持续重试 / 达到上限后丢弃 | 持续重试 |
| 最大重试次数 | 在选择“达到上限后丢弃”时生效 | 3 |
| 通信报文存储位置 | USB / SD 卡 / 网关存储 | Gateway Storage |
| 通信报文最大数量 |  | 2000 |

</div><!-- /dsa-keep -->

<div class="dsa-keep dsa-tight dsa-list" style="page-break-inside: avoid; break-inside: avoid;">

### 9.2 自定义参数

定义可用于云服务配置和 QuickFunction 脚本的全局参数：

- 内置参数：`SN`（设备序列号）、`MAC`（设备 MAC 地址）
- 支持添加/导入/导出自定义参数
- 使用方式：`${parameter_name}`（作为通配符占位符）

</div><!-- /dsa-keep -->

<div class="dsa-keep dsa-tight dsa-performance" style="page-break-inside: avoid; break-inside: avoid;">

## 10. 性能规格

在 InHand 硬件平台上测得的 DSA 性能数据（单一协议、单个控制器、连续标签）：

### 10.1 IG502（入门级工业网关）

| 协议 | 轮询周期 | 帧间隔 | 标签数 | CPU |
|---|---|---|---|---|
| Modbus TCP | 1s | 0ms | 6,000 | 100% |
| Modbus TCP | 10s | 10ms | 40,000 | 100% |
| Modbus RTU | 10s | 10ms | 40,000 | 100% |
| OPC UA | 10s | - | 38,000 | 85% |

</div><!-- /dsa-keep -->

<div class="dsa-keep dsa-tight dsa-performance" style="page-break-inside: avoid; break-inside: avoid;">

### 10.2 IG902（主流工业网关）

| 协议 | 轮询周期 | 标签数 | CPU |
|---|---|---|---|
| Modbus TCP | 10s | 50,000 | 100% |
| Modbus RTU | 10s | 50,000 | 40–50% |
| OPC UA | 10s | 80,000 | 85% |

</div><!-- /dsa-keep -->

<div class="dsa-keep dsa-tight dsa-performance" style="page-break-inside: avoid; break-inside: avoid;">

### 10.3 IG532（高端工业网关）

| 协议 | 轮询周期 | 标签数 | CPU |
|---|---|---|---|
| Modbus TCP | 10s | 48,000 | 100% |
| Modbus RTU | 10s | 48,000 | 65–75% |
| OPC UA | 10s | 45,000 | 70% |

</div><!-- /dsa-keep -->

<div class="dsa-keep dsa-tight dsa-performance" style="page-break-inside: avoid; break-inside: avoid;">

### 10.4 EC312（入门级边缘计算机）

| 协议 | 轮询周期 | 标签数 | CPU |
|---|---|---|---|
| Modbus TCP | 10s | 45,000 | 65–85% |
| Modbus RTU | 10s | 45,000 | 40–50% |
| OPC UA | 10s | 42,400 | 100% |

</div><!-- /dsa-keep -->

<div class="dsa-keep dsa-tight dsa-performance" style="page-break-inside: avoid; break-inside: avoid;">

### 10.5 EC942（旗舰级边缘计算机）

| 协议 | 轮询周期 | 标签数 | CPU |
|---|---|---|---|
| Modbus TCP | 10s | **190,000** | 60% |
| Modbus RTU | 10s | **190,000** | 24–30% |
| OPC UA | 10s | 80,000 | 30% |

> **性能亮点**：单台 EC942 支持约 190,000 个标签，足以满足大型变电站或整座工厂的应用需求。

</div><!-- /dsa-keep -->


<div class="dsa-keep dsa-tight" style="page-break-inside: avoid; break-inside: avoid;">

## 11. 硬件兼容性

DSA 支持以下 InHand 硬件产品系列：

### 11.1 IG 系列工业网关

支持型号：IG502、IG504、IG532、IG902、IG925、IG974。

### 11.2 EC 系列边缘计算机

支持型号：EC312、EC942、EC954、EC3320、EC5000 系列（EC5350、EC5550）。

### 11.3 SGB 系列

支持型号：SGB300、SGB600。

注：具体适配的 DSA 版本及部署方式以对应产品的软件版本说明为准。

</div><!-- /dsa-keep -->


<div class="dsa-keep" style="page-break-inside: avoid; break-inside: avoid;">

## 12. 系统要求

以下为 IG、EC 系列系统要求；SGB 系列以对应产品的软件运行环境要求为准。

| 项目 | 要求 |
|---|---|
| **操作系统** | InHand 定制 Linux（基于 5.x 内核） |
| **CPU 架构** | ARM Cortex-A7 / A53 / A55 / A72 |
| **最低 RAM** | 256MB（IG 系列）/ 512MB（EC 系列） |
| **最低存储空间** | 512MB Flash 闪存 |
| **网络** | 以太网 / 4G / 5G / Wi-Fi（取决于硬件配置） |
| **Web 配置浏览器** | Chrome 90+ / Edge 90+ / Firefox 88+ |

</div><!-- /dsa-keep -->


<div class="dsa-keep dsa-tight dsa-list" style="page-break-inside: avoid; break-inside: avoid;">

## 13. 部署与运维

### 13.1 EC 系列 APP 安装

1. 登录 EC 网关 Web 界面
2. 进入“应用管理”→“上传应用”
3. 选择 DSA 安装包（`.tar.gz` 格式）
4. 点击“安装”→系统将自动配置相关资源
5. 启动时自动加载配置文件

</div><!-- /dsa-keep -->

<div class="dsa-keep dsa-tight dsa-list" style="page-break-inside: avoid; break-inside: avoid;">

### 13.2 IG 系列 DSA 部署与运行

1. 确认 DSA 已预装或完成 APP 安装，并启用 DSA 服务
2. 登录 IG 网关 Web 界面
3. 进入“边缘计算”→“DeviceSupervisor”
4. 直接配置控制器、标签和云服务

</div><!-- /dsa-keep -->

<div class="dsa-keep dsa-tight dsa-list" style="page-break-inside: avoid; break-inside: avoid;">

### 13.3 配置更新

- 在线更新 DSA 配置文件（JSON 格式）
- 通过 Web 界面升级版本
- 通过 InHand iSCADA 云平台进行批量部署

</div><!-- /dsa-keep -->

<div class="dsa-keep dsa-tight dsa-list" style="page-break-inside: avoid; break-inside: avoid;">

### 13.4 日志诊断

- 在线查看/下载运行日志
- 可配置日志级别：DEBUG / INFO / WARNING / ERROR
- 关键日志支持断电保护

</div><!-- /dsa-keep -->

<div class="dsa-keep dsa-tight dsa-support" style="page-break-inside: avoid; break-inside: avoid;">

## 14. 许可与订购

### 14.1 许可模式

| 许可模式 | 描述 |
|---|---|
| **硬件嵌入式** | IG 系列内置 DSA 的型号无需单独许可 |
| **EC 系列 APP** | EC 系列可通过安装 APP 的方式部署 DSA，并配套相应许可 |
| **企业订阅** | 面向大规模部署提供企业年度订阅服务，包括技术支持和云管理 |

</div><!-- /dsa-keep -->

<div class="dsa-keep dsa-tight dsa-support" style="page-break-inside: avoid; break-inside: avoid;">

### 14.2 服务与支持

| 服务 | 内容 |
|---|---|
| **技术文档** | 用户手册、API 参考文档、协议集成指南 |
| **在线知识库** | help.inhand.com — 全天候 24/7 访问 |
| **技术支持** | 邮件/电话/远程支持 |
| **软件升级** | 在许可有效期内免费升级主要版本 |
| **协议扩展** | 可根据客户需求定制新增协议 |

</div><!-- /dsa-keep -->

<div class="dsa-keep dsa-tight dsa-list" style="page-break-inside: avoid; break-inside: avoid;">

### 14.3 订购信息

如需了解价格及订购信息，请联系 InHand Networks 销售团队：

- **中国地区**：sales@inhand.com.cn
- **海外地区**：sales@inhand.com
- **网站**：www.inhand.com

</div><!-- /dsa-keep -->

<div class="dsa-keep dsa-tight dsa-list" style="page-break-inside: avoid; break-inside: avoid;">

## 15. 关于 InHand Networks

InHand Networks 成立于 2001 年，是全球领先的工业物联网解决方案提供商，致力于推动各行业的数字化转型。业务涵盖企业网络、工业与楼宇物联网、数字能源、智慧商业和智能交通，产品与服务已部署于 60 多个国家和地区，包括中国、美国、法国、德国、英国和意大利。

**总部**：中国北京  
**海外办事处**：美国、英国、德国、法国、意大利  
**网站**：www.inhand.com

</div><!-- /dsa-keep -->

<div class="dsa-keep" style="page-break-inside: avoid; break-inside: avoid;">

## 附录 B：修订记录

| 版本 | 日期 | 变更内容 |
|---|---|---|
| V1.0 | 2026-09 | 基于 DSA V3.1.10 首次发布 |

</div><!-- /dsa-keep -->


*© 2026 InHand Networks。版权所有。DeviceSupervisor™ 是 InHand Networks 的商标。*  
*本文档中提及的其他商标或注册商标均归其各自所有者所有。*  
*技术规格如有变更，恕不另行通知。*
