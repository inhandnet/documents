# Mo 68A 用户手册 {#mo-68a}

本手册介绍 Mo 68A 的启动、操作系统与外设配置、AI 应用开发与部署、从源码构建固件以及产品集成，并提供配件、下载资源和认证信息。

- [快速入门](#getting-started) — 5 项
- [Mo OS](#mo-os) — 4 项
- [系统配置](#system-configuration) — 3 项
- [应用部署](#application-deployment) — 1 项
- [应用开发](#application-development) — 3 项
- [硬件开发](#hardware-development) — 6 项
- [合规](#compliance) — 4 项
- [底层开发](#low-level-development) — 2 项
- [配件](#accessories) — 2 项
- [常见问题](#faq) — 1 项
- [资源下载](#resource-download) — 2 项

## Mo 68A 快速入门 {#getting-started}

Mo 68A 从开箱到首次运行 AI 推理，约需 10 分钟。

- [准备工作](#getting-started-preparation) — Mo 68A 的电源、必需的散热装置、SD 卡、访问方式和可选配件。
- [安装操作系统](#getting-started-install-os) — 将 Mo 68A 的 Debian 镜像写入 microSD 卡。
- [首次启动](#getting-started-first-boot) — 在 Mo 68A 上完成 Armbian 设置并通过 SSH 连接。
- [首次运行 NPU 示例](#getting-started-first-npu-demo) — 在 Mo 68A 的 C7x-MMA 上运行 TIDL 示例模型。
- [后续步骤](#getting-started-next-steps) — Mo 68A 启动后的操作建议。

### 准备工作 {#getting-started-preparation}

Mo 68A 从 microSD 卡启动。先确定首次登录开发板的方式，再准备相应物品。

#### 选择使用方式 {#getting-started-preparation--choose-your-use-case}

首次登录设置只在当前连接的控制台上运行一次。如果写卡时已通过 Armbian Imager 的首次启动配置文件填好所有设置，则会跳过此步骤。

| 使用方式 | 连接的设备 | 首次登录设置位置 |
| --- | --- | --- |
| <strong>桌面模式</strong> | 显示器、USB 键盘和鼠标 | 开发板连接的显示器 |
| <strong>无显示器模式</strong> | 通过 USB 转 UART 适配器连接电脑 | 电脑上的串口终端 |

两种模式下，开发板联网后均默认启用 SSH。

#### 必备物品 {#getting-started-preparation--required-items}

| 物品 | 规格 | 适用模式 |
| --- | --- | --- |
| 电脑 | Windows、macOS 或 Linux | 两种模式 |
| microSD 卡 | 容量至少 16 GB，Class 10 / UHS-I | 两种模式 |
| microSD 读卡器 | 建议使用 USB 3.0 | 两种模式 |
| USB-C 电源适配器 | 5 V / 5 A | 两种模式 |
| PWM 风扇 | 5 V，4 针，带 TACH 转速反馈，接 J7 排针 | 两种模式 |
| 网线 | RJ45 | 两种模式 |
| 显示器和线缆 | 参见[显示器连接方案](#getting-started-preparation--display-options) | 桌面模式 |
| USB 键盘和鼠标 | — | 桌面模式 |
| USB 转 UART 适配器 | 3.3 V 逻辑电平 | 无显示器模式必需，调试时可选 |

!!! warning "警告"

    Mo 68A 必须主动散热。每次运行前都应装好风扇。风扇接到 4 针接口 <strong>J7</strong>（5 V / PWM / GND / TACH）。是否随附风扇取决于订单，请在上电前确认。

#### 显示器连接方案 {#getting-started-preparation--display-options}

Mini DisplayPort（J9）仅输出 DP 信号。请根据显示器的输入接口选择线缆。

| 显示器输入接口 | 所需线缆或转接器 |
| --- | --- |
| DisplayPort | Mini DP 转 DP 线缆 |
| HDMI | 内置 DP 转 HDMI 转换芯片的<strong>有源</strong> Mini DP 转 HDMI 适配器 |

!!! note "注意"

    Mo 68A 不支持无源 Mini DP 转 HDMI 适配器。如果 HDMI 显示器黑屏，请先检查适配器。

#### 选择 microSD 卡 {#getting-started-preparation--choosing-a-microsd-card}

卡容量至少为 <strong>16 GB</strong>，速度等级为 <strong>Class 10 / UHS-I</strong>。容量更大的卡可为更新、AI 模型和个人数据预留更多空间。写入镜像会擦除卡上的内容，请先备份需要保留的数据。

#### 准备串口控制台 {#getting-started-preparation--preparing-the-serial-console}

使用无显示器模式时，请先安装串口终端，再给开发板上电，以便完整记录启动日志。

<strong>串口设置</strong>为 115200 波特、8 位数据位、无校验、1 位停止位、无流控。

```bash
# Linux
minicom -D /dev/ttyUSB0 -b 115200

# macOS
screen /dev/cu.usbserial-* 115200
```

设备路径仅为示例，请使用系统实际分配的路径。Windows 用户可使用 PuTTY 或 Tera Term，选择适配器对应的 COM 口。

#### 可选配件 {#getting-started-preparation--optional-accessories}

按需准备以下配件。

| 配件 | 规格 | 用途 |
| --- | --- | --- |
| RTC 电池 | CR2032，2 针 JST SH 插头，间距 1.0 mm | 开发板关机时维持时钟运行 |
| 摄像头模块 | MIPI CSI-2，例如 IMX219 | 运行摄像头和 AI 示例 |
| USB 无线网卡 | Wi-Fi 6，采用联发科 MT7921AU 芯片组 | 无网线时接入无线网络 |

##### PCIe 扩展 {#getting-started-preparation--pcie-expansion}

开发板通过 FPC 连接器 J10 引出 PCIe，每个设备还需一块转接板。

| 配件 | 规格 | 用途 |
| --- | --- | --- |
| PCIe M.2 转接板 | 用 FPC 排线连接 J10 | 安装 M.2 卡 |
| NVMe SSD | M.2, PCIe Gen3 x1 | 扩展 microSD 卡以外的存储空间 |
| Wi-Fi 6E 网卡 | M.2 2230 A+E 键位，例如 Intel AX210，另配两根天线 | 通过 PCIe 接入无线网络 |

PCIe 默认关闭。启用后需停用 Mini DisplayPort 或 USB 3.0。三种组合和切换方法见 [SerDes](#system-configuration-serdes)。

[配件](#accessories)一章列出了映翰通测试过的上述各类配件型号。

### 安装操作系统 {#getting-started-install-os}

Mo 系列开发板从 microSD 卡启动。在电脑上将操作系统镜像写入卡，再把卡插入开发板。

!!! warning "警告"

    写入镜像会擦除卡上的所有内容。

#### 1. 下载镜像 {#getting-started-install-os--1-download-the-image}

从[映翰通资源中心](https://www.inhand.com/en/resources-center/#/IndustrialDigitalization/AISingleBoardComputer/MO68A)下载最新镜像。

写入前请计算下载文件的 SHA-256 校验值。以下以 V1.1.0 固件为例。

```bash
sha256sum Armbian-Mo68A_1.1.0_Mo68a_trixie_vendor_6.12.35_xfce_desktop.img.xz
```

计算结果必须与[软件](https://developer.inhand.com/software/#mo-68a-images)页面中该版本的<strong>文件详情与校验（File details and verification）</strong>所列 SHA-256 值一致。若不一致，说明下载文件不完整或已损坏，请重新下载。

#### 2. 使用 Armbian Imager 写入镜像 {#getting-started-install-os--2-write-the-image-with-armbian-imager}

1. 下载并安装 [Armbian Imager](https://imager.armbian.com/)。根据电脑的操作系统选择 Windows、macOS 或 Linux 版本。

    ![在 Windows 上下载并安装 Armbian Imager](images/mo68a-manual-c50298bbf52a826a.gif)

2. 单击 <strong>Use Custom Image</strong>，选择已下载的操作系统镜像，然后单击 <strong>Open</strong>。

    ![在 Armbian Imager 中单击 Use Custom Image，选择 Mo 68A 操作系统镜像，再单击 Open](images/mo68a-manual-1b02d6357917477e.gif)

3. 将 microSD 卡插入读卡器并连接电脑。在 <strong>Storage</strong> 中选择 microSD 卡。核对设备名称和容量，确认选中了正确的卡。

    ![在 Armbian Imager 中选择 microSD 卡，检查 Confirm Selection 并选择 Autoconfig 配置文件](images/mo68a-manual-7b5ebb86ac132767.gif)

    摘要末行是 <strong>Autoconfig profile</strong>。可从菜单中选择 <strong>None</strong> 或已有的首次启动配置文件，也可以通过 <strong>New profile</strong> 新建配置文件。

    - <strong>None</strong> 表示在开发板上手动完成全部首次登录设置。

    - 选择<strong>已有配置文件</strong>后，Imager 会把配置写入卡中。首次登录时只需补齐未设置的项目。若已配置 root 密码、完整的用户账户信息、区域设置和时区，开发板将跳过首次登录设置，直接进入桌面。

    - <strong>New profile</strong> 会引导你完成以下设置。

        - root 密码
        - 用户账户，包括用户名、全名、密码和登录 shell
        - 区域设置和时区
        - 网络，可选以太网或 Wi-Fi，地址通过 DHCP 获取或手动指定
        - SSH 密钥，可从 GitHub 或 GitLab 账户或链接导入

        Imager 会保留配置文件，供下次写卡时使用。

    [首次启动](#getting-started-first-boot)一节说明了这两种情况。

4. 单击 <strong>Erase &amp; Flash</strong>。解压、写入和校验镜像期间保持读卡器连接。出现 <strong>Flash complete!</strong> 后，单击 <strong>Done</strong>。

    ![在 Armbian Imager 中写入并校验 microSD 卡，然后单击 Done](images/mo68a-manual-37cfa4a1f58a4c15.gif)

5. 安全弹出并取出卡。

写卡完成后，继续阅读[首次启动](#getting-started-first-boot)，连接开发板、上电并完成设置。

如需从源码创建镜像，请参见[从源码构建](#low-level-development-build-from-source)。

### 首次启动 {#getting-started-first-boot}

写好镜像后，选择开发板的使用方式，连接设备并上电。可通过卡中的 Armbian Imager 首次启动配置文件完成设置，也可以在首次登录时手动设置。

#### 1. 选择使用方式 {#getting-started-first-boot--1-choose-your-use-case}

开发板可以在桌面模式或无显示器模式下运行。选择的模式决定了要连接哪些设备、在哪里完成设置以及后续如何使用开发板。

##### 桌面模式 {#getting-started-first-boot--run-as-a-desktop-computer}

- <strong>连接</strong>显示器、键盘、鼠标和网线。还可接入 USB 转 UART 适配器查看启动日志。
- 在开发板本机控制台上<strong>完成设置</strong>。卡中已有完整首次启动配置文件时跳过此步骤。
- 在 Xfce 桌面环境中<strong>工作</strong>。

##### 无显示器模式 {#getting-started-first-boot--run-as-a-headless-computer}

- <strong>连接</strong> USB 转 UART 适配器和网线。
- 通过串口控制台<strong>完成设置</strong>。卡中已有完整首次启动配置文件时跳过此步骤。
- 从另一台电脑通过 SSH <strong>访问</strong>开发板。

#### 2. 连接开发板 {#getting-started-first-boot--2-connect-the-board}

务必在上电前接好所有设备。带电插入外设可能会损坏开发板或外设。

![Mo 68A 俯视图，各接口已标出位号，包括 J7 风扇、J23 microSD、J9 Mini DisplayPort、J2 和 J3 USB、J1 以太网、J6 调试 UART、J5 USB-C 电源](images/mo68a-manual-6e982a39e3500686.webp)

| 顺序 | 设备 | 连接位置 |
| --- | --- | --- |
| 1 | 风扇 | J7 |
| 2 | microSD 卡 | J23，推入直至听到咔嗒声 |
| 3 | 显示器线缆 | J9 <em>（桌面模式）</em> |
| 4 | USB 键盘和鼠标 | J2 或 J3<em>（桌面模式）</em> |
| 5 | 网线 | J1 |
| 6 | USB 转 UART 适配器 | J6 <em>（无显示器模式必需，桌面模式可选）</em> |
| 7 | USB-C 电源适配器 | J5 |

上电前接好网线，设置程序便可根据位置推荐时区和区域设置，开发板也能提前获得 IP 地址，方便[通过 SSH 连接](#getting-started-first-boot--5-connect-over-ssh)。

如果接入了串口适配器，也要在上电前打开串口终端，否则会错过早期启动日志。设置方法见[串口控制台](#low-level-development-serial-console)。

#### 3. 上电 {#getting-started-first-boot--3-power-on}

将电源适配器接到 J5，再接通市电。指示灯 D1 立即亮红灯，系统就绪后变为绿灯常亮。

#### 4. 完成设置 {#getting-started-first-boot--4-finish-the-setup}

##### 已有完整的首次启动配置文件时无需手动设置 {#getting-started-first-boot--with-a-complete-first-boot-profile-there-is-no-setup-to-do}

若配置文件包含 root 密码、用户账户、区域设置和时区，系统将自动完成设置，开发板即可使用。

桌面模式下，开发板直接进入 Xfce 桌面。

无显示器模式下，串口控制台将进入 root shell，SSH 已就绪。请使用配置文件中的账户，按[通过 SSH 连接](#getting-started-first-boot--5-connect-over-ssh)中的说明操作。

##### 没有配置文件时，在首次登录时手动完成设置 {#getting-started-first-boot--without-a-profile-you-answer-the-setup-at-the-first-login}

首次启动时，控制台会自动以 `root` 身份登录并立即运行 Armbian 设置程序。此时键盘采用 QWERTY 布局。请按提示完成以下操作。

1. 设置新的 root 密码。Armbian 公布的默认值见[官方首次登录说明](https://developer.inhand.com/docs/mo-68a/getting-started/first-boot/#without-a-profile-you-answer-the-setup-at-the-first-login)。
2. 选择默认 shell，可选 `bash` 或 `zsh`。
3. 创建具有 `sudo` 权限的普通用户账户，用于日常操作。仅在管理系统时使用 `root`。
4. 设置系统区域和时区。

设置完成后，桌面模式将启动 Xfce 桌面。无显示器模式下，串口控制台会显示 shell 提示符，SSH 已就绪。请使用刚创建的账户，按[通过 SSH 连接](#getting-started-first-boot--5-connect-over-ssh)中的说明操作。

#### 5. 通过 SSH 连接 {#getting-started-first-boot--5-connect-over-ssh}

SSH 默认启用。如果首次启动配置文件中未指定固定地址，开发板会通过 DHCP 获取地址。在开发板上执行以下命令查看地址。

```bash
ip addr show
```

然后在电脑上执行以下命令。

```bash
ssh "${BOARD_USER:?Set BOARD_USER}@${BOARD_IP:?Set BOARD_IP}"
```

请先在电脑上设置两个变量。`BOARD_USER` 是在设置程序或首次启动配置文件中指定的账户，`BOARD_IP` 是上一步查到的地址。任一变量未设置时，命令会停止并提示需要设置的变量名。

#### 6. 检查系统 {#getting-started-first-boot--6-check-the-system}

执行以下命令查看开发板当前的系统信息。

```bash
uname -r                  # kernel version
cat /etc/inhand-release   # model and versions
lsblk                     # partitions
ip addr show              # network interfaces and addresses
timedatectl status        # time and timezone
```

开发板启动后，继续阅读[首次运行 NPU 示例](#getting-started-first-npu-demo)。

### 首次运行 NPU 示例 {#getting-started-first-npu-demo}

本节介绍如何在 Mo 68A 上运行 TI 示例模型，并查看 TIDL 将每个模型的多少计算节点卸载到 C7x-MMA。部署自己的模型前，可用此方法快速确认加速器能否完成整个推理流程。

先在 x86 电脑上编译模型，再把模型及编译产物传到 Mo 68A 上进行板端推理。具体步骤见[搭建工具链](#application-development-ai-toolchain)和[编译自己的模型](#application-development-ai-compile-your-own-model)。

#### 1. 在 Mo 68A 上克隆 edgeai-tidl-tools {#getting-started-first-npu-demo--1-clone-edgeai-tidl-tools-on-mo-68a}

镜像已预装 TIDL 运行时库，尚未包含代码仓库。请在 Mo 68A 上读取 `TIDL_TAG` 并检出对应标签。

```bash
cat /etc/inhand-release
```

将 `TIDL_TAG` 手动设为文件中显示的标签，再运行以下命令。变量为空时，检查会中止后续命令。

```bash
: "${TIDL_TAG:?Set TIDL_TAG first}" && cd ~ && git clone https://github.com/TexasInstruments/edgeai-tidl-tools.git && cd edgeai-tidl-tools && git checkout "$TIDL_TAG"
```

#### 2. 设置环境变量 {#getting-started-first-npu-demo--2-setup-environment-variables}

```bash
export SOC=J721S2
```

#### 3. 传输模型编译产物 {#getting-started-first-npu-demo--3-transfer-compiled-model-artifacts}

在编译模型的电脑上执行以下命令。手动将 `BOARD_USER` 设为开发板上创建的账户，将 `BOARD_IP` 设为板端地址。若任一变量为空，检查会中止管道命令。

```bash
: "${BOARD_USER:?Set BOARD_USER first}" && \
: "${BOARD_IP:?Set BOARD_IP first}" && \
cd ~/edgeai-tidl-tools/runtimes/examples && \
tar -czf - data/ model-artifacts/ \
  | ssh "$BOARD_USER@$BOARD_IP" \
      "cd ~/edgeai-tidl-tools/runtimes/examples && tar -xzf -"
```

#### 4. 运行示例模型 {#getting-started-first-npu-demo--4-run-the-example-models}

在 Mo 68A 上分别使用两种运行时进行推理。在 C7x-MMA 上推理需要 root 权限。

```bash
cd ~/edgeai-tidl-tools/runtimes/examples/python/basic_example
sudo python3 basic_example.py --config ./config.yaml -r onnxrt   --infer
sudo python3 basic_example.py --config ./config.yaml -r tflitert --infer
```

输出将保存到 `~/edgeai-tidl-tools/runtimes/examples/python/basic_example/outputs/{model_name}/offload/frame_{frame_num}/`。

#### 5. 检查卸载到加速器的节点数 {#getting-started-first-npu-demo--5-check-how-much-was-offloaded}

TIDL 会显示每个模型卸载到加速器的节点数。

ONNX Runtime 输出

```text
Final number of subgraphs created are : 1, - Offloaded Nodes - 124, Total Nodes - 124
```

TFLite Runtime 输出

```text
Number of subgraphs:1 , 107 nodes delegated out of 107 nodes
```

这两行均表明所有节点已卸载到 C7x-MMA。未卸载的节点会在 Cortex-A72 上运行，速度较慢。

### 后续步骤 {#getting-started-next-steps}

快速入门到此结束。后续可根据开发目标选择相应章节。

| 目标 | 建议阅读 |
| --- | --- |
| 运行预编译模型 | [预编译模型](#application-development-ai-model-hub)，涵盖 `/opt/model_zoo` 下的目标检测、人脸检测、人体姿态估计和语义分割模型 |
| 围绕模型构建应用 | [YOLO 从检测结果到业务事件](#application-development-ai-tutorial-yolo)，检测视频片段中的行人并生成区域占用事件 |
| 在自己的代码中调用模型 | [推理 API](#application-development-ai-inference-apis)，在 Python 中通过 ONNX Runtime 或 TFLite Runtime 调用 TIDL |
| 自行编译模型 | 先[搭建工具链](#application-development-ai-toolchain)，再[编译自己的模型](#application-development-ai-compile-your-own-model)，两步都在 x86 电脑上完成 |
| 了解模型运行速度 | [性能与基准测试](#application-development-ai-benchmarks)，列出镜像内各模型的实测耗时，并介绍如何测试自己的模型 |
| 从摄像头采集图像 | [摄像头与视频](#application-development-camera-and-video)，介绍 CSI-2 采集、传感器配置和 GStreamer 预览 |
| 使用 40 针排针 | [GPIO 与外设](#application-development-gpio-and-peripherals)，介绍两个 GPIO 域以及 SPI、UART、I2C 和 PWM |
| 启用默认关闭的外设 | [设备树覆盖层](#system-configuration-device-tree-overlays)，列出镜像附带的覆盖层并说明启用方法 |
| 添加 NVMe SSD 或 PCIe 无线网卡 | [SerDes](#system-configuration-serdes)，PCIe 默认关闭，启用后需停用 Mini DisplayPort 或 USB 3.0 |
| 接入网络 | [网络](#mo-os-network)，介绍以太网、PoE 和无线网卡 |
| 运行容器 | [容器](#application-deployment-containers)，介绍如何安装和运行 Docker |
| 自行构建镜像 | [从源码构建](#low-level-development-build-from-source)，在 x86_64 Ubuntu 22.04 主机上构建 Armbian |

## Mo 68A 的 Mo OS {#mo-os}

本章介绍基于 Debian 的 Mo OS，包括软件包、网络、远程登录、显示和音频。

- [使用 Mo OS](#mo-os-using-mo-os) — 识别 Mo 68A 正在运行的系统并管理软件包。
- [网络](#mo-os-network) — 在 Mo 68A 上通过 NetworkManager 管理以太网、PoE 和 Wi-Fi。
- [远程访问](#mo-os-remote-access) — 通过 SSH 访问 Mo 68A。
- [显示与音频](#mo-os-display-and-audio) — Mo 68A 的 Mini DisplayPort、MIPI DSI 和音频输出。

### 使用 Mo OS {#mo-os-using-mo-os}

Mo 68A 运行基于 Debian 13 的 Armbian，采用 Xfce 桌面。熟悉的 Debian 系统操作同样适用。

#### 查看当前系统版本 {#mo-os-using-mo-os--identify-what-is-running}

```bash
uname -r                  # kernel version
cat /etc/os-release       # distribution release
cat /etc/inhand-release   # model, firmware version and TIDL tag
```

请求技术支持时，请提供 `/etc/inhand-release` 的内容。其中列有型号、固件版本和构建镜像时使用的 TIDL 标签。包括引导程序和 Armbian 版本在内的完整信息见[版本对照表](#resource-download-version-map)。

#### 检查系统 {#mo-os-using-mo-os--check-the-system}

```bash
lsblk                                      # partitions
df -h                                      # free space
free -h                                    # memory
ip addr show                               # network interfaces and addresses
timedatectl status                         # time and timezone
cat /sys/class/thermal/thermal_zone0/temp  # SoC temperature, in milli-Celsius
```

温度读数的单位为千分之一摄氏度。例如 `45000` 表示 45 °C。

#### 管理软件包 {#mo-os-using-mo-os--manage-packages}

`apt` 的用法与其他 Debian 系统一致。桌面已安装图形化软件包管理器 Synaptic，与 apt 共用软件包数据库。可依次打开 <strong>Applications → System → Synaptic Package Manager</strong>，也可在终端中运行 `synaptic-pkexec`。

以下示例相互独立。先设置变量，再执行对应的命令块，查看结果后再继续。变量为空时，命令中的 `${VARIABLE:?…}` 检查会中止执行。

安装或升级前先刷新索引。

```bash
sudo apt update
```

按关键词搜索索引。

```bash
apt search "${KEYWORD:?Set KEYWORD}"
```

查看单个软件包的信息。

```bash
apt show "${PACKAGE:?Set PACKAGE}"
```

安装软件包。

```bash
sudo apt install "${PACKAGE:?Set PACKAGE}"
```

移除软件包。如需同时删除配置文件，请将 `remove` 改为 `purge`。

```bash
sudo apt remove "${PACKAGE:?Set PACKAGE}"
```

移除不再需要的依赖包。

```bash
sudo apt autoremove
```

升级所有已安装的软件包。

```bash
sudo apt upgrade
```

#### 修改默认设置 {#mo-os-using-mo-os--change-the-defaults}

设置新主机名。

```bash
sudo hostnamectl set-hostname "${NEW_HOSTNAME:?Set NEW_HOSTNAME}"
```

设置时区和区域。

```bash
sudo dpkg-reconfigure tzdata
sudo dpkg-reconfigure locales
```

### 网络 {#mo-os-network}

NetworkManager 同时管理有线和无线连接。单击桌面系统托盘里的网络图标可列出连接，右键单击可打开<strong>连接信息（Connection Information）</strong>和<strong>编辑连接（Edit Connections…）</strong>。

#### 以太网 {#mo-os-network--ethernet}

`eth0` 在 NetworkManager 中对应 <strong>Wired connection 1</strong>，使用 DHCP。

```bash
nmcli device status          # interfaces and their connections
nmcli device show eth0       # MAC, IP, route and DNS
cat /sys/class/net/eth0/speed  # link speed in Mb/s
```

!!! warning "警告"

    通过 SSH 修改网络设置时，会话会在设置生效后立即中断。新配置有误时将无法重新连接。请通过串口控制台或开发板本地终端修改。

设置静态地址。

```bash
sudo nmcli con mod "Wired connection 1" \
  ipv4.method manual \
  ipv4.addresses 192.168.1.100/24 \
  ipv4.gateway 192.168.1.1 \
  ipv4.dns "8.8.8.8 8.8.4.4"
sudo nmcli con up "Wired connection 1"
```

以上地址仅作示例。请使用当前网络中的有效地址，否则 NetworkManager 会报告 `IP configuration could not be reserved`，`eth0` 也无法启用。

恢复 DHCP 并清除手动填写的条目，避免冲突。

```bash
sudo nmcli con mod "Wired connection 1" \
  ipv4.method auto ipv4.addresses "" ipv4.gateway "" ipv4.dns ""
sudo nmcli con up "Wired connection 1"
```

#### 以太网供电 {#mo-os-network--power-over-ethernet}

J4 引出 RJ45 变压器的四路中心抽头信号。使用 PoE 扩展板（HAT）即可通过一根网线联网并供电，无需从 J5 接入 USB-C 电源。

| 引脚 | 信号 |
| --- | --- |
| 1 | TR1 |
| 2 | TR0 |
| 3 | TR3 |
| 4 | TR2 |

上游需配备符合 802.3af 或 802.3at 的交换机或供电器，PoE HAT 的 4 针排针应与 J4 对齐。

#### Wi-Fi {#mo-os-network--wi-fi}

Mo 68A 没有板载无线模块，需要通过网卡使用 Wi-Fi。以下网卡已经验证，固件已包含在镜像中。

| 接口 | 芯片组 | 驱动 |
| --- | --- | --- |
| USB 3.0 | 联发科 MT7921AU，例如 EP-AX1678 | `mt7921u` |
| PCIe M.2 | Intel AX210，M.2 2230 A+E 键位 | `iwlwifi` |

使用 AX210 需要转接板、两根天线和 PCIe 覆盖层。详见[设备树覆盖层](#system-configuration-device-tree-overlays)。

在桌面上单击网络图标，将鼠标悬停在<strong>可用网络（Available networks）</strong>上，选择 SSID 并输入密码。NetworkManager 会保存密码并在重启后自动连接。若使用终端，请先将 `WIFI_IFACE` 设为开发板上无线接口的名称，再执行以下命令。

```bash
sudo nmcli device wifi list     # scan

sudo nmcli con add type wifi con-name "<name>" ssid "<SSID>" \
  wifi-sec.key-mgmt wpa-psk wifi-sec.psk "<password>"
sudo nmcli con up "<name>"

iw dev "${WIFI_IFACE:?Set WIFI_IFACE}" link         # signal, MCS and bitrate
```

### 远程访问 {#mo-os-remote-access}

没有显示器时，可以通过 SSH 访问开发板。系统未预装远程桌面服务端。若需 VNC 或 RDP，请自行安装和配置。

#### SSH {#mo-os-remote-access--ssh}

系统默认启用 SSH 服务，开发板通过 DHCP 获取地址。在开发板上查看地址。

```bash
ip addr show
```

然后在电脑上设置两个变量并连接。`BOARD_USER` 是为开发板创建的账户，`BOARD_IP` 是 `ip addr show` 显示的地址。若任一变量为空，命令中的检查会中止执行。

```bash
ssh "${BOARD_USER:?Set BOARD_USER}@${BOARD_IP:?Set BOARD_IP}"
```

#### 密钥认证 {#mo-os-remote-access--key-authentication}

建议使用密钥代替 SSH 密码认证，尤其是开发板接入共享网络时。请在电脑上执行以下命令。

```bash
ssh-keygen -t ed25519
```

如果已有密钥，可跳过上一步。使用与上文相同的两个变量将密钥复制到开发板。

```bash
ssh-copy-id "${BOARD_USER:?Set BOARD_USER}@${BOARD_IP:?Set BOARD_IP}"
```

确认密钥可用后再关闭密码认证。在开发板上执行以下命令。

```bash
sudo sed -i 's/^#\?PasswordAuthentication .*/PasswordAuthentication no/' \
  /etc/ssh/sshd_config
sudo systemctl restart ssh
```

### 显示与音频 {#mo-os-display-and-audio}

#### Mini DisplayPort {#mo-os-display-and-audio--mini-displayport}

J9 支持即插即用，可连接桌面显示器。所需线缆取决于显示器的输入接口。

| 显示器输入接口 | 线缆 |
| --- | --- |
| DisplayPort | Mini DP 转 DP 线缆 |
| HDMI | 内置 DP 转 HDMI 转换芯片的<strong>有源</strong> Mini DP 转 HDMI 适配器 |

!!! note "注意"

    J9 仅传输 DP 信号，无法使用无源 Mini DP 转 HDMI 适配器。

```bash
cat /sys/class/drm/card*/card*-DP-*/status
```

#### MIPI DSI 显示屏 {#mo-os-display-and-audio--mipi-dsi-display}

启用对应覆盖层后，J24 可驱动 DSI 显示屏。在 `/boot/uEnv.txt` 的 `name_overlays` 中追加该覆盖层。

`/boot/uEnv.txt`

```ini
name_overlays=ti/k3-j721s2-vision-apps.dtbo ti/k3-j721s2-mo68a-dsi-rpi-7inch-panel-mipi0.dtbo
```

保存并执行 `sync`，关闭开发板电源，将显示屏接到 J24，再重新上电。工作原理见[设备树覆盖层](#system-configuration-device-tree-overlays)。

!!! warning "警告"

    启用 DSI 覆盖层后，如果 J24 未接显示屏，显示子系统会初始化失败，<strong>Mini DisplayPort 也将无法工作</strong>。请只在已安装显示屏的情况下启用此覆盖层。

J25 不支持 DSI。

#### 音频 {#mo-os-display-and-audio--audio}

USB 音箱、耳机和声卡均支持即插即用。内核中的 USB Audio Class 驱动无需配置，设备将显示为 ALSA 声卡。

```bash
lsusb                           # the device is listed
aplay -l                        # and registered as a card
aplay -l | grep -i "USB Audio"  # its card number
```

声卡按探测顺序编号，I2S 先于 USB。仅当没有 I2S 声卡时，USB 音频设备才是声卡 0。启用 WM8960 音频 HAT 的覆盖层后，HAT 是声卡 0，USB 音频设备变为声卡 1。

## Mo 68A 系统配置 {#system-configuration}

本章介绍如何通过设备树覆盖层启用外设，以及存储卡的分区方式和日志保存位置。

- [设备树覆盖层](#system-configuration-device-tree-overlays) — 通过 /boot/uEnv.txt 启用或停用 Mo 68A 外设。
- [存储与启动](#system-configuration-storage-and-boot) — Mo 68A 的分区布局、根分区扩展和日志存储。
- [SerDes 的 eDP、PCIe 和 USB 3.0 组合](#system-configuration-serdes) — Mo 68A 上的 eDP、PCIe 和 USB 3.0 SuperSpeed 为何无法同时运行，以及如何从中选择两项。

### 设备树覆盖层 {#system-configuration-device-tree-overlays}

覆盖层是编译后的设备树片段（`.dtbo`），用于向基础设备树添加或修改节点。U-Boot 加载基础设备树，应用 `/boot/uEnv.txt` 中列出的全部覆盖层，然后使用合并后的设备树启动内核。内核随后为合并后启用的每个设备探测驱动。

镜像启动时会启用一组默认外设，其余外设需通过覆盖层启用。这样同一镜像即可适配多种配置，无需重新编译内核或生成新镜像。

#### 可用覆盖层 {#system-configuration-device-tree-overlays--available-overlays}

镜像中的以下覆盖层位于 `/boot/dtb/ti/`。

| 覆盖层 | 功能 |
| --- | --- |
| `ti/k3-j721s2-vision-apps.dtbo` | C7x-MMA 上的 AI 推理，<strong>必需</strong> |
| `ti/k3-j721s2-mo68a-csi2-imx219-mipi0.dtbo` | J24 上的 IMX219 CSI-2 摄像头 |
| `ti/k3-j721s2-mo68a-csi2-imx219-mipi1.dtbo` | J25 上的 IMX219 CSI-2 摄像头 |
| `ti/k3-j721s2-mo68a-dsi-rpi-7inch-panel-mipi0.dtbo` | J24 上的 7 英寸 DSI 显示屏 |
| `ti/k3-j721s2-mo68a-wm8960-audio-hat.dtbo` | WM8960 I2S 音频 HAT |
| `ti/k3-j721s2-mo68a-rpi-hdr-gpio.dtbo` | 将 40 针排针上的大多数信号引脚用作普通 GPIO |
| `ti/k3-j721s2-mo68a-disable-usbss-for-pcie.dtbo` | 停用 USB 3.0 SuperSpeed，启用 PCIe |
| `ti/k3-j721s2-mo68a-disable-edp-for-pcie.dtbo` | 停用 eDP，启用 PCIe |
| `ti/k3-j721s2-mo68a-disable-rtc.dtbo` | 不启用新功能，关闭板载 RTC |

镜像默认在 `name_overlays` 中只指定 `vision-apps`。

使用 `rpi-hdr-gpio` 前请仔细核对。它会重新配置 40 针排针的引脚复用，将信号引脚改为 GPIO，因而无法再使用共用这些引脚的总线，包括 I2C0（3、5 脚）、UART5（8、10 脚）、I2S（12、35、38、40 脚）、SPI5（19、21、23、24、26 脚）、ECAP0（32 脚）和 PWM5_B（33 脚）。27、28 脚仍保留为 WKUP I2C0，PMIC 也使用该总线。

`disable-rtc` 用于较早版本的硬件。这些硬件的板载 RTC 无法从 Linux 访问，内核会记录 `rtc_read_time` 错误。当前版本的开发板无需此覆盖层。

#### MIPI 接口支持的功能 {#system-configuration-device-tree-overlays--what-the-mipi-ports-can-do}

J24 和 J25 是开发板上的两个 MIPI FPC 连接器，可用于 CSI-2 摄像头模块或 DSI 显示面板。<strong>这两个接口支持的功能因硬件型号而异</strong>，请核实手中开发板的实际配置。

当前出货的 `Mo68A-4G-DC` 和 `Mo68A-8G-DC` 采用相同接线方式，J24 用于 DSI 显示屏，J25 用于 CSI-2 摄像头。此连接由硬件固定，无法通过软件更改。

型号中内存容量后的两个字母依次表示 J24 和 J25 的功能。<strong>D</strong> 表示仅支持 DSI，<strong>C</strong> 表示仅支持 CSI-2，<strong>B</strong> 表示两者均支持。

从板载 EEPROM 读取型号。

```bash
sudo onie-tlv-read
```

例如，型号 `Mo68A-8G-DC` 中依次为 <strong>D</strong> 和 <strong>C</strong>，表示 J24 驱动 DSI 显示屏，J25 连接 CSI-2 摄像头。覆盖层仅在接口支持对应功能时生效，因此此型号无法使用 J24 摄像头覆盖层。

#### SerDes 通道 {#system-configuration-device-tree-overlays--serdes-lanes}

两个 `disable-*-for-pcie` 覆盖层互斥，最多只能添加一个。每种组合的取舍见[SerDes 的 eDP、PCIe 和 USB 3.0 组合](#system-configuration-serdes)。

#### 更改覆盖层 {#system-configuration-device-tree-overlays--change-the-overlays}

将覆盖层添加到 `name_overlays` 即可启用相应外设，移除即可停用。所有覆盖层必须写在同一行 `name_overlays` 中，U-Boot 仅读取一行。

编辑 `/boot/uEnv.txt` 需要 root 权限。在桌面上双击文件只能以只读方式打开，请从终端启动编辑器。

```bash
sudo mousepad /boot/uEnv.txt   # desktop
sudo vim /boot/uEnv.txt        # headless
```

以下示例在 J24 上启用 DSI 显示屏，在 J25 上启用 IMX219 摄像头，并启用音频 HAT。

`/boot/uEnv.txt`

```ini
name_overlays=ti/k3-j721s2-vision-apps.dtbo ti/k3-j721s2-mo68a-dsi-rpi-7inch-panel-mipi0.dtbo ti/k3-j721s2-mo68a-csi2-imx219-mipi1.dtbo ti/k3-j721s2-mo68a-wm8960-audio-hat.dtbo
```

保存文件并执行 `sync`。

#### 应用更改 {#system-configuration-device-tree-overlays--apply-the-change}

覆盖层只是向内核声明设备存在，还需确保对应的硬件已正确连接。新覆盖层列表的生效步骤取决于是否需要插拔外设。

##### 无需插拔外设时 {#system-configuration-device-tree-overlays--without-a-peripheral-change}

如果外设已就位，或覆盖层仅调整板载硬件，无需插拔任何设备。更新后的列表将在下次启动时生效。

```bash
sudo reboot
```

##### 需要插拔外设时 {#system-configuration-device-tree-overlays--with-a-peripheral-change}

MIPI、40 针排针及其他不支持热插拔的接口都必须在断电状态下连接。

1. 关闭开发板电源。
2. 连接或断开外设。
3. 上电并检查设备是否正常工作。

### 存储与启动 {#system-configuration-storage-and-boot}

microSD 卡既是启动介质，也存放根文件系统。卡上有两个分区。

| 分区 | 大小 | 挂载点 | 内容 |
| --- | --- | --- | --- |
| `mmcblk1p1` | 256 MiB | `/boot` | 内核、设备树和覆盖层 |
| `mmcblk1p2` | 卡上剩余空间 | `/` | 根文件系统 |

```bash
lsblk /dev/mmcblk1
```

```text
NAME        MAJ:MIN RM  SIZE RO TYPE MOUNTPOINTS
mmcblk1     179:0    0 29.7G  0 disk
├─mmcblk1p1 179:1    0  256M  0 part /boot
└─mmcblk1p2 179:2    0 29.2G  0 part /var/log.hdd
                                     /
```

`mmcblk1p2` 显示两次，是因为 Armbian 为减少写卡次数，将 `/var/log` 挂载为 tmpfs，并在 `/var/log.hdd` 中保存持久副本。重启后仍需保留的日志可在该目录找到。

### SerDes 的 eDP、PCIe 和 USB 3.0 组合 {#system-configuration-serdes}

SoC 有一个 4 通道 SerDes 模块，供 eDP、PCIe 和 USB 3.0 SuperSpeed 共享。受硬件限制，<strong>三者最多只能同时启用两项</strong>。

Mo 68A 出厂时启用 Mini DisplayPort（J9）和 USB 3.0，关闭 PCIe。启用 PCIe 需在两者之间取舍。保留显示输出时，USB 端口降为 USB 2.0。保留 USB 3.0 时，Mini DisplayPort 将无显示输出。

请根据使用场景选择需要的两项，剩余一项将停用。编辑 `/boot/uEnv.txt` 中的 `name_overlays` 选择组合，重启后生效。

#### 三种组合 {#system-configuration-serdes--the-three-combinations}

| 已启用 | 停用的功能 |
| --- | --- |
| <strong>eDP + USB 3.0 SS</strong> | PCIe，无法使用 NVMe SSD 或 PCIe 无线网卡 |
| eDP + PCIe | USB 3.0 SuperSpeed，USB 端口仍可使用 USB 2.0 高速模式 |
| USB 3.0 SS + PCIe | eDP，<strong>Mini DisplayPort（J9）</strong> 也随之停用 |

#### 更改组合 {#system-configuration-serdes--change-the-combination}

镜像默认采用 <strong>eDP + USB 3.0 SS</strong> 组合。新板可通过 J9 驱动显示器并使用 USB 3.0，PCIe 关闭。

下面两个覆盖层的名称标明了启用 PCIe 时停用的功能。两者互斥，<strong>最多只能添加一个</strong>。如需保留默认配置，两项都不添加。

| 目标组合 | 追加的覆盖层 |
| --- | --- |
| eDP + PCIe | `ti/k3-j721s2-mo68a-disable-usbss-for-pcie.dtbo` |
| USB 3.0 SS + PCIe | `ti/k3-j721s2-mo68a-disable-edp-for-pcie.dtbo` |

`/boot/uEnv.txt — eDP + PCIe`

```ini
name_overlays=ti/k3-j721s2-vision-apps.dtbo ti/k3-j721s2-mo68a-disable-usbss-for-pcie.dtbo
```

`/boot/uEnv.txt — USB 3.0 SS + PCIe`

```ini
name_overlays=ti/k3-j721s2-vision-apps.dtbo ti/k3-j721s2-mo68a-disable-edp-for-pcie.dtbo
```

保存并执行 `sync`，然后重启。操作步骤及其他覆盖层见[设备树覆盖层](#system-configuration-device-tree-overlays)。

#### 检查启用状态 {#system-configuration-serdes--check-what-is-active}

```bash
lspci                                           # PCIe devices, empty when PCIe is off
lsusb -t                                        # 5000M marks a SuperSpeed port
cat /sys/class/drm/card*/card*-DP-*/status      # connected, when eDP drives J9
```

## Mo 68A 应用部署 {#application-deployment}

在开发板上运行容器。

- [容器](#application-deployment-containers) — 在 Mo 68A 上安装 Docker 并运行容器。

### 容器 {#application-deployment-containers}

系统未预装容器运行时。可直接安装并启动 Debian 软件源中的 Docker。内核支持 nftables，并包含 Docker 规则所需的 `nft_compat` 兼容层，无需重新构建内核或切换到旧版 iptables 后端。

#### 安装 Docker {#application-deployment-containers--install-docker}

```bash
sudo apt update
sudo apt install docker.io
```

将当前用户加入 `docker` 组，即可在不使用 `sudo` 的情况下运行 Docker。注销后重新登录，使组设置生效。

```bash
sudo usermod -aG docker "$USER"
```

检查守护进程是否已启动，并确认容器能正常运行。

```bash
systemctl status docker
docker run --rm hello-world
```

#### 架构 {#application-deployment-containers--architecture}

开发板架构为 `aarch64`。对于多架构镜像，Docker 会自动选择 arm64 版本，可按常规方式拉取并运行。若镜像只提供 `amd64` 版本，运行时会出现 `exec format error`。这无法通过修改配置解决，请查找或自行构建 arm64 镜像。

#### 存储空间 {#application-deployment-containers--storage}

镜像和容器保存在 microSD 卡的 `/var/lib/docker` 目录下，可能占用卡上较大比例的空间。

```bash
df -h /
docker system df
```

## Mo 68A 应用开发 {#application-development}

本章介绍外设、摄像头与视频以及 AI 加速器的编程方法。

- [摄像头与视频](#application-development-camera-and-video) — 在 Mo 68A 上从 CSI-2 摄像头采集图像并构建 GStreamer 管道。
- [AI 开发](#application-development-ai) — 8 项
- [GPIO 与外设](#application-development-gpio-and-peripherals) — Mo 68A 的 40 针排针、GPIO、SPI、UART、I2C 和 PWM。

### 摄像头与视频 {#application-development-camera-and-video}

MIPI CSI-2 摄像头连接到 J25。图像采集与预览使用 V4L2 和 GStreamer。镜像包含 TI 构建的 GStreamer 及其插件，可将处理任务卸载到 SoC 加速器。

!!! note "注意"

    在当前硬件上，J24 用于驱动 DSI 显示屏，不能连接摄像头。各接口支持的功能见[设备树覆盖层](#system-configuration-device-tree-overlays)。

#### 启用摄像头 {#application-development-camera-and-video--enable-the-camera}

在 `/boot/uEnv.txt` 的 `name_overlays` 中追加 J25 摄像头覆盖层。

`/boot/uEnv.txt`

```ini
name_overlays=ti/k3-j721s2-vision-apps.dtbo ti/k3-j721s2-mo68a-csi2-imx219-mipi1.dtbo
```

保存并执行 `sync`，关闭开发板电源，将摄像头接到 J25，再重新上电。

#### 查找视频节点 {#application-development-camera-and-video--find-the-video-node}

```bash
v4l2-ctl --list-devices
```

摄像头对应 `j721e-csi2rx` 下的<strong>第一个</strong> `/dev/videoN` 节点。包括硬件解码器在内的其他设备也会占用节点编号。

!!! warning "警告"

    设备探测顺序不固定，每次启动时编号都可能变化。请每次重新读取，避免将 `/dev/video2` 写死在脚本里。

#### 配置传感器 {#application-development-camera-and-video--configure-the-sensor}

将传感器和 CSI 桥接器设为相同的格式，即 1920 × 1080 的 8 位 Bayer。

```bash
media-ctl -d /dev/media0 -V '"imx219 4-0010":0 [fmt:SRGGB8_1X8/1920x1080]'
media-ctl -d /dev/media0 -V '"cdns_csi2rx.4514000.csi-bridge":0 [fmt:SRGGB8_1X8/1920x1080]'
media-ctl -d /dev/media0 -V '"cdns_csi2rx.4514000.csi-bridge":1 [fmt:SRGGB8_1X8/1920x1080]'
media-ctl -d /dev/media0 -V '"4510000.ticsi2rx":0 [fmt:SRGGB8_1X8/1920x1080]'
```

!!! note "注意"

    `4-0010` 表示传感器的 I²C 总线和地址。执行以下命令，查看当前实体名和对应的子设备节点。

    ```bash
    media-ctl -d /dev/media0 -p
    ```

    这两项信息都在 `imx219` 实体中。

    ```text
    - entity 17: imx219 4-0010 (1 pad, 1 link, 0 routes)
                 type V4L2 subdev subtype Sensor flags 0
                 device node name /dev/v4l-subdev2
    ```

曝光和增益属于传感器控制项，在 `imx219` 子设备上设置。

```bash
v4l2-ctl -d /dev/v4l-subdev2 --set-ctrl=analogue_gain=200
v4l2-ctl -d /dev/v4l-subdev2 --set-ctrl=exposure=3000
```

#### 采集一帧图像 {#application-development-camera-and-video--capture-a-frame}

```bash
gst-launch-1.0 v4l2src device=/dev/videoN num-buffers=1 \
  ! "video/x-bayer,width=1920,height=1080,format=rggb,framerate=30/1" \
  ! bayer2rgb ! videoconvert ! jpegenc ! filesink location=cam.jpg
```

#### GStreamer {#application-development-camera-and-video--gstreamer}

镜像在 `/opt/ti-gst-1.22/` 下提供 TI 构建的 GStreamer 1.22，包含将媒体与视觉任务交由 SoC 加速器处理的定制插件。`/usr/local/bin/gst-launch-1.0` 及相关工具均指向这一版本。

```bash
gst-inspect-1.0 --version
gst-inspect-1.0 | grep -i ti        # the TI plugins
```

#### 实时预览 {#application-development-camera-and-video--live-preview}

`kmssink` 需要 DRM master 权限，该权限由显示管理器持有，因此请先停止显示管理器。

```bash
sudo systemctl stop lightdm

gst-launch-1.0 v4l2src device=/dev/videoN \
  ! video/x-bayer,width=1920,height=1080,format=rggb,framerate=30/1 \
  ! bayer2rgb ! kmssink driver-name=tidss sync=false
```

按 Ctrl+C 停止预览。执行 `sudo systemctl start lightdm` 恢复桌面。

!!! note "注意"

    必须指定 `driver-name=tidss`。显示控制器和 GPU 都会注册 DRM 设备，哪一个成为 `card0` 可能随启动次序变化。如果不指定驱动，`kmssink` 可能连接到 GPU，导致没有画面。

### Mo 68A AI 开发 {#application-development-ai}

本章介绍面向 C7x-MMA 的 AI 模型编译、部署和基准测试。

- [AI 概述](#application-development-ai-overview) — TIDL 如何将推理任务卸载到 Mo 68A 的 C7x-MMA，以及各步骤在哪台设备上执行。
- [预编译模型](#application-development-ai-model-hub) — Mo 68A 镜像中 /opt/model_zoo 下的模型及其用途。
- [搭建工具链](#application-development-ai-toolchain) — 在 x86 电脑上为 Mo 68A 搭建 edgeai-tidl-tools 模型编译环境。
- [编译自己的模型](#application-development-ai-compile-your-own-model) — 在 x86 电脑上将模型编译为 TIDL 产物并传输到 Mo 68A。
- [推理 API](#application-development-ai-inference-apis) — 在 Mo 68A 上使用 Python 通过 ONNX Runtime 或 TFLite Runtime 调用 TIDL。
- [性能与基准测试](#application-development-ai-benchmarks) — Mo 68A 镜像内各模型的推理耗时实测值和复现方法。
- [YOLO 从检测结果到业务事件](#application-development-ai-tutorial-yolo) — 在 Mo 68A 上使用镜像自带的目标检测模型处理视频片段，并将检测结果转换为经过去抖处理的区域占用事件。
- [已知问题与错误参考](#application-development-ai-known-issues) — TIDL 错误参考、TI 算子测试覆盖范围及 Mo 68A 推理测试中的观察结果。

#### AI 概述 {#application-development-ai-overview}

Mo 68A 集成 8 TOPS AI 加速器和双核 Cortex-A72，适用于图像分类、目标检测和语义分割等应用，支持 ONNX 和 TFLite 模型。TI 的 TIDL 将受支持的子图卸载到 C7x-MMA 加速执行，其余层在 Cortex-A72 上运行。

典型流程分两步，在两台设备上完成。先在 x86 电脑上编译模型，生成 TIDL 产物，再在 Mo 68A 上用这些产物执行推理。

[![在 x86 电脑上编译模型以生成编译产物，再将模型和编译产物输入 TI SoC 执行推理并返回结果](images/mo68a-manual-59e6eca6f8adc830.png)](https://developer.inhand.com/assets/images/osrt-workflow-4855cc74a3539d11429b1bc886262f7a.png)

##### 模型推理引擎 {#application-development-ai-overview--model-inference-engines}

TIDL 支持两种部署方式，可使用业界通用的推理引擎，也可使用 TIDL 自身的原生引擎。

###### 通过开源运行时（OSRT）执行 {#application-development-ai-overview--execution-via-open-source-runtimes-osrt}

三种 OSRT 引擎分别为 ONNX Runtime、TFLite Runtime 和 TVM Runtime。应用调用其中一种，由 TIDL 将引擎连接到 C7x-MMA。

| 运行时 | 版本 | 模型格式 | TIDL 的角色 |
| --- | --- | --- | --- |
| ONNX Runtime | 1.23.0 | `.onnx` | 执行提供程序（Execution Provider） |
| TFLite Runtime | 2.12.0 | `.tflite` | 委托（Delegate） |
| TVM Runtime | 0.18.0 | `.onnx` | BYOC 后端 |

这里使用的是 TI 维护的 ONNX Runtime 分支。它增加了用于编译的 `TIDLCompilationProvider` 和用于推理的 `TIDLExecutionProvider`，PyPI 版本两者都不包含。请按[搭建工具链](#application-development-ai-toolchain)中的步骤在电脑上安装正确的 wheel 包。Mo 68A 镜像已预装该版本。

###### 原生执行（TIDL-RT） {#application-development-ai-overview--native-execution-tidl-rt}

TIDL-RT 直接在 C7x-MMA 上运行网络，上层无需开源运行时，适用于性能和安全要求严格的应用。由于 Arm 内核不参与执行，模型编译产物必须支持完全卸载。

TIDL-RT 指 C API，TIDLRUNTIME 是基于这些 API 的 Python 绑定。

##### edgeai-tidl-tools {#application-development-ai-overview--edgeai-tidl-tools}

[`edgeai-tidl-tools`](https://github.com/TexasInstruments/edgeai-tidl-tools) 是 TI 的 TIDL 代码仓库，包含模型编译器、三种 OSRT 引擎的参考示例以及 Python 和 C++ 封装 API。它同时支持 x86 电脑和 Mo 68A，在电脑上编译模型，在开发板上执行推理。两端应检出同一标签，以 Mo 68A 的 `/etc/inhand-release` 中记录的 `TIDL_TAG` 为准。

[搭建工具链](#application-development-ai-toolchain)介绍如何在电脑上安装该工具，[首次运行 NPU 示例](#getting-started-first-npu-demo)介绍如何在开发板上克隆该仓库。

##### 在 x86 电脑上编译 AI 模型 {#application-development-ai-overview--compile-ai-models-on-x86-pc}

模型只能在 x86 电脑上编译，使用 `edgeai-tidl-tools` 提供的 Python API。

具体步骤见[编译自己的模型](#application-development-ai-compile-your-own-model)。

##### 在 x86 电脑上运行 AI 推理 {#application-development-ai-overview--run-ai-inference-on-x86-pc}

同一台电脑可在主机仿真模式下使用刚编译的产物执行推理，便于在部署到 Mo 68A 前检查模型。

[在电脑上执行推理](#application-development-ai-compile-your-own-model--run-inference-on-the-pc)一节介绍了 `--infer` 命令。

##### 在 Mo 68A 上运行 AI 推理 {#application-development-ai-overview--run-ai-inference-on-mo-68a}

在开发板上有三种推理方式。

- <strong>`benchmark-inference-mo68a.py`</strong> 对镜像中 `/opt/model_zoo` 下的预编译模型进行基准测试。详见[性能与基准测试](#application-development-ai-benchmarks)。
- <strong>`basic_example.py`</strong> 是 TI 的示例。请在开发板上按镜像 `TIDL_TAG` 中记录的标签克隆 `edgeai-tidl-tools`，使用 `-r onnxrt` 或 `-r tflitert` 运行此示例。详见[首次运行 NPU 示例](#getting-started-first-npu-demo)。
- 在自己的代码中调用 <strong>ONNX / TFLite Runtime API</strong>。详见[推理 API](#application-development-ai-inference-apis)。

模型须使用编译时所用的引擎运行。

| 编译所用引擎 | 运行所用引擎 |
| --- | --- |
| ONNX Runtime | ONNX Runtime |
| TFLite Runtime | TFLite Runtime |

##### 后续步骤 {#application-development-ai-overview--next-steps}

| 步骤 | 连接位置 | 相关章节 |
| --- | --- | --- |
| 查看镜像已包含的模型 | Mo 68A | [预编译模型](#application-development-ai-model-hub) |
| 读取 `TIDL_TAG`，即电脑编译模型时必须使用的 `edgeai-tidl-tools` 标签 | Mo 68A | [版本对照表](#resource-download-version-map) |
| 按该标签安装模型编译器 | x86 电脑 | [搭建工具链](#application-development-ai-toolchain) |
| 编译并检查模型 | x86 电脑 | [编译自己的模型](#application-development-ai-compile-your-own-model) |
| 复制编译产物并运行推理 | Mo 68A | [首次运行 NPU 示例](#getting-started-first-npu-demo) |
| 在自己的 Python 代码中调用模型 | Mo 68A | [推理 API](#application-development-ai-inference-apis) |
| 查看性能基准测试结果 | Mo 68A | [性能与基准测试](#application-development-ai-benchmarks) |

#### 预编译模型 {#application-development-ai-model-hub}

镜像在 `/opt/model_zoo` 下提供了面向 C7x-MMA 编译的模型，可直接运行推理。

基准测试脚本来自 [mo-models](https://github.com/inhandnet/mo-models)。克隆仓库后，向脚本传入模型目录。

```bash
git clone --depth 1 https://github.com/inhandnet/mo-models.git
cd mo-models/products/mo68a/benchmarks
sudo python3 benchmark-inference-mo68a.py \
  /opt/model_zoo/ONR-OD-8200-yolox-nano-lite-mmdet-coco-416x416
```

[性能与基准测试](#application-development-ai-benchmarks)介绍脚本用法和实测耗时。[推理 API](#application-development-ai-inference-apis)介绍如何在自己的代码中调用模型。

##### 镜像附带的内容 {#application-development-ai-model-hub--what-the-image-ships}

| 任务 | 模型 | 格式 | 数据集 | 输入 |
| --- | --- | --- | --- | --- |
| 目标<br>检测 | ONR-OD-8200-yolox-nano-lite-mmdet-coco-416x416 | ONNX | COCO<br>80 类 | 416 × 416 |
| 目标<br>检测 | ONR-OD-8020-ssd-lite-mobv2-mmdet-coco-512x512 | ONNX | COCO<br>80 类 | 512 × 512 |
| 目标<br>检测 | ONR-OD-8220-yolox-s-lite-mmdet-coco-640x640 | ONNX | COCO<br>80 类 | 640 × 640 |
| 人脸<br>检测 | ONR-OD-8420-yolox-s-lite-mmdet-widerface-640x640 | ONNX | WIDER FACE<br>1 类 | 640 × 640 |
| 人体<br>姿态估计 | ONR-KD-7060-human-pose-yolox-s-640x640 | ONNX | COCO<br>1 类 | 640 × 640 |
| 语义<br>分割 | ONR-SS-8690-fpnlite-aspp-regnetx400mf-ade20k32-384x384 | ONNX | ADE20K<br>32 类 | 384 × 384 |
| 语义<br>分割 | ONR-SS-8610-deeplabv3lite-mobv2-ade20k32-512x512 | ONNX | ADE20K<br>32 类 | 512 × 512 |
| 语义<br>分割 | ONR-SS-7618-deeplabv3lite-mobv2-qat-robokit-768x432 | ONNX | TI Robokit<br>19 类 | 768 × 432 |

##### 预编译模型的目录结构 {#application-development-ai-model-hub--what-a-pre-compiled-model-holds}

每个模型单独存放在一个完整的目录中，命令行参数使用该目录名。

```text
ONR-OD-8200-yolox-nano-lite-mmdet-coco-416x416/
├── model/        the model and its metadata
├── artifacts/    the compiled TIDL artifacts
├── config.yaml   the compile configuration
├── dataset.yaml  what the output classes mean
├── param.yaml    pre- and postprocessing, task type
├── source.json   where the model came from
└── run.log       the compile log
```

##### 模型来源 {#application-development-ai-model-hub--where-they-come-from}

[mo-models](https://github.com/inhandnet/mo-models) 是模型目录，列出从 [edgeai-modelzoo](https://github.com/TexasInstruments/edgeai-tensorlab/tree/r11.2/edgeai-modelzoo) 中选取的模型、包含这些模型的固件版本及测量记录。

#### 搭建工具链 {#application-development-ai-toolchain}

请在 x86 电脑上编译模型，在 Mo 68A 上执行推理。本节介绍如何在电脑上安装模型编译器 `edgeai-tidl-tools`。只需安装一次，完成后即可在 `~/edgeai-tidl-tools/` 工作目录中编译模型。下一步请参见[编译自己的模型](#application-development-ai-compile-your-own-model)。

##### 主机要求 {#application-development-ai-toolchain--host-requirements}

| 组件 | 参数值 |
| --- | --- |
| 主机操作系统 | Ubuntu 22.04 |
| Python | 3.10 |

<strong>x86 电脑必须使用 Python 3.10</strong>，因为 `onnxruntime_tidl`、`tflite_runtime`、`tvm` 和 `tidlruntime` 只提供 `cp310` 版本的 wheel 包。以下使用 Python 3.10 虚拟环境隔离各项依赖。

##### 安装系统依赖 {#application-development-ai-toolchain--install-system-dependencies}

```bash
sudo apt update
sudo apt install -y libyaml-cpp-dev libglib2.0-dev python-setuptools \
  git cmake build-essential python3.10-venv
```

##### 按匹配的标签克隆 edgeai-tidl-tools {#application-development-ai-toolchain--clone-edgeai-tidl-tools-at-the-matching-tag}

在 Mo 68A 上执行 `cat /etc/inhand-release`，读取镜像对应的标签。然后在电脑的 shell 中将 `TIDL_TAG` 设为该标签，克隆 `edgeai-tidl-tools` 并检出相应标签。变量为空时，检查会中止克隆。标签和镜像中其他组件的版本见[版本对照表](#resource-download-version-map)。

```bash
git clone --branch "${TIDL_TAG:?Set TIDL_TAG first}" https://github.com/TexasInstruments/edgeai-tidl-tools.git "$HOME/edgeai-tidl-tools"
```

以下各节的命令都在 `~/edgeai-tidl-tools` 目录下执行。

##### 创建并激活 Python 3.10 虚拟环境 {#application-development-ai-toolchain--create-and-activate-a-python-310-virtualenv}

```bash
python3.10 -m venv venv
source venv/bin/activate
pip install --upgrade pip setuptools wheel
```

为节约磁盘空间和带宽，请预先安装仅支持 CPU 的 PyTorch。默认 wheel 包捆绑了 CUDA 运行时，大小约为 2.7 GB。

```bash
pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
```

##### 下载并安装工具和依赖 {#application-development-ai-toolchain--download-and-install-tools-and-dependencies}

`setup.sh` 将 TIDL 工具下载并安装到 `tools/` 下，每种 SoC 约需 1.6 GB，同时会安装示例所需的依赖。

```bash
export SOC=J721S2
./scripts/setup/setup.sh
```

#### 编译自己的模型 {#application-development-ai-compile-your-own-model}

编译将 ONNX 或 TFLite 模型转换成针对硬件优化的 TIDL 产物，供 C7x-MMA 执行加速推理。模型编译只能在 x86 电脑上完成，使用[搭建工具链](#application-development-ai-toolchain)一节中安装的工具。

##### 模型编译简介 {#application-development-ai-compile-your-own-model--model-compilation-introduction}

模型编译会转换并优化 ONNX、TensorFlow Lite 等格式的神经网络模型，使其能在 Mo 68A 的 C7x-MMA 上高效执行。与在 Cortex-A72 上直接运行原始模型相比，性能和能效均可显著提高。

编译主要包括以下步骤。

- <strong>解析</strong>。分析模型结构，找出能卸载到 C7x-MMA 的算子。
- <strong>计算图优化</strong>。TIDL 软件在内部执行优化，以支持相应算子并提高性能。
- <strong>量化和校准</strong>。将浮点运算转换为定点运算。
- <strong>内存规划</strong>。针对 Mo 68A 优化内存使用和数据布局。

##### 设置环境变量 {#application-development-ai-compile-your-own-model--setup-environment-variables}

`setup_env.sh` 设置 TIDL 工具所需的环境变量。

```bash
cd ~/edgeai-tidl-tools
source venv/bin/activate
source ./scripts/setup/setup_env.sh J721S2
```

!!! note "注意"

    编译和推理过程中，环境变量缺失是常见的出错原因。

##### 编译示例模型 {#application-development-ai-compile-your-own-model--compile-the-example-models}

执行以下命令。

```bash
cd runtimes/examples/python/basic_example
python3 basic_example.py --config ./config.yaml -r onnxrt   --compile
python3 basic_example.py --config ./config.yaml -r tflitert --compile
```

模型编译产物将保存到 `~/edgeai-tidl-tools/runtimes/examples/model-artifacts/`。

<strong>编译注意事项</strong>

<strong>推理速度</strong>。所有算子均在 C7x-MMA 上执行且无需 CPU 参与时，模型实现完全卸载，推理速度最快，能效最高。

编译时会输出每个模型的子图信息摘要（Subgraph Information Summary）。以下以 `ss-ort-deeplabv3lite_mobilenetv2` 为例。

```text
------------------------- Subgraph Information Summary -------------------------
--------------------------------------------------------------------------------
|          Core           |      No. of Nodes       |   Number of Subgraphs   |
--------------------------------------------------------------------------------
| C7x                     |                     124 |                       1 |
| CPU                     |                       0 |                       x |
--------------------------------------------------------------------------------
```

- `C7x` 表示卸载到 C7x-MMA 的节点。
- `CPU` 表示将在 Cortex-A72 上运行的节点。

该模型已完全卸载。全部 124 个节点都在一个子图中，CPU 不运行任何节点。

<strong>推理精度</strong>。编译时使用样本输入量化模型。应选择与实际应用场景相符的输入，并将其与精度评测数据集分开。

##### 在电脑上执行推理 {#application-development-ai-compile-your-own-model--run-inference-on-the-pc}

将相同命令中的 `--compile` 改为 `--infer` 后执行。电脑会以主机仿真模式运行编译产物，可在部署到 Mo 68A 前检查环境和模型。

```bash
python3 basic_example.py --config ./config.yaml -r onnxrt   --infer
python3 basic_example.py --config ./config.yaml -r tflitert --infer
```

输出将保存到 `~/edgeai-tidl-tools/runtimes/examples/python/basic_example/outputs/{model_name}/offload/frame_{frame_num}/`。

##### 传输模型编译产物 {#application-development-ai-compile-your-own-model--transfer-compiled-model-artifacts}

按照[首次运行 NPU 示例](#getting-started-first-npu-demo)中的步骤完成一次板端设置后，将模型及编译产物传至 Mo 68A 进行板端推理。请在电脑上将 `BOARD_USER` 和 `BOARD_IP` 分别设为开发板的登录名和 IP 地址。

```bash
cd ~/edgeai-tidl-tools/runtimes/examples && tar -czf - data/ model-artifacts/ \
  | ssh "${BOARD_USER:?Set BOARD_USER}@${BOARD_IP:?Set BOARD_IP}" \
      "cd ~/edgeai-tidl-tools/runtimes/examples && tar -xzf -"
```

##### 自己的模型 {#application-development-ai-compile-your-own-model--your-own-model}

自己的模型也采用相同步骤。先在电脑上编译，再将模型和编译产物传到 Mo 68A 上进行板端推理。

#### 推理 API {#application-development-ai-inference-apis}

TIDL 为 ONNX 和 TensorFlow Lite 模型提供 Python 接口。通过这些 API，应用可将推理任务卸载到 C7x-MMA 加速执行，推理代码仍使用标准运行时 API。

Mo 68A 的 `python3` 指向 Python 3.12，TIDL 软件包也安装在该版本下。在 C7x-MMA 上推理还需 root 权限。

```bash
cd ~/edgeai-tidl-tools/runtimes/examples
sudo python3 infer_onnx.py
```

若未使用 `sudo`，创建会话时会失败，并显示与版本不匹配时相同的错误信息。

```text
onnxruntime.capi.onnxruntime_pybind11_state.Fail: [ONNXRuntimeError] : 1 :
FAIL : Create state function failed. Return value:-1
```

##### Python API {#application-development-ai-inference-apis--python-apis}

两种运行时接入 TIDL 的方式不同。ONNX Runtime 使用执行提供程序，TFLite Runtime 使用委托。两者都从[首次运行 NPU 示例](#getting-started-first-npu-demo)中指定的解压目录读取电脑传来的编译产物。请将两个脚本都保存到该目录 `~/edgeai-tidl-tools/runtimes/examples` 并在其中执行。下文的路径都相对于该目录。

TI 的仓库还提供运行时封装 API，包括 `ONNXRT`、`TFLiteRT`、`TIDLRT` 和 `TVMRT`，让四种运行时使用一套相同的调用方式。TI 自带示例也使用这些 API。

###### ONNX Runtime {#application-development-ai-inference-apis--onnx-runtime}

ONNX 模型由 ONNX Runtime 运行，使用 TIDL 作为执行提供程序。将其指向编译产物目录，并同时指定 CPU 提供程序以执行 TIDL 未接管的节点。

`infer_onnx.py`

```python
import numpy as np
import onnxruntime as ort

model_path = "data/models/resnet18_opset9.onnx"
artifacts_dir = "model-artifacts/cl-ort-resnet18-v1/artifacts"

session = ort.InferenceSession(
    model_path,
    providers=["TIDLExecutionProvider", "CPUExecutionProvider"],
    provider_options=[{"artifacts_folder": artifacts_dir}, {}],
)

inp = session.get_inputs()[0]
outputs = session.run(None, {inp.name: np.zeros(inp.shape, np.float32)})
print(outputs[0].shape)
```

脚本会输出张量形状 `(1, 1000)`。

###### TFLite Runtime {#application-development-ai-inference-apis--tflite-runtime}

TensorFlow Lite 模型由 TFLite Runtime 运行，使用 TIDL 作为委托，传入相同的 `artifacts_folder`。

`infer_tflite.py`

```python
import numpy as np
import tflite_runtime.interpreter as tflite

model_path = "data/models/mobilenet_v1_1.0_224.tflite"
artifacts_dir = "model-artifacts/cl-tfl-mobilenet_v1_1.0_224/artifacts"

interpreter = tflite.Interpreter(
    model_path=model_path,
    experimental_delegates=[
        tflite.load_delegate(
            "/usr/lib/libtidl_tfl_delegate.so",
            {"artifacts_folder": artifacts_dir},
        )
    ],
)
interpreter.allocate_tensors()

inp = interpreter.get_input_details()[0]
interpreter.set_tensor(inp["index"], np.zeros(inp["shape"], inp["dtype"]))
interpreter.invoke()

out = interpreter.get_output_details()[0]
print(interpreter.get_tensor(out["index"]).shape)
```

脚本会输出张量形状 `(1, 1001)`。

#### 性能与基准测试 {#application-development-ai-benchmarks}

本节列出镜像内各模型在 C7x-MMA 和 Cortex-A72 上的实测推理耗时。

##### C7x-MMA 上的毫秒级推理 {#application-development-ai-benchmarks--inference-via-c7x-mma-runs-in-milliseconds}

每个模型均测试两次，一次使用 C7x-MMA，另一次使用 Cortex-A72 内核。

| 模型 | 通过<br>C7x-MMA（ms） | 通过<br>Cortex-A72（ms） | 加速比 | 输入尺寸 |
| --- | --- | --- | --- | --- |
| `od-8200` | <strong>5.10</strong> | 551 | 108× | 416 × 416 |
| `od-8020` | <strong>8.21</strong> | 2605 | 317× | 512 × 512 |
| `od-8220` | <strong>13.18</strong> | 3078 | 233× | 640 × 640 |
| `od-8420` | <strong>11.65</strong> | 2919 | 250× | 640 × 640 |
| `kd-7060` | <strong>14.08</strong> | 3602 | 256× | 640 × 640 |
| `ss-8690` | <strong>9.60</strong> | 1368 | 142× | 384 × 384 |
| `ss-8610` | <strong>10.94</strong> | 3614 | 330× | 512 × 512 |
| `ss-7618` | <strong>17.25</strong> | 5127 | 297× | 768 × 432 |

测量条件

- 使用一块 Mo 68A，TIDL 版本为 `11_02_17_00`。
- 各项推理耗时均为 100 次调用的中位数。
- 每个模型均在同一测试会话中使用两种后端测量，每次运行前空闲 3 分钟。
- Cortex-A72 测试使用两个内核。
- 输入全为零，因此耗时仅反映计算图的执行时间，无法评价检测质量。
- 每个模型均已完全卸载到 C7x-MMA。

##### C7x-MMA 推理测量明细 {#application-development-ai-benchmarks--more-detailed-inference-measurements-via-c7x-mma}

| 模型 | 平均值 | 中位数 | p95 | 最小值 | 最大值 |
| --- | --- | --- | --- | --- | --- |
| `od-8200` | 5.11 ms | 5.10 ms | 5.18 ms | 5.06 ms | 5.31 ms |
| `od-8020` | 8.22 ms | 8.21 ms | 8.29 ms | 8.12 ms | 8.36 ms |
| `od-8220` | 13.30 ms | 13.18 ms | 13.68 ms | 13.13 ms | 15.96 ms |
| `od-8420` | 11.83 ms | 11.65 ms | 12.22 ms | 11.58 ms | 18.39 ms |
| `kd-7060` | 14.15 ms | 14.08 ms | 14.38 ms | 13.98 ms | 17.01 ms |
| `ss-8690` | 9.61 ms | 9.60 ms | 9.69 ms | 9.55 ms | 9.99 ms |
| `ss-8610` | 11.14 ms | 10.94 ms | 11.65 ms | 10.86 ms | 15.42 ms |
| `ss-7618` | 17.48 ms | 17.25 ms | 18.02 ms | 17.11 ms | 25.41 ms |

所有模型的平均值都高于中位数。每 100 次调用中都有少数较慢的调用拉高了平均值。

##### 复现上述推理耗时 {#application-development-ai-benchmarks--reproduce-these-inference-times}

脚本和上表的测量记录位于 [mo-models](https://github.com/inhandnet/mo-models)。

```bash
git clone --depth 1 https://github.com/inhandnet/mo-models.git
cd mo-models/products/mo68a/benchmarks
```

使用 C7x-MMA 运行。

```bash
sudo python3 benchmark-inference-mo68a.py \
  /opt/model_zoo/ONR-OD-8200-yolox-nano-lite-mmdet-coco-416x416
```

使用 Cortex-A72 内核运行。

```bash
sudo python3 benchmark-inference-mo68a.py \
  /opt/model_zoo/ONR-OD-8200-yolox-nano-lite-mmdet-coco-416x416 \
  --cpu
```

##### 测试自己的模型 {#application-development-ai-benchmarks--benchmark-your-own-model}

此脚本用于测试 ONNX 模型。每个模型使用单独的目录，布局如下。

```text
my-model/
├── model/
│   └── <your-model>.onnx
└── artifacts/
    ├── allowedNode.txt
    ├── onnxrtMetaData.txt
    ├── subgraph_0_tidl_io_1.bin
    └── subgraph_0_tidl_net.bin
```

按照[编译自己的模型](#application-development-ai-compile-your-own-model)中的步骤操作后，`.onnx` 文件位于 `data/models/`，编译产物位于 `model-artifacts/<model>/artifacts/`。请先将两者复制到同一目录。

使用 C7x-MMA 运行。

```bash
sudo python3 benchmark-inference-mo68a.py ~/my-model
```

使用 Cortex-A72 内核运行。

```bash
sudo python3 benchmark-inference-mo68a.py ~/my-model --cpu
```

检查运行时输出的卸载信息。仅部分卸载的模型无法与上表数据直接比较。

#### YOLO 从检测结果到业务事件 {#application-development-ai-tutorial-yolo}

本节构建一个便于检查的小型业务应用。它在视频片段中检测 COCO 的 `person` 类别，逐一判断检测结果是否落入配置的占用区域。每当区域被占用或清空时，应用会在去抖后发送事件，供仪表盘展示或操作员在队列中复核。

本节使用开发板上已有的目标检测模型 `ONR-OD-8220-yolox-s-lite-mmdet-coco-640x640`。它是固件自带的[预编译模型](#application-development-ai-model-hub)之一，其编译产物与设备的 TIDL 版本和 ONNX Runtime 匹配。

[![Mo 68A 在仓库视频上的输出，包括检测框、区域轮廓和逐帧推理耗时](images/mo68a-manual-ad147952c955bd71.gif)](https://developer.inhand.com/assets/images/mo68a-zone-preview-377b9cd2d89f9c9138c873d1f37fe1f2.gif)

!!! warning "仅用于演示，不能作为安全系统"

    视频片段为第三方开放许可素材，不代表客户部署案例或第三方背书。标出的区域仅供演示。检测模型可能漏检人员，因此区域清空事件或空检测列表均不能证明区域内无人。

##### 1. 克隆示例 {#application-development-ai-tutorial-yolo--1-clone-the-example}

在开发板上执行以下命令。

```bash
cd ~
git clone --depth 1 https://github.com/inhandnet/mo-examples.git
cd mo-examples/products/mo68a/ai/zone-demo
```

该目录包含应用程序、区域配置以及一段已获授权的 611 帧仓库视频，可用于运行示例。

##### 2. 配置占用区域 {#application-development-ai-tutorial-yolo--2-configure-the-occupancy-zone}

`zone.json` 已针对随附视频配置好，可直接运行。其中使用归一化图像坐标定义凸多边形，左上角为 `[0,0]`，右下角为 `[1,1]`。

```json
{
  "schema_version": 1,
  "zone_id": "demo_aisle",
  "polygon": [[0.62, 0.55], [0.74, 0.55], [0.74, 0.83], [0.62, 0.83]],
  "score_threshold": 0.4,
  "dwell_seconds": 0.5,
  "clear_seconds": 0.5
}
```

- 当行人检测框底边的中点落在多边形内部时，判定此人位于区域内。这是对图像中位置的近似判断，无法表示地面上的实际位置。
- 在区域内连续检测到人员达 `dwell_seconds` 时，发出 `zone_occupied` 事件。连续 `clear_seconds` 未检测到人员时，发出 `zone_cleared` 事件。两者均使用源视频的时间戳。
- 模型会在输出给应用前丢弃分数低于 0.3 的检测结果，因此将 `score_threshold` 设为低于 0.3 的值也无法找回这些结果。提高阈值可以减少误检，但可能增加漏检。

##### 3. 运行示例 {#application-development-ai-tutorial-yolo--3-run-it}

在开发板上执行以下命令。

```bash
sudo python3 run_video.py --video inputs/evaluation.mp4 --output results
```

必须使用 `sudo`，因为 TIDL 推理只能以 root 身份运行。处理 611 帧视频约需 54 秒。每次运行都要用 `--output` 指定新目录，程序不会写入已有目录。

未指定 `--model` 时，默认使用 `ONR-OD-8220-yolox-s-lite-mmdet-coco-640x640`。如需使用其他预编译模型，请将该模型在 `/opt/model_zoo` 下的目录传给 `--model`。以下以更小的 YOLOX-nano-lite 为例。

```bash
sudo python3 run_video.py --video inputs/evaluation.mp4 --output results-8200 \
  --model /opt/model_zoo/ONR-OD-8200-yolox-nano-lite-mmdet-coco-416x416
```

较小的模型速度更快，但检测到的人数更少，事件结果也会相应变化。自行编译模型的方法见[编译自己的模型](#application-development-ai-compile-your-own-model)。

##### 4. 运行结果 {#application-development-ai-tutorial-yolo--4-what-the-run-produces}

使用 `--output results` 时，程序将记录、带标注的视频和事件帧写到开发板的 `~/mo-examples/products/mo68a/ai/zone-demo/results/` 目录下。

| 输出 | 用途 |
| --- | --- |
| `events.jsonl` | 每次区域变为占用或清空状态时生成一个 JSON 对象，供其他系统读取 |
| `events.csv` | 以表格形式记录相同的状态变化 |
| `frames.jsonl` | 每帧一行，包含源视频时间戳、各检测结果及其是否位于区域内、区域状态和该帧推理耗时 |
| `summary.json` | 运行记录，包括是否完成、程序与输入、设置、计时和事件 |
| `annotated.avi` | 由每个已处理帧组成的 MJPEG 视频，叠加检测结果、区域和状态信息 |
| `first-frame.jpg` | 处理后的第一帧，带标注 |
| `event-NNNN.jpg` | 每个事件一张，显示事件发出时带标注的画面 |

在开发板上读取本次运行生成的事件。

```bash
cat results/events.jsonl
```

使用随附视频和模型时，将输出两个事件。

```json
{"event": "zone_occupied", "detected_since_s": 6.8, "zone_id": "demo_aisle", "source_time_s": 7.3, "people_inside": 1}
{"event": "zone_cleared", "detected_since_s": 6.8, "occupancy_duration_s": 2.333333333333333, "zone_id": "demo_aisle", "source_time_s": 9.633333333333333, "people_inside": 0}
```

应用统计落入区域的检测框数量，不跨帧跟踪个人。因此同一个占用时段内可能先后出现不同的人。`occupancy_duration_s` 衡量区域被占用的时长，从 `detected_since_s` 算到区域变空的时刻，不含随后 `clear_seconds` 的等待时间。

##### 5. 取回并检查结果 {#application-development-ai-tutorial-yolo--5-retrieve-and-inspect-the-results}

结果保存在开发板上。在电脑上将 `BOARD_USER` 和 `BOARD_IP` 分别设为开发板的登录名和 IP 地址，然后将结果复制到电脑。

```bash
scp -r "${BOARD_USER:?Set BOARD_USER}@${BOARD_IP:?Set BOARD_IP}":~/mo-examples/products/mo68a/ai/zone-demo/results .
```

`annotated.avi` 采用 MJPEG 编码，可用桌面播放器打开。下方视频由同一输出转码而成，采用 H.264 编码并封装为 MP4，方便浏览器播放。

[![结果视频预览](images/mo68a-manual-f797e5e0f351f3af.jpg)](https://developer.inhand.com/docs/img/application-development/ai/mo68a-zone-result.mp4)

[下载结果视频](https://developer.inhand.com/docs/img/application-development/ai/mo68a-zone-result.mp4).

视频保留了原始时间轴，播放帧率为源视频的 30 fps。开发板实际处理速度为 11.3 fps。

仅凭视频中的检测框无法判断应用是否正确。事件异常时，`frames.jsonl` 可帮助区分两种原因。该文件逐帧记录模型检测到了什么，以及每个框是否落入区域内。

##### 来源与许可 {#application-development-ai-tutorial-yolo--sources-and-licenses}

视频片段取自 domdomegg 创作的 [Loading docks 1](https://commons.wikimedia.org/wiki/File:Amazon_warehouse_BHX4_loading_docks_1.webm)（修订号 929950166），采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 许可。原片已裁剪为 1280 × 720，转换为恒定 30 fps，并移除音频。结果视频增加了检测标记、示意区域、时间戳和署名栏。分享时请保留署名。版权许可不涵盖商标、隐私或肖像等人格权益。

#### 已知问题与错误参考 {#application-development-ai-known-issues}

本节列出在 Mo 68A 上编译和运行 TIDL 模型时可能出现的错误、TI 测试报告覆盖的算子，以及我们在测试中的观察结果。可据此排查模型无法卸载到 C7x-MMA 或运行失败的原因。

!!! info "说明"

    本节适用版本为固件 V1.1.1、TI SDK 11.01.00.03、TIDL_TAG 11_02_17_00、ONNX Runtime 1.23.0、TFLite Runtime 2.12.0。下文引用的 TI AM68A 算子报告使用该 TIDL 版本生成，TI 针对 SDK 11.01.00.03 和 11.02.00.04 发布了这份报告。

##### 常见错误 {#application-development-ai-known-issues--errors-you-may-see}

| 现象 | 处理方法 |
| --- | --- |
| `Create state function failed. Return value:-1` | 使用 `sudo` 运行推理，C7x-MMA 推理需要 root 权限。如已这样做，请使用 `/etc/inhand-release` 中列出的 `TIDL_TAG` 重新编译模型。 |
| `Network version - ..., Expected version - ...` | 编译模型所用版本与固件不一致。请使用匹配板端固件的标签重新编译。 |
| `libtidl_onnxrt_EP.so: cannot open shared object file` | 在电脑上的 `edgeai-tidl-tools` 目录中，先执行 `source ./scripts/setup/setup_env.sh J721S2` 再编译。 |
| 模型针对其他 SoC 编译 | 编译时将 `SOC` 设为 `J721S2`。为 J721S2 构建的产物无法在 AM62A 上运行，AM62A 的产物也无法在本板上运行。 |
| 编译因内存规划失败而结束 | TI 预计此类模型无法在设备上运行。详见 TI 的[调试指南](https://github.com/TexasInstruments/edgeai-tidl-tools/blob/11_02_17_00/docs/debugging.md)。 |

!!! warning "警告"

    板端推理要求 `/boot/uEnv.txt` 的 `name_overlays` 中包含 `ti/k3-j721s2-vision-apps.dtbo`。固件默认启用此覆盖层。编辑 `name_overlays` 时请勿移除它。

##### TI 测试报告中的算子 {#application-development-ai-known-issues--operators-in-tis-test-report}

TI 在 edgeai-tidl-tools 仓库中发布了该 TIDL 版本对应的 AM68A 算子测试报告，分别为[8 位报告](https://github.com/TexasInstruments/edgeai-tidl-tools/blob/11_02_17_00/test/reports/Operator_Test_Report_J721S2_AM68A_8bit.xlsx)和[16 位报告](https://github.com/TexasInstruments/edgeai-tidl-tools/blob/11_02_17_00/test/reports/Operator_Test_Report_J721S2_AM68A_16bit.xlsx)。

以下数字为板端测试通过用例数与总用例数之比，先列 8 位，再列 16 位。结果仅反映这些测试用例，不能据此断定某个算子在所有条件下的支持情况。各用例覆盖的形状和属性见报告。

| 算子 | 8 位 | 16 位 |
| --- | --- | --- |
| Relu | 22/22 | 22/22 |
| HardSwish | 22/22 | 22/22 |
| Sigmoid | 22/22 | 22/22 |
| Mish | 22/22 | 22/22 |
| Tanh | 22/22 | 22/22 |
| LeakyRelu | 32/32 | 32/32 |
| Abs | 22/22 | 0/22 |
| Acos | 22/22 | 0/22 |
| Cosh | 22/22 | 0/22 |
| HardSigmoid | 250/256 | 0/256 |
| Tan | 0/22 | 8/22 |
| Floor | 4/22 | 11/22 |
| Round | 21/22 | 3/22 |
| Ceil | 22/22 | 5/22 |
| GatherElements | 58/150 | 58/150 |
| NonZero | 11/100 | 11/100 |

!!! warning "警告"

    Abs、Acos、Cosh 和 HardSigmoid 在电脑上的 16 位测试通过，但在开发板上所有用例都失败。即使模型能编译并通过电脑仿真，板端运行仍可能失败，请务必在开发板上验证。

##### 未完全卸载的模型 {#application-development-ai-known-issues--models-that-are-not-fully-offloaded}

TI 报告中的以下算子均未卸载到 TIDL（TIDL Offloads 为 0），包括 Acosh、Celu、Dropout、Identity、Pow、Selu、Sign、Softplus、Softsign。模型中包含这些算子时，相应部分将在 Cortex-A72 上运行。速度会降低，但不一定运行失败。

要检查模型的卸载比例，请查看 ONNX Runtime 输出的 `Offloaded Nodes` 和 `Total Nodes`。只有全部节点都在 C7x-MMA 上运行时，两者才会相等。

```text
Final number of subgraphs created are : 1, - Offloaded Nodes - 124, Total Nodes - 124
```

##### 在 Mo 68A 上运行 YOLO26n {#application-development-ai-known-issues--yolo26n-on-mo-68a}

Mo 68A 可以运行 YOLO26n。我们在 2026 年 11 月的展会演示中使用了该模型。

运行条件

| 物品 | 配置 |
| --- | --- |
| 模型 | 微调后的 YOLO26n，3 个类别，640 × 640 输入，16 位 |
| TIDL 版本 | 11_01_06_00 |
| 程序 | C++，两路 USB 摄像头，每路为 640 × 360、30 fps，输出至 DisplayPort 显示器 |
| 卸载情况 | 409 个节点中的 352 个在 C7x-MMA 的 1 个 TIDL 子图中运行，其余节点（检测头后处理）在 Cortex-A72 上运行 |

在一块 Mo 68A 上测得以下结果。

| 指标 | 结果 |
| --- | --- |
| 单次推理耗时中位数 | 34.2 ms（固定图像运行 40 次，舍弃前 5 次） |
| 单路摄像头分析帧率 | 11.5 fps |
| 两路摄像头合计分析帧率 | 23.1 fps |
| 显示帧率 | 29.6 fps |
| CPU 使用率中位数 | 76% |
| 运行时长 | 58 分 44 秒 |

本次运行的局限

- 每路摄像头都出现了 3 次持续 250 ms 或更长的显示中断，最长约 1 秒。
- 这些数据仅记录一次演示，无法用于判断长期稳定性或检测精度。
- 当前固件 V1.1.1 附带 TIDL 11_02_17_00。我们尚未在此版本上复测，请使用该标签重新编译模型。
- 在产品中使用前，请检查模型的许可条款。

###### 编译 YOLO26n {#application-development-ai-known-issues--compile-yolo26n}

以下两点均来自使用 TIDL 11_01_06_00 的电脑仿真。

TI 模型卡片链接的 YOLO26n COCO ONNX 文件包含重复的形状记录。965 条 `value_info` 记录中有 559 条重复，导致编译器错误读取维度。请清除过时的 `value_info` 条目，将批大小固定为 1，重新执行形状推断，并保留网络末端的后处理在 CPU 上执行。随后 16 位模型可成功编译，397 个节点中的 354 个位于 2 个 TIDL 子图中。

使用编译后的模型前请对比输出。对同样的 10 张图像，浮点模型检测出 11 个框，16 位仿真匹配了全部 11 个，8 位仿真只匹配了 4 个。请使用 16 位并用自己的图像验证结果。样本量较小，不能用作精度基准。

##### 程序退出时释放资源 {#application-development-ai-known-issues--release-resources-when-your-program-exits}

长时间运行的摄像头推理程序应在退出时释放资源。在功耗测试中，AI 程序收到停止请求后未自行退出，必须由监控进程强制终止（退出码 -9）。后续检查确认资源已释放。请在程序中处理退出信号，依次停止摄像头和推理。

这些现象来自安装 TIDL 11_01_06_00 的测试环境。该版本早于当前固件所用版本，不能据此判断当前固件的表现。

##### 寻求帮助前收集日志 {#application-development-ai-known-issues--collect-logs-before-you-ask-for-help}

请提供以下资料，便于我们复现问题。

1. 在开发板上执行以下命令并附上输出。

```bash
cat /etc/inhand-release
```

2. 完整编译日志。
3. 编译器 `artifacts` 目录中的 `allowedNode.txt` 文件。
4. 运行失败时的完整输出。

TI 的调试说明见[调试指南](https://github.com/TexasInstruments/edgeai-tidl-tools/blob/11_02_17_00/docs/debugging.md)和[算子文档](https://github.com/TexasInstruments/edgeai-tidl-tools/blob/11_02_17_00/docs/operators.md)。

##### 相关章节 {#application-development-ai-known-issues--related-pages}

- [编译自己的模型](#application-development-ai-compile-your-own-model)
- [搭建工具链](#application-development-ai-toolchain)
- [推理 API](#application-development-ai-inference-apis)

### GPIO 与外设 {#application-development-gpio-and-peripherals}

J11 是 40 针排针，采用标准 HAT 布局和引脚编号，提供 GPIO、SPI、UART、I2S 和 PWM。

!!! warning "警告"

    I/O 电压为 <strong>3.3 V</strong>。向 GPIO 引脚接入 5 V 信号可能损坏 SoC。2 脚和 4 脚可为 HAT 提供 5 V 电源，但所有信号引脚均不耐受 5 V。

#### 两个 GPIO 域 {#application-development-gpio-and-peripherals--two-gpio-domains}

排针上的信号来自两个不同的控制器，因此需根据引脚选择对应的 GPIO 芯片。

| 域 | 芯片 | 排针引脚 |
| --- | --- | --- |
| WKUP | `gpiochip0` | 11, 15, 22, 27, 28 |
| 主域 | `gpiochip1` | 所有其他 GPIO 引脚 |

```bash
gpiodetect
```

```text
gpiochip0 [42110000.gpio] (89 lines)
gpiochip1 [600000.gpio]   (66 lines)
gpiochip2 [0-0048]        (11 lines)
```

`gpiochip2` 对应的是 PMIC，与排针无关。

#### GPIO {#application-development-gpio-and-peripherals--gpio}

开发板使用 Linux GPIO 字符设备，已预装 `gpiod` 工具。请使用芯片和线路编号寻址，不可直接使用排针的物理引脚号。

```bash
gpioinfo -c gpiochip1        # what each line is and whether it is in use

gpioget -c gpiochip1 0       # read GPIO0_0, header pin 13
gpioset -c gpiochip1 0=1     # drive it high
gpioset -c gpiochip1 0=0     # and low

gpioget -c gpiochip0 60      # WKUP_GPIO0_60, header pin 11
```

线路编号可从信号名读出。`GPIO0_30` 是 `gpiochip1` 上的 30 号线，`WKUP_GPIO0_60` 是 `gpiochip0` 上的 60 号线。

#### I2C {#application-development-gpio-and-peripherals--i2c}

两条 I2C 总线引出到排针，第三条供板载设备使用。

!!! warning "警告"

    `/dev/i2c-N` 的编号取决于设备探测顺序，<strong>会因镜像或启动次序不同而改变</strong>。请用控制器地址识别总线，避免沿用上次看到的编号。

```bash
for b in /sys/bus/i2c/devices/i2c-*; do
  echo "$(basename "$b") $(basename "$(readlink -f "$b/of_node")")"
done
```

| 控制器 | 地址 | 连接对象 |
| --- | --- | --- |
| WKUP I2C0 | `i2c@42120000` | 排针的 27、28 脚 |
| MAIN I2C0 | `i2c@2000000` | 排针的 3、5 脚 |
| MAIN I2C1 | `i2c@2010000` | 板载 EEPROM 和 RTC |

扫描上面循环列出的排针控制器对应的总线。请先将 `I2C_BUS` 设为该总线编号。变量为空时不会执行扫描。

```bash
i2cdetect -y "${I2C_BUS:?Set I2C_BUS}"
```

不同总线上的地址可能重复，因此扫描结果必须结合总线判断。例如，多条总线上都可能有设备响应 `0x50`。

#### SPI、UART 和 PWM {#application-development-gpio-and-peripherals--spi-uart-and-pwm}

| 功能 | 排针引脚 |
| --- | --- |
| SPI5 | 19 MOSI, 21 MISO, 23 CLK, 24 CS0, 26 CS1 |
| UART5 | 8 TXD, 10 RXD |
| PWM | 32 (ECAP0), 33 (PWM5_B) |
| I2S | 12 CLK, 35 FS, 38 DIN, 40 DOUT |

排针上的 UART5 与 J6 调试控制台相互独立。J6 用的是 UART8，保留给系统使用。

若 HAT 所需的引脚复用方式与默认配置不同，需使用设备树覆盖层。详见[设备树覆盖层](#system-configuration-device-tree-overlays)。

## Mo 68A 硬件开发 {#hardware-development}

先查阅规格并识别连接器，再针对目标开发板核对供电、散热和机械适配。各节分别标明公布的额定值、设计参考和实测记录。

### 硬件指南 {#hardware-development--hardware-guides}

| 指南 | 主要内容 |
| --- | --- |
| [概述与规格](#hardware-development-overview) | 产品规格、配置和验证范围 |
| [硬件接口](#hardware-development-hardware-interfaces) | 连接器位置图、电气要求和扩展信号 |
| [供电与散热](#hardware-development-power-and-thermal) | 额定供电参数、实测负载、散热和传感器读数 |
| [机械结构](#hardware-development-mechanical) | 二维图纸、STEP 模型、尺寸和机壳预留空间 |
| [原理图](#hardware-development-schematics) | 电路文件、图页索引以及来源和修订说明 |
| [硬件修订版本](#hardware-development-hardware-revisions) | PCB 与装配版本识别、文档版本 |

### 硬件文件 {#hardware-development--hardware-files}

在[资源下载](#resource-download)中可获取规格书、原理图、元件位号图、二维机械图、DXF 机械图、STEP 三维模型和 40 针排针引脚定义。请在设计记录中保留每个文件的版本和 SHA-256 校验值。

### 概述与规格 {#hardware-development-overview}

Mo 68A 采用 <strong>TI TDA4VE88</strong> SoC，集成两个 2.0 GHz Arm Cortex-A72 内核和两个 C7x DSP，其中一个配有矩阵乘法加速器（MMA），AI 推理总峰值算力为 <strong>8 TOPS</strong>。开发板支持 4K60 视频编解码、Mini DisplayPort 和 USB 3.0，板形尺寸与 Mo 62A 相同，均为 85 × 56 mm。

[![Mo 68A 开发板元件面俯视图](images/mo68a-manual-c18ff6182229b46e.png)](https://developer.inhand.com/docs/img/boards/mo-68a.png)

#### 规格 {#hardware-development-overview--specifications}

##### 硬件 {#hardware-development-overview--hardware}

| 参数 | 规格 |
| --- | --- |
| 处理器 | TI TDA4VE88, 2 × Arm Cortex-A72 @ 2.0 GHz |
| AI 加速器 | 2 个 C7x DSP，其中一个配有 MMA，总峰值算力为 8 TOPS |
| ISP 与视觉处理 | 片上 ISP + VPAC（RGB-IR、WDR、LDC） |
| 视频 | 4K60 视频编解码 |
| 内存 | LPDDR4，4 / 8 GB（默认 8 GB），型号为 Mo68A-4G-DC / Mo68A-8G-DC |
| 存储 | microSD 卡 |
| 以太网 | 1 个千兆以太网口 |
| USB | 4 个 USB 3.0 Type-A 接口 |
| PCIe | 1 路 PCIe 3.0，默认关闭 |
| 显示 | Mini DisplayPort，-DC 型号另提供 MIPI0 DSI（J24） |
| 摄像头 | -DC 型号提供 MIPI1 CSI-2（J25），其他模式取决于硬件 |
| 音频 | 由 40 针排针引出的 I²S |
| 扩展 | 40 针排针，支持 GPIO / I²C / I²S / SPI / UART / PCM，3.3 V 逻辑电平。请核对引脚定义和软件支持情况 |
| 调试 | 1 路 TTL UART 控制台 |
| 风扇 | 1 个 4 针风扇接口（5 V / PWM / GND / TACH） |
| 按键 | 1 个复位按键 |
| 指示灯 | PWR, STATUS |
| RTC | 支持，可由电池备份供电 |

##### 无线连接 {#hardware-development-overview--wireless}

| 参数 | 规格 |
| --- | --- |
| Wi-Fi / 蓝牙 | 无板载无线模块，可使用 USB 适配器（见配件） |

##### 供电与机械规格 {#hardware-development-overview--power--mechanical}

| 参数 | 规格 |
| --- | --- |
| 电源输入 | USB Type-C, 5 V / 5 A |
| 功耗 | 最大额定值为 25 W，该数值不代表实测负载功耗 |
| 散热 | 必须主动散热，提供 4 针风扇接口，是否随附风扇取决于订单 |
| 尺寸与重量 | 85 × 56 mm, 53 g |
| 工作温度 | 0 – 50 °C |
| 存储温度 | -20 – 70 °C |

##### 软件 {#hardware-development-overview--software}

| 参数 | 规格 |
| --- | --- |
| 操作系统 | Debian 13（Trixie），Linux 内核 6.12 |
| AI 运行时 | TI TIDL，配合 ONNX Runtime / TFLite |
| 开发环境 | Python、C/C++、OpenCV、GStreamer、NumPy、apt |
| 安全能力 | 安全启动、Arm TrustZone、OP-TEE、硬件 AES-256。密钥配置和强制执行仍需验证 |

规格依据[Mo 68A 规格书 V1.1](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_datasheet_V1.1-20261026.pdf)。规格书、用户手册和硬件接口说明可从[映翰通资源中心](https://www.inhand.com/en/resources-center/#/IndustrialDigitalization/AISingleBoardComputer/MO68A)获取。

<a id="hardware-development-overview--configuration-and-measured-behavior"></a>

#### 设计参考与验证范围 {#hardware-development-overview--design-reference-and-validation-scope}

目前列出的 <strong>Mo68A-4G-DC</strong> 和 <strong>Mo68A-8G-DC</strong> 型号中，<strong>J24 连接到 MIPI0，用于 DSI 显示屏</strong>，<strong>J25 连接到 MIPI1，用于 CSI-2 摄像头</strong>。V1.1 原理图通过电阻的选装方式确定走线，软件覆盖层无法在 DSI 和 CSI 之间切换。因此这些型号仅提供一路 CSI-2 摄像头输入，无法同时接入两路。

PCIe 3.0 默认关闭。默认配置为 Mini DisplayPort 加四个 USB 3.0 端口。启用 PCIe 需停用 Mini DP 或将 USB 降至 2.0 速率，详见[硬件接口](#hardware-development-hardware-interfaces)。

SoC 包含一条 C7x/MMA 推理路径和另一个 C7x DSP。在[功耗与温度测量](#hardware-development-power-and-thermal)中，两路摄像头推理共用第一条路径。第二个 DSP 运行独立的卷积负载。这些记录不能用来确定 AI 最大吞吐量。

上述安全项目为公开的产品能力。本文档未验证客户密钥配置以及强制执行认证启动的情况。公开 Debian 镜像见[软件](https://developer.inhand.com/software/#mo-68a-images)，另行记录的功耗测试系统报告的版本为 1.0.2。

| 项目 | 现有依据 | 适用范围 |
| --- | --- | --- |
| Linux 系统 | 公开 Debian 镜像与单独记录的功耗测试系统 | 测试系统 1.0.2 的结果不能用于认定公开镜像 V1.0.0 已通过验证 |
| AI 推理 | TI 官方模型及[供电与散热](#hardware-development-power-and-thermal)中记录的负载和吞吐量 | 两个 C7x 内核不代表有两个等效的 TIDL/MMA 引擎 |
| 摄像头和显示 | 功耗实验中的 USB 和 IMX219 采集、ISP 处理及 DP 输出 | 不能据此认定双 CSI 摄像头、DSI 工作状态或全部传感器模式已通过验证 |
| 扩展 | 源文件中的连接器分配和 J11 引脚定义 | 未全面验证 HAT、PCIe 或 GPIO 与外设 |
| 供电与散热 | 八种负载的记录，含输入端功率计的人工读数和温度日志 | 不能用于判定绝对最大功耗、热平衡或环境适应性 |
| 安全 | 已公布的 SoC 与 SDK 能力 | 此处未验证客户密钥配置与强制执行认证启动的情况 |

#### 集成参考 {#hardware-development-overview--integration-references}

- [硬件接口](#hardware-development-hardware-interfaces)介绍连接器分配、MIPI 走线和连接器引脚定义。
- [供电与散热](#hardware-development-power-and-thermal)介绍额定供电参数、实测负载和实时传感器读数。
- [机械结构](#hardware-development-mechanical)介绍尺寸、STEP 模型和机壳集成。
- [原理图](#hardware-development-schematics)和[硬件修订版本](#hardware-development-hardware-revisions)提供设计文件及开发板识别方法。
- [开发板对比](https://developer.inhand.com/hardware/#compare)提供产品层面的对比。迁移前应分别核实各款开发板已经测试的工作流程。

#### 下载资料 {#hardware-development-overview--downloads}

| 文档 | 版本 | 下载 |
| --- | --- | --- |
| 规格书 | V1.1 | [PDF](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_datasheet_V1.1-20261026.pdf) |

请使用 [SHA-256 校验值](https://developer.inhand.com/docs/downloads/hardware/mo68a/SHA256SUMS.txt)核对下载的文件。

全部硬件文件见[资源下载](#resource-download)，系统镜像见[操作系统镜像](https://developer.inhand.com/software/#os-images)。

### 硬件接口 {#hardware-development-hardware-interfaces}

先查看连接器位置图，确认电气要求，再选择物理引脚和相应的软件配置。

!!! warning "接线前断开电源"

    排针信号使用 3.3 V 逻辑电平，不耐受 5 V。请在实物上确认 1 脚、地线和连接器极性。

<a id="hardware-development-hardware-interfaces--locate-the-connectors"></a>

#### 连接器位置图 {#hardware-development-hardware-interfaces--connector-map}

[![Mo 68A V1.1 俯视图，标有全部连接器的位号，并用红圈标明 J4、J6、J7、J8、J10、J11、J24 和 J25 的 1 脚](images/mo68a-manual-44e90c7516b7e6e0.webp)](https://developer.inhand.com/docs/img/hardware-development/mo68a-connectors-v11.webp)

图中标注了 V1.1 开发板上的全部连接器，1 脚用红圈标出。J4、J6、J7 和 J8 的每个引脚均标有编号，方便直接对照实物和下文引脚定义。打开图片可查看原始分辨率。精确的元件位号位置见[元件位号图 PDF](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_component_placement_V1.1-20260506.pdf)。

| 功能 | 连接器 | 电气与配置参考 |
| --- | --- | --- |
| USB-C 电源 | J5 | 5 V / 5 A 直流输入，不能作为通用 USB 数据端口 |
| 以太网 | J1 | 通过 DP83867 PHY 支持 10/100/1000 Mbps |
| USB 外设 | J2, J3 | 通过 TUSB8041 集线器提供 4 个 USB 3.0 Type-A 端口，共享上行链路 |
| DisplayPort | J9 | Mini DP，使用 DP 显示器或有源 HDMI 转换器 |
| PCIe 扩展 | J10 | 通过 16 针 FPC 引出 PCIe Gen3 ×1，需匹配的适配器并核算供电余量 |
| MIPI0 / MIPI1 | J24 / J25 | 22 针、间距 0.5 mm 的 FPC，CSI/DSI 走线取决于实装硬件 |
| 扩展 | J11 | 40 针，间距 2.54 mm，3.3 V 逻辑电平，不耐受 5 V |
| 调试 UART | J6 | 3.3 V TTL，115200 8N1，无流控，引脚定义见下文 |
| PWM 风扇 | J7 | 5 V，4 针，间距 1.0 mm，引脚顺序见下文 |
| RTC 电池 | J8 | 2 针，间距 1.0 mm，使用 CR2032 等 3 V 电池，引脚定义见下文 |
| PoE 扩展 | J4 | 以太网变压器抽头，供单独安装的兼容 PoE 扩展板使用 |
| microSD | J23 | 主要启动和存储介质 |
| 复位与指示灯 | SW1 / D1 | 复位按键、电源和状态指示灯 |

四个 USB 端口共享集线器和供电。四个连接器无法提供四条独立的全带宽链路，外设总功耗也受供电能力限制。仅靠以太网变压器抽头连接器无法实现 PoE 供电。

<a id="hardware-development-hardware-interfaces--mipi-configuration--check-hardware-first"></a>

#### 摄像头和显示 {#hardware-development-hardware-interfaces--camera-and-display}

V1.1 原理图第 8 页标注了<strong>MIPI0 / J24 默认为 DSI0</strong>和<strong>MIPI1 / J25 默认为 CSI1</strong>。当前 `-DC` 型号与该配置一致。高速走线由电阻选装决定，V1.1 已移除原有的多路复用器。设备树覆盖层无法切换到未布设的物理通路。

较早版本的用户手册描述了在任一端口使用摄像头覆盖层，以及在 J24 使用 DSI、J25 使用 CSI 的场景。请只在硬件配置和镜像均匹配时采用这些说明。该手册标明 J25 的 DSI 软件路径不可用。SoC 支持的摄像头和显示器最大数量不代表 `-DC` 开发板支持全部模式。

请使用兼容的 22 针排线，上电前核对触点朝向。禁止热插拔 FPC。功耗实验使用一路 IMX219 CSI 视频流和一路 USB 摄像头，未验证双 CSI 摄像头或 DSI 显示功能。

<a id="hardware-development-hardware-interfaces--40-pin-expansion-header"></a>

#### 扩展排针 {#hardware-development-hardware-interfaces--expansion-header}

下载[J11 40 针引脚定义 PDF](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_pinout_V1.0-20261028.pdf)。物理引脚编号与 Linux GPIO 偏移量不同。即使 40 针连接器的机械布局一致，也无法据此认定所有 HAT 在软件和电气方面均兼容。

| 接口 | 物理引脚 | SoC 连接与说明 |
| --- | --- | --- |
| 3.3 V / 5 V / 地 | 见引脚定义 PDF | 电源引脚不能用作 GPIO，请检查电流余量和反向供电风险 |
| 用户 I²C | 3 SDA, 5 SCL | SOC I²C0 |
| WKUP I²C | 27 SDA, 28 SCL | 与电源管理设备共用，切勿盲目探测 |
| UART | 8 TX, 10 RX | UART5，独立于调试控制台 |
| SPI | 19 MOSI, 21 MISO, 23 CLK, 24 CS0, 26 CS1 | SPI5 |
| I²S | 12 CLK, 35 FS, 38 DIN, 40 DOUT | MCASP0，需要编解码器和匹配的软件配置 |
| 支持 PWM 的引脚 | 32, 33 | ECAP0 / PWM5_B，能否使用取决于镜像和引脚复用配置 |
| WKUP GPIO | 11, 15, 22 | 与主 GPIO 分属不同的域 |

信号引脚仅允许 3.3 V 逻辑电平。驱动引脚前，请核对当前设备树分配。引脚具备复用能力并不意味着所有镜像都启用了每项功能。

#### 风扇、调试 UART 和 RTC {#hardware-development-hardware-interfaces--fan-debug-uart-and-rtc}

##### 风扇 {#hardware-development-hardware-interfaces--fan}

J7 的电路图和文字标注对 1 至 4 脚的定义一致。

| 引脚 | 信号 |
| --- | --- |
| 1 | 5 V |
| 2 | PWM |
| 3 | GND |
| 4 | TACH |

内核控制风扇转速。持续运行 AI 或 CPU 负载时，请保持主动散热。实测数据和只读监测方法见[供电与散热](#hardware-development-power-and-thermal)。

##### 调试 UART（J6） {#hardware-development-hardware-interfaces--debug-uart-j6}

| 引脚 | 信号 | 焊球 | 连接到 |
| --- | --- | --- | --- |
| 1 | RXD | AF26 | 适配器 TX |
| 2 | GND | — | 适配器 GND |
| 3 | TXD | AH27 | 适配器 RX |

使用 3.3 V TTL 适配器，切勿将适配器电源接到信号引脚。终端设为 115200 波特、8 位数据位、无校验、1 位停止位、无流控。

##### RTC 电池（J8） {#hardware-development-hardware-interfaces--rtc-battery-j8}

| 引脚 | 信号 |
| --- | --- |
| 1 | GND |
| 2 | 电池正极 |

开发板在连接器旁标有极性。2 脚旁为 +，1 脚旁为 −。插入前请与插头核对。

#### 控制器件与开发板识别 {#hardware-development-hardware-interfaces--controls-and-board-identification}

SW1 是复位按键，文档列出了电源和状态指示灯。请按[硬件修订版本](#hardware-development-hardware-revisions)中的说明核对板上标识和装配标签。本节未提供经过测试的按键操作顺序或完整的 LED 状态表。

#### 软件配置 {#hardware-development-hardware-interfaces--software-configuration}

根据所购装配版本和已安装的镜像选择引脚复用、驱动与外设配置。上述连接器的硬件能力不能说明所有外设功能均已启用。可查阅[设备树覆盖层](#system-configuration-device-tree-overlays)和[GPIO 与外设](#application-development-gpio-and-peripherals)中已提供的板级说明。

#### 下载资料 {#hardware-development-hardware-interfaces--downloads}

| 文档 | 版本 | 下载 |
| --- | --- | --- |
| 元件位号图 | V1.1 | [PDF](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_component_placement_V1.1-20260506.pdf) |
| 40 针排针引脚定义 | V1.0 | [PDF](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_pinout_V1.0-20261028.pdf) |

请使用 [SHA-256 校验值](https://developer.inhand.com/docs/downloads/hardware/mo68a/SHA256SUMS.txt)核对下载的文件。

<a id="hardware-development-hardware-interfaces--source-and-software-scope"></a>

#### 来源与验证范围 {#hardware-development-hardware-interfaces--sources-and-validation-scope}

原始手册可从[映翰通资源中心](https://www.inhand.com/en/resources-center/#/IndustrialDigitalization/AISingleBoardComputer/MO68A)获取。硬件连接说明本身不能证明所有外设、覆盖层或驱动均已通过验证。公开镜像见[软件](https://developer.inhand.com/software/#mo-68a-images)页面，部分配件见[支持的配件](#accessories-supported-accessories)。

### 供电与散热 {#hardware-development-power-and-thermal}

<a id="hardware-development-power-and-thermal--supply-and-cooling"></a>

#### 供电要求 {#hardware-development-power-and-thermal--supply-requirements}

公布的额定值以[Mo 68A 规格书 V1.1](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_datasheet_V1.1-20261026.pdf)为准。

| 物品 | 公布值 | 说明 |
| --- | --- | --- |
| 输入 | USB Type-C, 5 V | 使用合适的 5 V 电源和线缆 |
| 电源额定值 | 5 V / 5 A | 须核对适配器在 5 V 下的额定输出，仅查看总功率不足以判断 |
| 最大功耗 | 25 W | 公布的额定值，与下列负载的实测功耗有别 |
| 工作温度 | 0–50 °C | 指工作环境温度，不能用 SoC 内部传感器读数替代 |

请为整机核算电源容量及外设可用的供电余量。

<a id="hardware-development-power-and-thermal--measurement-setup--28-october-2026"></a>

#### 负载功耗和温度实测 {#hardware-development-power-and-thermal--measured-workload-power-and-temperature}

##### 测量设置 {#hardware-development-power-and-thermal--measurement-setup}

测量记录日期为 2026 年 10 月 28 日。

依次观察八种负载，每种约 5 分钟。每种负载运行至少 1 分钟后，操作员从 USB-C 输入端功率计读取电压、电流和功率（V/A/W）。软件按约 1 秒的间隔记录两个 CPU 内核、全部七个温区和风扇状态。DSP 忙碌时间来自 TI 性能统计。各测量工具未同步，因此报告的功率值与日志中的最高温度未必出现在同一时刻。

| 物品 | 记录条件 |
| --- | --- |
| 系统 | 测试系统 1.0.2，TI SDK 11.01.00.03，TIDL 11_01_06_00。与公开镜像 V1.0.0 不同 |
| CPU | 两个 Cortex-A72 内核 |
| AI 应用 | 实验使用单独部署且版本匹配的 TI 运行时、官方模型和摄像头插件 |
| 摄像头 | 绿联 USB 摄像头和 IMX219 CSI 摄像头 |
| 其他连接 | 键盘、鼠标、主动散热风扇和 DP 显示器 |
| 电气测量范围 | USB-C 输入端功率计，显示器独立供电 |
| 散热 | 风扇规格与 Mo 62A 相同，未记录散热片接触情况和机壳配置 |
| 测量仪表 | 操作员读取电压、电流和功率（V/A/W），功率计与软件遥测未同步 |

操作员报告，P3 之前环境温度为 15–20 °C。随后设备移至新地点，未报告新地点的环境温度。据记录，散热风扇规格与 Mo 62A 相同，未记录散热片接触情况和机壳配置。P3–P5 使用 1024 × 600 的 DP 显示画布。初始温度、测试地点和显示设置的差异限制了各次运行之间以及与 Mo 62A 之间的可比性。

##### 负载 {#hardware-development-power-and-thermal--workloads}

| 用例 | 目的 | 负载内容 | AI 模型 |
| --- | --- | --- | --- |
| P0 | 空闲基准 | 已连接外设，摄像头未推流，显示登录界面 | None |
| P1 | CPU 负载 | 两个绑定 CPU 内核的 SHA-256 工作进程，采用普通优先级 | None |
| P2 | 采集与解码开销 | USB MJPEG，1280 × 720、30 fps，软件 JPEG 解码后丢弃输出 | None |
| P3 | 单摄像头视觉处理 | USB 720p30、推理、检测标注叠加和 DP 显示 | YOLOX-S-Lite 8220, 640 × 640 |
| P4 | AI 与 CPU 资源竞争 | 在 P3 基础上增加两个绑定 CPU 内核的普通优先级 SHA-256 工作进程 | 同一 8220 模型 |
| P5 | 双摄像头视觉处理与 CPU 负载 | USB 720p30 加 IMX219 1080p RAW8/ISP，两路推理和 DP 拼接显示，另有两个 nice 值为 19 的 SHA-256 工作进程 | C7x_1/MMA 上运行两路 8220 推理 |
| P6 | 两个 DSP 与两个 CPU 内核同时负载 | C7x_1/MMA 推理，C7x_2 对 1920 × 1080 图像执行 7 × 7 卷积，两个 CPU NEON 工作进程 | SSD-ResNet34 8000, 1200 × 1200 |
| P7 | DSP 和 CPU 负载叠加摄像头处理 | 在 P6 基础上增加独立的 USB 1080p MJPEG 采集与解码（请求 60 fps）以及 IMX219 1080p ISP 处理并缩放至 720p（请求 30 fps） | 同一 8000 模型，摄像头帧未参与推理 |

P3–P5 使用 TI 官方 AM68A YOLOX-S-Lite 8220 模型（640 × 640，COCO，283/283 个节点已卸载）。P5 的两路摄像头视频流共用 C7x_1/MMA 推理路径，没有分别使用两个 DSP。TI TDA4VE88 具有两个 C7x DSP 和一个 MMA，无法提供两套等效的 TIDL/MMA 推理引擎。

P6/P7 让两个 DSP 都参与实际计算。C7x_1/MMA 运行官方 SSD-ResNet34 模型 8000（1200 × 1200，176/176 个节点已卸载），C7x_2 执行 7 × 7 图像卷积。两个 NEON 算术工作进程向 CPU 施加负载。输入按确定性方式变化，卷积结果逐像素校验，推理输出检查是否为有限值。P7 的摄像头采集、解码和 ISP 独立运行，摄像头帧未用作合成推理负载的输入。

##### 功率计读数与温度 {#hardware-development-power-and-thermal--meter-readings-and-temperatures}

功率数据保留了操作员读取时仪表显示的精度，<strong>既非时间平均功率，也非捕获到的瞬时峰值</strong>。最高传感器温度取全部记录样本和七个温区中的最大值，四舍五入至两位小数。

| 用例 | 电压（V） | 电流（A） | 功率（W） | 传感器最高温度（°C） |
| --- | --- | --- | --- | --- |
| P0 | 5.049 | 1.979 | 9.997 | 74.34 |
| P1 | 5.024 | 2.479 | 12.454 | 87.04 |
| P2 | 5.036 | 2.220 | 11.183 | 75.52 |
| P3 | 5.129 | 2.616 | 13.422 | 88.34 |
| P4 | 5.129 | 2.704 | 13.870 | 90.36 |
| P5 | 5.132 | 2.871 | 14.736 | 93.82 |
| P6 | 5.134 | 2.926 | 15.026 | 101.76 |
| P7 | 5.136 | 3.015 | 15.486 | 97.74 |

<strong>本次测试报告的最高功率计读数为 15.486 W（P7）。</strong>该读数不能确定开发板的绝对最大功耗。最高传感器温度出现在 P6，为 101.757 °C。P7 达到 97.740 °C。各次运行的初始条件不同，无法作为受控的温度对比实验。

##### CPU、DSP 与吞吐量 {#hardware-development-power-and-thermal--cpu-dsp-and-throughput}

以下汇总不计入最初 60 秒。CPU 忙碌率综合两个 CPU 内核统计，每个 DSP 列为相应内核的平均忙碌时间占比。忙碌时间无法单独衡量 MMA 运算利用率。短横线表示该用例未采集 DSP 统计数据，不能视作实测值为零。

| 用例 | CPU 忙碌率 | C7x_1 | C7x_2 | 实测吞吐量 |
| --- | --- | --- | --- | --- |
| P0 | 1.58% | — | — | — |
| P1 | 100.00% | — | — | — |
| P2 | 14.97% | — | — | USB 软件解码约 30 fps |
| P3 | 65.08% | 43.08% | 0.00% | USB 检测 29.93 fps |
| P4 | 99.98% | 25.69% | 0.00% | USB 检测 17.13 fps |
| P5 | 99.96% | 55.69% | 0.00% | USB 检测 18.32 fps，CSI 检测 18.32 fps |
| P6 | 100.00% | 95.03% | 97.99% | 推理 2.74 次/秒，卷积 19.44 次/秒 |
| P7 | 99.88% | 96.74% | 94.92% | 推理 2.45 次/秒，卷积 16.72 次/秒，USB 解码 24.84 fps，CSI ISP 29.97 fps |

P7 向 USB 摄像头请求 1080p60，但软件解码实际完成的平均帧率为 <strong>24.84 fps</strong>。CSI 管道平均为 <strong>29.97 fps</strong>。请求 60 fps 并不保证每秒完成 60 帧。P3–P5 的吞吐量统计已完成后处理并进入显示管道的帧，P7 则统计独立的摄像头处理路径，二者衡量的指标不同。

[![Mo 68A 八种负载下实测的最高传感器温度和 CPU 忙碌率曲线](images/mo68a-manual-6196cd27de01d409.svg)](https://developer.inhand.com/docs/img/hardware-development/mo68a-power-temperature-20261028.svg)

各条曲线都从对应负载开始运行时起算。图表直接使用记录的样本，未平滑或外推，不包含功率曲线。P0–P5 使用负载运行程序的遥测数据（依次为 299、293、297、293、281 和 285 个样本）。P6/P7 使用独立的标称 1 Hz 遥测片段（302 和 303 个样本），DSP 统计仍取自负载运行程序。调度与 I/O 会引起采样间隔的小幅变化。

下载[包含全部温度、CPU 和风扇样本的测量记录（JSON）](https://developer.inhand.com/docs/downloads/hardware/mo68a-power-temperature-20261028.json)。该文件分别记录功率计人工读数和软件遥测数据，包含源日志校验值及传感器精确极值，省略了连接细节和终端会话。缺失的风扇 PWM 读数以 null 表示，不能视为零。

##### 完成情况与局限 {#hardware-development-power-and-thermal--completion-and-limits}

P3–P5 均完成预定观察时段，但结束时需由超时监控程序强制终止 AI 应用（退出码 −9）。独立收尾检查确认应用和摄像头资源已释放，桌面已恢复。P2 的清理过程报错，原因是摄像头驱动将不支持的初始帧间隔调整为有效值。独立检查确认采集已停止。P6/P7 正常退出且校验通过。最终检查发现，受测系统库和远端处理器固件均未改变，P3–P7 期间未重启。这些记录不能解释此前预检时的卡死现象，也不能证明长期稳定性。

P0 的测试保护温度为 80 °C。此后纳入记录的测试采用 <strong>105 °C 测试截止温度</strong>，并监测风扇运行情况。所有纳入记录的测试均未达到各自的截止温度。该温度仅为实验限制，并不建议在 105 °C 下持续运行，也未改变公布的环境温度范围。未开展热平衡、模型精度、全部外设同时负载或瞬时峰值验证。未独立确认 P5 两路检测画面均显示在屏幕上。

设计机壳与电源时，请在最终的环境温度、散热条件、场景和外设配置下重复目标负载，并用合适的仪器测量启动峰值和瞬态峰值。

#### 散热与风扇连接器 {#hardware-development-power-and-thermal--cooling-and-the-fan-connector}

使用主动散热器并保持风道畅通。J7 风扇连接器的 1 至 4 脚依次为 5 V / PWM / GND / TACH，详见[硬件接口](#hardware-development-hardware-interfaces)。内核自动控制风扇转速。传感器温度为芯片内部读数，不能代表环境温度，也不构成新的工作温度额定值。

#### 读取温度和风扇状态 {#hardware-development-power-and-thermal--read-temperature-and-fan-state}

请先查找传感器名称，设备编号可能发生变化。以下循环每秒读取一次，按 Ctrl+C 停止。温度单位为毫摄氏度，PWM 为原始控制值。

```bash
while true; do
  date -Iseconds
  for zone in /sys/class/thermal/thermal_zone*; do
    printf '%s ' "$(cat "$zone/type")"
    cat "$zone/temp"
  done
  for sensor in /sys/class/hwmon/hwmon*; do
    [ -r "$sensor/fan1_input" ] || continue
    cat "$sensor/name" "$sensor/fan1_input"
    [ ! -r "$sensor/pwm1" ] || cat "$sensor/pwm1"
  done
  sleep 1
done
```

请保持系统风扇调速功能启用。仅凭这些传感器读数无法测量输入功率。

### 机械结构 {#hardware-development-mechanical}

请用二维图纸核对尺寸，用 STEP 装配模型检查元件和连接器所需的空间。设计机壳前，确认每个文件与实际 PCB 和装配修订版本一致。

#### 下载资料 {#hardware-development-mechanical--downloads}

| 文档 | 版本 | 下载 |
| --- | --- | --- |
| 机械图（二维） | V1.1 | [PDF](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_mechanical_drawing_V1.1-20261029.pdf) |
| 机械图（DXF） | V1.1 | [DXF](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_2d_dxf_V1.1-20261029.dxf) |
| 三维模型（STEP） | V1.1 | [STEP (ZIP)](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_3d_model_V1.1-20261029.stp.zip) |
| 元件位号图 | V1.1 | [PDF](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_component_placement_V1.1-20260506.pdf) |
| 规格书 | V1.1 | [PDF](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_datasheet_V1.1-20261026.pdf) |

请使用 [SHA-256 校验值](https://developer.inhand.com/docs/downloads/hardware/mo68a/SHA256SUMS.txt)核对下载的文件。

机械图 PDF、DXF 和 STEP 模型由硬件工程团队于 2026 年 10 月 29 日提供。STEP 模型重新封装为 ZIP，模型内容未改动，PDF 和 DXF 保持原样。STEP 压缩包为 17.3 MiB，解压后得到 117.3 MiB 的 `MO_68a_pcb_mb_v1_1.stp`。

#### 尺寸与安装 {#hardware-development-mechanical--dimensions-and-mounting}

V1.1 工程图包含标注尺寸的板视图和两个侧视图。标题栏指定单位为毫米。请直接从所提供的图纸读取连接器位置和偏移量。

| 物品 | 要求 | 来源与用途 |
| --- | --- | --- |
| PCB 标称尺寸 | 85 × 56 mm | V1.1 工程图，不含连接器伸出板边的部分 |
| 安装孔标注 | Ø2.5 mm | V1.1 工程图，孔位以图纸为准 |
| 质量 | 53 g | 规格书 V1.1 中的开发板规格 |

请采用图纸标注的尺寸值，切勿根据 PDF 屏幕显示比例或打印比例量取。机壳开模前，请确认实物板修订版本、配套硬件和制造公差。

<a id="hardware-development-mechanical--assembly-model-and-integration"></a>

#### 装配模型与预览 {#hardware-development-mechanical--assembly-model-and-previews}

当前压缩包包含 V1.1 STEP 装配模型。压缩包通过了完整性检查，STEP 文件也已在 CAD 查看器中成功加载。验证范围仅限交付文件，未全面验证拓扑、实物间隙或机壳适配情况。

##### 校验并打开模型 {#hardware-development-mechanical--verify-and-open-the-model}

将 ZIP 和 `SHA256SUMS.txt` 保存到新目录，然后在 Linux 工作站上运行以下命令。

```bash
unzip Mo68A_3d_model_V1.1-20261029.stp.zip
sha256sum -c SHA256SUMS.txt --ignore-missing
```

ZIP 和解压后的 STEP 文件均须显示 `OK`。在 Windows 上使用 `Get-FileHash -Algorithm SHA256` 并逐项与下载的校验值文件比对。使用支持 STEP 的 CAD 软件打开 `.stp` 文件，确认单位为毫米，并在软件中检查所需的俯视图和轴测图。

#### 机壳与线缆预留空间 {#hardware-development-mechanical--enclosure-and-cable-clearance}

请参考[连接器索引](#hardware-development-hardware-interfaces--connector-map)，用实际配件检查组装后的产品。

- Mini DisplayPort、堆叠式 USB 接口和网线插头，以及线缆弯曲空间与应力消除措施。
- USB-C 供电、microSD 卡插拔和复位按键操作空间。
- MIPI 和 PCIe FPC 插入空间、锁扣操作空间、弯折空间和触点朝向。
- 扩展板高度、底部间隙和绝缘。
- 散热片、风扇和通畅的风道。
- 安装点、绝缘隔柱和外部线缆施加的负载。

即使同为 85 × 56 mm 的板形尺寸，也无法保证兼容另一款开发板的机壳。

#### 集成限制 {#hardware-development-mechanical--integration-limits}

上文提供 STEP、二维 PDF 和 DXF 文件。开模前请核对这些文件的 V1.1 修订版本与实物板是否匹配，并确认所需制造公差、连接器占用空间、禁布区域和认可的紧固件。成功导入文件不能证明机壳适配或安装结构的承载能力。

#### 相关资源 {#hardware-development-mechanical--related-resources}

- [硬件接口](#hardware-development-hardware-interfaces)介绍连接器和线缆识别。
- [供电与散热](#hardware-development-power-and-thermal)介绍供电与散热要求。
- [硬件修订版本](#hardware-development-hardware-revisions)介绍 PCB、装配和文件标识。
- [资源下载](#resource-download)提供全部硬件文件和校验值。

### 原理图 {#hardware-development-schematics}

本节帮助定位电路模块并选择匹配的原理图和元件位号图。图纸描述设计连接关系，实际接线方法见[硬件接口](#hardware-development-hardware-interfaces)。

#### 下载资料 {#hardware-development-schematics--downloads}

| 文档 | 版本 | 下载 |
| --- | --- | --- |
| 原理图 | V1.1 | [PDF](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_schematic_V1.1-20261021.pdf) |
| 元件位号图 | V1.1 | [PDF](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_component_placement_V1.1-20260506.pdf) |

请使用 [SHA-256 校验值](https://developer.inhand.com/docs/downloads/hardware/mo68a/SHA256SUMS.txt)核对下载的文件。

原理图共 22 页。封面日期为 2026 年 10 月 21 日，部分内页标题栏日期为 10 月 28 日。下载文件名采用封面日期，各图页的日期可能并不相同。与实物板匹配前请先阅读[硬件修订版本](#hardware-development-hardware-revisions)。

#### 图页索引 {#hardware-development-schematics--sheet-index}

| PDF 页码 | 标题与电路 |
| --- | --- |
| 1–2 | 标题和修订历史 |
| 3 | 电源框图和 I²C 拓扑 |
| 4 | 系统框图 |
| 5 | SoC EMIF0 与 LPDDR4 |
| 6 | microSD 与 RGMII |
| 7 | USB、PCIe 与 DisplayPort |
| 8 | CSI / DSI 连接器和电阻选装走线 |
| 9 | MCU / 主域 I/O、振荡器与启动 |
| 10 | GPIO |
| 11–14 | 模拟、I/O、数字电源、接地和未用引脚 |
| 15 | USB 3.0 集线器 |
| 16 | USB 连接器 |
| 17 | 以太网 |
| 18 | 40 针扩展、风扇、RTC、EEPROM、指示灯和调试 UART |
| 19 | PMIC |
| 20 | HCPS 电源控制电路 |
| 21–22 | 其他电源和 5 V 输入 |

<a id="hardware-development-schematics--connector-review"></a>

#### 电路参考 {#hardware-development-schematics--circuit-reference}

连接器索引、扩展引脚定义和 V1.1 MIPI 配置见[硬件接口](#hardware-development-hardware-interfaces)。原理图记录设计连接关系，不能作为特定线缆、外设或软件镜像的验证依据。

#### 校验下载文件 {#hardware-development-schematics--verify-downloads}

将选定的 PDF 和校验值文件保存到同一目录，然后执行以下命令。

```bash
sha256sum -c SHA256SUMS.txt --ignore-missing
```

确认每个下载文件均显示 `OK`。在 Windows 上使用 `Get-FileHash -Algorithm SHA256` 并与公布的校验值文件比对。在设计记录中保留原始文件名和哈希值。

#### 来源与修订说明 {#hardware-development-schematics--source-and-revision-notes}

原理图和元件位号图 PDF 为所提供的原始文件。机械文件见[机械结构](#hardware-development-mechanical)，完整文件列表见[资源下载](#resource-download)。

### 硬件修订版本 {#hardware-development-hardware-revisions}

<a id="hardware-development-hardware-revisions--match-a-physical-board"></a>

#### 开发板识别 {#hardware-development-hardware-revisions--board-identification}

记录订购的 SKU、PCB 与装配丝印以及随附镜像版本。`Mo68A-4G-DC` 和 `Mo68A-8G-DC` 包含内存与 MIPI 配置信息。`DC` 表示 MIPI0 使用 DSI，MIPI1 使用 CSI。V1.1.0 之类的固件版本或测试系统版本 1.0.2 都无法标识 PCB 修订版本。

当前提供的机械图 DXF、PDF 和 STEP 压缩包均对应 V1.1。机壳开模前，请核对实物板修订版本和所需的制造公差。详见[机械结构](#hardware-development-mechanical)和[全部硬件文件](#resource-download)。

检查丝印和装配标签前先断电。请从手中的实物板上抄录完整 PCB 标识及相邻标记，不能通过产品照片判断具体装配版本。请分别记录 PCB 修订版本、订购的 SKU、装配/BOM 和固件版本。

<a id="hardware-development-hardware-revisions--identify-the-source-revision"></a>

#### 已发布文档 {#hardware-development-hardware-revisions--published-documents}

每份下载文件保留自身版本号。产品名称相同并不能说明所有文件描述的是同一 PCB 装配版本。

| 资源 | 发布版本与日期 | 说明 |
| --- | --- | --- |
| 规格书 | V1.1 / 2026-10-26 | 产品规格文档修订版本 |
| 原理图 | V1.1，封面日期 2026-10-21 | 封面和标题栏标注 V1.1 / V11，部分内页日期为 2026-10-28 |
| 元件位号图 | V1.1 / 2026-05-06 | PCB 布局图 |
| 机械图 DXF | V1.1，提供日期 2026-10-29 | 带尺寸和侧视图的工程图 |
| 机械图 PDF | V1.1 / 2026-10-29 | 原始工程图 PDF，标题栏注明 V1.1，单位为毫米 |
| 装配模型 STEP | V1.1，提供日期 2026-10-29 | 所提供的 STEP 文件，重新封装为 ZIP，内容未变 |
| 40 针引脚定义 | V1.0 / 2026-10-28 | 依据用户手册 V1.0 第 14 节整理，已对照 V1.1 原理图检查 J11 信号映射 |

#### 变更历史与局限 {#hardware-development-hardware-revisions--change-history-and-limitations}

原理图修订历史记载 V1.0 为初始版本（2025 年 12 月 25 日）。V1.1 条目（2026 年 4 月 13 日）列出了以下改动。移除 U17/U21 及周边无源器件，将 DisplayPort 连接器内缩，将 RTC 改接到 SOC I²C1，用电阻跳线替代 MIPI 多路复用器，并将 microSD 连接器改为 Molex SD-104031081。这些内容来自原始修订历史，未据此重新开展电气或机械验证。

已发布的修订历史未给出修订版本与序列号的对应关系，也未验证每块出货板的实际装配物料清单。涉及版本差异的接线和机壳选择不能仅凭原理图备注或文件名决定。此处未提供通过软件解析实物板修订版本的方法。

#### 技术支持记录 {#hardware-development-hardware-revisions--support-record}

如需获取与修订版本相关的建议，请记录以下信息。无法取得的字段保留为 `not recorded`，序列号和批次详情请通过适当的支持渠道发送。

```text
PCB silkscreen (exact):
Adjacent date/marking (exact):
Assembly/BOM revision:
Serial or lot (if available):
Ordered SKU and memory option:
Schematic filename:
Schematic SHA-256:
Mechanical package filename/revision (if relevant):
Mo OS image version:
Kernel version:
Interface or accessory being integrated:
```

#### 集成检查清单 {#hardware-development-hardware-revisions--integration-checklist}

1. 记录实物 PCB、装配标识和订购的 SKU。
2. 保留原理图与机械文件的完整文件名及 SHA-256 校验值。
3. 向映翰通确认匹配的 BOM、工程变更、MIPI 走线以及配件限制。
4. 在目标修订版本上重新验证受影响的接口、供电或机械适配情况。

相关文件见[原理图](#hardware-development-schematics)、[机械结构](#hardware-development-mechanical)和[资源下载](#resource-download)。

## Mo 68A 合规信息 {#compliance}

本章介绍 Mo 68A 的认证和法规信息。

- [认证](#compliance-certifications)
- [声明与测试报告](#compliance-declarations)
- [集成注意事项](#compliance-integration-notes)
- [法规与安全信息](#compliance-regulatory-and-safety)

### 认证 {#compliance-certifications}

下表列出 Mo 68A 的认证状态和已签发的文档。全部电磁兼容性（EMC）测试均采用适用于商业及工业环境的 A 类限值。应提供的声明见[法规与安全信息](#compliance-regulatory-and-safety)。

| 认证项目 | 状态 | 文档 |
| --- | --- | --- |
| CE（欧盟） | 进行中 | 待提供 |
| FCC（美国） | FCC 供应商符合性声明（第 15 部分，A 类） | [Mo68A_fcc_sdoc_V1.0-20261207.pdf](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_fcc_sdoc_V1.0-20261207.pdf) · [Mo68A_fcc_test_report_V1.0-20261207.pdf](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_fcc_test_report_V1.0-20261207.pdf) |
| IC（加拿大，ISED） | ICES-003 符合性证明（A 类） | [Mo68A_ised_attestation_V1.0-20261207.pdf](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_ised_attestation_V1.0-20261207.pdf) · [Mo68A_ised_test_report_V1.0-20261207.pdf](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_ised_test_report_V1.0-20261207.pdf) |
| RoHS | 进行中 | 待提供 |

- <strong>FCC（美国）</strong>适用第 15 部分 B 子部分 A 类要求。供应商符合性声明以 InHand Networks, Inc. 为责任方，依据 Bay Area Compliance Laboratories（BACL，昆山）于 2026 年 12 月 7 日出具的 RKSA261105002-00A 报告。
- <strong>IC（加拿大，ISED）</strong>适用 ICES-003 第 7 版 A 类要求。BACL 于 2026 年 12 月 7 日出具了 AOC RKSA261105002-08 证明和 RKSA261105002-08A 报告。
- <strong>CE（欧盟）</strong>。BACL 依据 EN 55032:2015+A1:2020（A 类）、EN 55035:2017+A11:2020、EN IEC 61000-3-2:2019+A1:2021+A2:2024 和 EN 61000-3-3:2013+A1:2019+A2:2021+AC:2022-01 进行了 EMC 测试（报告 RKSA261105002-01A），依据 EN IEC 62368-1:2024+A11:2024 进行了安全测试（报告 RKSA261105002-SF）。证明文件明确指出，它们不能替代欧盟符合性声明，也不能单独作为加贴 CE 标志的依据。在映翰通签发欧盟符合性声明前，CE 状态仍为进行中。证明和测试报告见[声明与测试报告](#compliance-declarations)。
- <strong>RoHS</strong> 仍在进行中，暂无文档。

进行中的项目尚未取得证书或批准编号。全部文件列于[声明与测试报告](#compliance-declarations)，相应的 SHA-256 校验值见[资源下载](#resource-download)。两款开发板的认证情况见[系列认证概览](https://developer.inhand.com/hardware/#certifications)。如需产品或目标市场要求的认证文件，请联系[映翰通](https://developer.inhand.com/contact/)。

### 声明与测试报告 {#compliance-declarations}

本节列出 Mo 68A 的符合性声明、符合性证明和测试报告。所有文档均由 Bay Area Compliance Laboratories Corp.（昆山，BACL）为 InHand Networks, Inc. 出具，适用型号为 Mo68A。

| 文档（PDF） | 参考编号 |
| --- | --- |
| [FCC 供应商符合性声明（第 15 部分，A 类）](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_fcc_sdoc_V1.0-20261207.pdf) | 报告 RKSA261105002-00A |
| [FCC 第 15 部分 B 子部分测试报告（A 类）](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_fcc_test_report_V1.0-20261207.pdf) | RKSA261105002-00A |
| [ICES-003 符合性证明（A 类）](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_ised_attestation_V1.0-20261207.pdf) | AOC RKSA261105002-08 |
| [ICES-003 第 7 版测试报告（A 类）](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_ised_test_report_V1.0-20261207.pdf) | RKSA261105002-08A |
| [EMC 符合性证明](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_ce_emc_attestation_V1.0-20261207.pdf) | AOC RKSA261105002-02 |
| [EN 55032 / EN 55035 EMC 测试报告（A 类）](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_ce_emc_test_report_V1.0-20261207.pdf) | RKSA261105002-01A |
| [安全符合性证明](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_ce_safety_attestation_V1.0-20261209.pdf) | AOC RKSA261105002-10 |
| [EN IEC 62368-1:2024+A11:2024 安全测试报告](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_ce_safety_test_report_V1.0-20261207.pdf) | RKSA261105002-SF |

除安全符合性证明于 2026 年 12 月 9 日签发外，其余文档均于 2026 年 12 月 7 日签发。

<strong>欧盟符合性声明</strong>尚未签发。BACL 的符合性证明属于测试实验室出具的说明，不能替代由映翰通自行承担责任并签发的欧盟符合性声明。

Mo 68A 全部文件的 SHA-256 校验值见[资源下载](#resource-download)及 `SHA256SUMS.txt`。

### 集成注意事项 {#compliance-integration-notes}

本节面向将 Mo 68A 集成到自有产品中的客户，说明现有合规文件的范围和局限，以及成品送评前需要准备的材料。

#### 现有文件的覆盖范围 {#compliance-integration-notes--what-the-existing-documents-cover}

以下文档适用于受测状态下的 Mo 68A 开发板，均由 BACL（昆山）于 2026-12-07 出具。

| 物品 | 报告编号 |
| --- | --- |
| FCC 第 15 部分 B 子部分 A 类，供应商符合性声明及报告 | RKSA261105002-00A |
| ICES-003 第 7 版 A 类 | RKSA261105002-08A |
| EN 55032 / EN 55035 EMC | RKSA261105002-01A |
| EN IEC 62368-1 安全 | RKSA261105002-SF |

文件副本见[声明与测试报告](#compliance-declarations)。

欧盟符合性声明尚未签发，CE 标志和 RoHS 工作仍在进行中。

#### 成品需要单独评估 {#compliance-integration-notes--your-product-needs-its-own-assessment}

这些文件仅覆盖接受测试的 Mo 68A 开发板，不涵盖最终产品。增加机壳、更换电源、接入线缆或扩展板都会改变 EMC 和安全测试结果。成品制造商负责评估最终产品。

#### 无板载无线电模块 {#compliance-integration-notes--no-radio-on-the-board}

Mo 68A 未集成无线电模块，没有独立的 FCC ID，也没有天线要求。

若通过 USB 或 PCIe 接入无线网卡，该网卡仍沿用自身认证。请使用网卡厂商的认证文档，并按其集成说明选择天线和制作标签。

#### 标签和声明 {#compliance-integration-notes--labels-and-notices}

Mo 68A 属于 A 类设备，适用于商业和工业环境。在住宅区使用时可能产生干扰。

FCC、ICES 和 EN 55032 的完整声明文本见[法规与安全信息](#compliance-regulatory-and-safety)。成品需要根据自身评估结果提供相应声明。

#### 安装条件 {#compliance-integration-notes--installation-conditions}

成品应符合以下限制。

| 物品 | 要求 |
| --- | --- |
| 电源输入 | USB Type-C, 5 V / 5 A |
| 最大额定功率 | 25 W |
| 散热 | 必须主动散热 |
| 环境温度 | 0 至 50 °C |
| 信号引脚 | 3.3 V |

供电和散热要求见[供电与散热](#hardware-development-power-and-thermal)，开发板尺寸与安装方式见[机械结构](#hardware-development-mechanical)，信号引脚及连接器的电气要求见[硬件接口](#hardware-development-hardware-interfaces)。

#### 送交实验室测试前 {#compliance-integration-notes--before-you-go-to-a-test-lab}

进行成品评估时，请携带以下资料和物品。

1. 所用开发板的型号，Mo68A-4G-DC 或 Mo68A-8G-DC。
2. PCB 版本 V1.1。
3. 固件版本。
4. 随产品出货的电源。
5. 产品所用线缆和外设的清单。
6. 机壳图纸。
7. 所有加装无线模块的文档。
8. 可同时运行所有接口的程序。

#### 相关章节 {#compliance-integration-notes--related-pages}

- [认证](#compliance-certifications)
- [声明与测试报告](#compliance-declarations)
- [法规与安全信息](#compliance-regulatory-and-safety)
- [供电与散热](#hardware-development-power-and-thermal)

### 法规与安全信息 {#compliance-regulatory-and-safety}

本节涵盖电磁兼容性声明、安全使用、RoHS / REACH、WEEE 和电池信息。

<a id="compliance-regulatory-and-safety--emc-class-a"></a>

#### 电磁兼容性（A 类） {#compliance-regulatory-and-safety--electromagnetic-compatibility-class-a}

Mo 68A 已按 FCC 第 15 部分、ICES-003 和 EN 55032 的 A 类限值进行测试（见[认证](#compliance-certifications)）。A 类设备适用于商业和工业环境。相关声明如下。

<strong>美国（FCC）</strong>

> 本设备符合 FCC 规则第 15 部分。运行须符合以下两个条件。（1）本设备不得造成有害干扰。（2）本设备必须接受收到的任何干扰，包括可能导致设备意外运行的干扰。
>
> 经测试，本设备符合 FCC 规则第 15 部分规定的 A 类数字设备限值。这些限值旨在为设备在商业环境中运行时提供合理的有害干扰防护。本设备会产生、使用并可能辐射射频能量。若未按照说明手册安装和使用，可能对无线电通信造成有害干扰。在住宅区使用本设备很可能造成有害干扰，在这种情况下，用户须自行承担消除干扰的费用。
>
> 未经合规责任方明确批准的变更或改装，可能使用户失去操作本设备的权限。

责任方为 InHand Networks, Inc.，地址为 3650 Concorde Pkwy, Suite 200, Chantilly, VA 20151, USA。

<strong>加拿大（ISED）</strong>

> CAN ICES-003(A) / NMB-003(A)

<strong>欧盟（EN 55032）</strong>

> 警告。本设备符合 EN 55032 A 类要求。在住宅环境中，本设备可能造成无线电干扰。

#### 其他事项 {#compliance-regulatory-and-safety--other-topics}

安全使用、RoHS / REACH、WEEE 和电池信息正在准备中。如有产品问题，请访问[联系页面](https://developer.inhand.com/contact/)。

## Mo 68A 底层开发 {#low-level-development}

从源码构建固件镜像，并在显示和网络均不可用时通过调试串口控制台访问开发板。

- [从源码构建](#low-level-development-build-from-source) — 从公开的 Armbian 构建仓库生成 Mo 68A 固件镜像。
- [串口控制台](#low-level-development-serial-console) — Mo 68A 调试 UART 的接线和设置。

### 从源码构建 {#low-level-development-build-from-source}

Mo 68A 固件镜像使用 [Armbian](https://armbian.com/) 构建框架生成。构建所需的开发板配置、镜像定制内容、TI SDK 组件以及 Armbian、内核和 U-Boot 的源码元数据均位于 [https://github.com/inhandnet/mo68a-armbian](https://github.com/inhandnet/mo68a-armbian)。

#### 构建主机 {#low-level-development-build-from-source--build-host}

| 要求 | 要求 |
| --- | --- |
| 架构 | x86_64 |
| 操作系统 | Ubuntu 22.04 |
| 内存 | 8 GB |
| 可用磁盘空间 | 50 GB |

#### 选择发行版 {#low-level-development-build-from-source--choose-the-distribution}

Armbian 是面向单板计算机的 Debian 或 Ubuntu 发行版。Mo 68A 支持构建以下两个发行版。

| `RELEASE` | 发行版 |
| --- | --- |
| `trixie` | Debian 13 |
| `noble` | Ubuntu 24.04 LTS |

随附的开发板配置如下。

`userpatches/config-mo68a.conf`

```ini
RELEASE=trixie
DESKTOP_ENVIRONMENT=xfce
```

映翰通使用此组合进行构建和测试。

#### 构建镜像 {#low-level-development-build-from-source--build-the-image}

```bash
sudo apt install git git-lfs aria2
git lfs install

git clone https://github.com/inhandnet/mo68a-armbian
cd mo68a-armbian
./bootstrap.sh                 # downloads about 4 GB on the first run

cd build
./compile.sh mo68a
```

#### 输出 {#low-level-development-build-from-source--output}

`build/output/images/` 下将生成三个文件。

| 文件 | 内容 |
| --- | --- |
| `Armbian-Mo68A_<x.y.z>_Mo68a_<release>_vendor_<kernel>_xfce_desktop.img.xz` | 压缩镜像 |
| `Armbian-Mo68A_<x.y.z>_Mo68a_<release>_vendor_<kernel>_xfce_desktop.img.xz.sha` | 镜像的 SHA256 校验值 |
| `Armbian-Mo68A_<x.y.z>_Mo68a_<release>_vendor_<kernel>_xfce_desktop.img.txt` | 构建清单，包括供应商、修订版本、开发板、内核版本、构建日期和源码修订版本 |

写卡步骤见[安装操作系统](#getting-started-install-os)。Armbian Imager 也支持为该镜像设置 [Autoconfig profile](#getting-started-install-os--2-write-the-image-with-armbian-imager)。

### 串口控制台 {#low-level-development-serial-console}

调试串口控制台可以显示启动日志，在没有显示器和网络时提供登录入口。配置无显示器开发板或排查启动故障时，可优先使用它。

#### 连接器 {#low-level-development-serial-console--connector}

J6 为 3 针 JST SH 连接器，间距 1.0 mm。请选择采用 <strong>3.3 V 逻辑电平</strong>且插头匹配的 USB 转 UART 适配器。

| 引脚 | 信号 | 连接到 |
| --- | --- | --- |
| 1 | RXD | 适配器的 <strong>TX</strong> |
| 2 | GND | 适配器的 <strong>GND</strong> |
| 3 | TXD | 适配器的 <strong>RX</strong> |

开发板上的控制台设备为 `/dev/ttyS2`（UART8）。请勿将它用于其他用途。

#### 串口设置 {#low-level-development-serial-console--port-settings}

115200 波特、8 位数据位、无校验、1 位停止位、无流控。

```bash
# Linux
minicom -D /dev/ttyUSB0 -b 115200

# macOS
screen /dev/cu.usbserial-* 115200
```

适配器在 Windows 上显示为 `COMx`。先在设备管理器中确认编号，再用 PuTTY 或 Tera Term 打开。设备路径仅为示例，请使用系统实际分配的路径。

请在上电<strong>之前</strong>打开终端，否则串口打开时早期启动日志已无法查看。

#### 无输出时的排查方法 {#low-level-development-serial-console--no-output}

按以下顺序逐项排查。

1. 检查适配器两端是否分别接到 J6 和电脑的 USB 端口。
2. 检查适配器的 TX 是否接 1 脚、RX 是否接 3 脚。
3. 检查终端打开的是否是适配器对应的端口。
4. 核对上述串口设置，尤其要确认流控已关闭。
5. 保持终端打开，给开发板断电后重新上电。

## 配件 {#accessories}

在[支持的配件](#accessories-supported-accessories)中可以查找供电、散热、摄像头、存储和显示配件。清单区分已测试的选型和仍在准备的项目。连接前请逐一核对配件与开发板的兼容性及连接器引脚定义。

开发板的连接方式见[硬件接口](#hardware-development-hardware-interfaces)。

### 支持的配件 {#accessories-supported-accessories}

以下配件选型由映翰通维护。<strong>已测试</strong>表示工程团队已报告所选配件兼容，未涵盖全部工作模式、额定性能、认证或零售供应情况。<strong>已选型</strong>表示已为该板选定配件，尚无兼容性测试记录。

| 配件 | 规格 | 状态 |
| --- | --- | --- |
| USB-C 电源 | 5 V / 5 A，配有可替换的中规、美规、欧规和英规交流插头 | 已测试 |
| microSD 卡 | 闪迪 32 GB，Class 10 / U1 / A1 | 已测试 |
| 散热风扇 | 3007 调速鼓风机，银色 A 型，5 V PWM，4 针 | 已测试 |
| USB 无线网卡 | 联发科 MT7921AU（EDUP EP-AX1678），USB 3.0 | 已测试 |
| RTC 电池 | CR2032，2 针、间距 1.0 mm 的连接器，引线长 50 mm | 已测试 |
| TTL 调试线 | USB 转 3.3 V TTL UART，1 m | 已测试 |
| Mini DP 线缆 | Mini DisplayPort 转 DisplayPort，1 m | 已测试 |
| 摄像头模块 | Waveshare IMX219-160，视场角 160°，需匹配的 FPC 排线 | 已测试 |
| 有源 Mini DP 转 HDMI 线缆 | 有源转换，双公头，1.8 m | 已测试 |
| DSI 显示屏 | 树莓派 7 英寸 IPS DSI 面板，不支持触控 | 已测试 |
| PCIe 转 M.2 E-key 转接板 | Waveshare PCIe 转 M.2 E-key，2230 A+E | 已测试 |
| PCIe Wi-Fi 6E 网卡 | Intel AX210，M.2 2230 A+E 键位（EDUP EP-AX210），配两根天线 | 已测试 |
| PCIe 转 M.2 NVMe 转接板 | PCIe 转 M.2 M-key，2230 / 2242 / 2280 | 已测试 |
| NVMe SSD | M.2 NVMe，PCIe Gen3 x1，KIOXIA KEG60ZNS1T02 | 已测试 |
| PoE HAT | 802.3af / at，40 针排针 | 已测试 |

电源适配器随附可替换交流插头，请安装适合所在国家或地区的插头。USB-C 端必须提供 <strong>5 V / 5 A</strong> 输出。仅凭较高的 USB-PD 总功率无法确认是否满足这一要求。

保持散热器周围空气流通，并检查风扇连接器的引脚顺序。RTC 电池连接器的极性必须正确。

摄像头条目仅指映翰通测试过的模块，不能涵盖所有 IMX219 开发板、镜头或排线。请检查 FPC 宽度、触点朝向和开发板配置。

Mini DisplayPort（J9）只传输 DP 信号。连接 HDMI 显示器需使用内置 DP 转 HDMI 转换芯片的有源 Mini DP 转 HDMI 适配器。

PCIe 设备通过 FPC 排线接至 J10，因此每个设备还需要一块转接板。PCIe 默认关闭，须启用相应的启动覆盖层后才能识别。

可购买的配件见[映翰通商城](https://inhandgo.com/)。

### 40 针 HAT 兼容性 {#accessories-hat-compatibility}

Mo 68A 配有用于扩展板的 40 针排针。本节介绍可安装哪些 HAT、连接前应核对哪些引脚，以及如何在软件中启用 HAT 功能。

#### 机械适配 {#accessories-hat-compatibility--what-fits}

J11 为间距 2.54 mm 的 40 针排针，采用标准 HAT 外形和引脚编号。信号引脚使用 3.3 V 逻辑电平，2 脚和 4 脚提供 5 V 电源。

外形和引脚数量相同不足以确定 HAT 兼容。连接前请核对电平和所需软件。

#### 需要核对的引脚 {#accessories-hat-compatibility--pins-to-check}

| 引脚 | 功能 |
| --- | --- |
| 3, 5 | I2C0 |
| 8, 10 | UART5 |
| 12, 35, 38, 40 | I2S |
| 19, 21, 23, 24, 26 | SPI5 |
| 32 | PWM（ECAP0） |
| 33 | PWM（PWM5_B） |
| 11, 15, 22 | WKUP GPIO |
| 27, 28 | WKUP I2C0 与电源管理芯片共用。请勿在这些引脚上连接设备，也不要扫描此总线 |

!!! warning "警告"

    信号引脚为 3.3 V，不耐受 5 V。2 脚和 4 脚是为扩展板供电的 5 V 输出，不能作为信号引脚使用。

映射 HAT 引脚前，请注意以下事项。

- HAT 文档常用 GPIO17 等 BCM 编号，它们与 Linux GPIO 编号不同。请在[GPIO 与外设](#application-development-gpio-and-peripherals)中按物理位置查找引脚。
- 若 HAT 需要不同的引脚功能，需为其配置专用设备树覆盖层。
- 请勿假定开发板会自动识别 HAT。目前没有证据表明系统会读取 HAT 的标识 EEPROM，需要自行配置覆盖层。

#### 启用功能 {#accessories-hat-compatibility--turn-on-the-function}

HAT 所需的软件配置取决于其类型。

| HAT | 操作 |
| --- | --- |
| 在上述引脚上使用 I2C0、UART5、SPI5 或 PWM | 默认可用，无需额外操作 |
| WM8960 I2S 音频 HAT | 添加下列覆盖层 |
| 将所有信号引脚用作普通 GPIO | 添加 `ti/k3-j721s2-mo68a-rpi-hdr-gpio.dtbo` 后，这些引脚将不再提供 I2C0、UART5、I2S、SPI5 或 PWM |

镜像中的覆盖层位于 `/boot/dtb/ti/`，填写时使用 `ti/<file name>` 格式。所有覆盖层必须在 `/boot/uEnv.txt` 中写入同一行 `name_overlays`。请在该行保留 `ti/k3-j721s2-vision-apps.dtbo`，它是板端 AI 推理所必需的覆盖层。

1. 阅读 HAT 文档，记下所用接口和所需的覆盖层。
2. 以 root 身份编辑 `/boot/uEnv.txt` 中的 `name_overlays`。添加覆盖层，所有名称写在同一行，并保留 `ti/k3-j721s2-vision-apps.dtbo`。以下以 WM8960 音频 HAT 为例。

```ini
name_overlays=ti/k3-j721s2-vision-apps.dtbo ti/k3-j721s2-mo68a-wm8960-audio-hat.dtbo
```

3. 保存文件并执行 `sync`。
4. 关闭开发板电源。
5. 将 HAT 接到 J11。
6. 上电并启动开发板。
7. 检查 HAT 功能是否正常，例如确认系统已检测到相应设备。

完整步骤和其他覆盖层见[设备树覆盖层](#system-configuration-device-tree-overlays)。

#### 已检查的扩展配件 {#accessories-hat-compatibility--add-ons-that-we-have-checked}

| 扩展配件 | 状态 | 使用方法 |
| --- | --- | --- |
| PoE HAT（802.3af/at） | 已测试 | 上游交换机或供电器必须支持 802.3af 或 802.3at，HAT 的 4 针排针必须与开发板上的 J4 对齐。详见[网络](#mo-os-network)。 |
| WM8960 I2S 音频 HAT | 已包含覆盖层 | 在 `name_overlays` 中添加 `ti/k3-j721s2-mo68a-wm8960-audio-hat.dtbo` |
| 其他 HAT | 未测试 | 请自行检查引脚和覆盖层支持情况 |

除表中列出的两款 HAT 外，我们未测试其他型号。未列出的 HAT 也可能可用，但尚无法确认。

#### 连接 HAT 前 {#accessories-hat-compatibility--before-you-connect-a-hat}

请逐项检查以下内容。

1. 核对 HAT 的引脚用途。如果它驱动 27 脚或 28 脚，请勿将它用于本板。
2. 规划散热。开发板需要主动散热，风扇位于板上方。请为风扇和 HAT 预留足够的高度和通风空间，并对照[机械结构](#hardware-development-mechanical)中的图纸确认。
3. 连接或断开 HAT 前，先关闭开发板电源。
4. 核算 5 V 供电余量。2 脚和 4 脚的 5 V 电源与整块板共用，需将 HAT 功耗计入 5 V / 5 A 的总输入预算。

#### 相关章节 {#accessories-hat-compatibility--related-pages}

- [配件](#accessories)
- [GPIO 与外设](#application-development-gpio-and-peripherals)
- [设备树覆盖层](#system-configuration-device-tree-overlays)

## Mo 68A 常见问题 {#faq}

本节简要回答有关 Mo 68A 的常见问题。每条回答均附有详细说明的链接。

### 显示器一直黑屏 {#faq--the-display-stays-black}

J9 是 Mini DisplayPort 连接器，仅输出 DisplayPort 信号。HDMI 显示器需要带转换芯片的有源 Mini DisplayPort 转 HDMI 线缆，无源适配器无法工作。如果已启用 DSI 覆盖层但 J24 未连接显示屏，Mini DisplayPort 输出也会关闭。详见[显示与音频](#mo-os-display-and-audio)。

### 无法识别 NVMe 硬盘或 PCIe 网卡 {#faq--my-nvme-drive-or-pcie-network-card-is-not-found}

PCIe 默认关闭。SoC 仅有一个 4 通道 SerDes，eDP、PCIe 和 USB 3.0 最多只能同时启用两项。请在 `/boot/uEnv.txt` 的 `name_overlays` 中添加以下两个覆盖层之一，最多只能添加一个。

- `ti/k3-j721s2-mo68a-disable-usbss-for-pcie.dtbo` 停用 USB 3.0 SuperSpeed，保留 Mini DisplayPort 输出。
- `ti/k3-j721s2-mo68a-disable-edp-for-pcie.dtbo` 停用 Mini DisplayPort 输出，保留 USB 3.0 SuperSpeed。

保存并重启后生效。J10 是 16 针 FPC 连接器，接入 NVMe 硬盘或 PCIe 卡还需要转接板。详见[SerDes 的 eDP、PCIe 和 USB 3.0 组合](#system-configuration-serdes)。

### 开发板是否自带 Wi-Fi 或蓝牙？ {#faq--is-there-wi-fi-or-bluetooth-on-the-board}

开发板没有板载无线模块。我们已验证的网卡有 USB 接口的联发科 MT7921AU（EDUP EP-AX1678）和 PCIe 接口的 Intel AX210，两者的固件均已包含在镜像中。详见[网络](#mo-os-network)和[支持的配件](#accessories-supported-accessories)。

### 能否同时连接两个 MIPI 摄像头？ {#faq--can-i-connect-two-mipi-cameras}

当前型号不支持。Mo68A-4G-DC 和 Mo68A-8G-DC 的 J24 为 DSI，J25 为 CSI-2。此配置由板上的电阻决定，无法通过覆盖层修改。请运行以下命令查看开发板型号。

```bash
sudo onie-tlv-read
```

第二路摄像头输入可使用 USB 摄像头。详见[摄像头与视频](#application-development-camera-and-video)。

### 创建推理会话时立即报错 “Create state function failed. Return value:-1” {#faq--inference-fails-as-soon-as-i-create-a-session-create-state-function-failed-return-value-1}

常见原因有两种。一是没有使用 `sudo`，因为 C7x-MMA 推理需要 root 权限。二是编译模型时使用了不同版本的 edgeai-tidl-tools。请用 `/etc/inhand-release` 中 `TIDL_TAG` 指定的标签重新编译模型。详见[已知问题与错误参考](#application-development-ai-known-issues)。

### 应该使用哪个版本的 edgeai-tidl-tools？ {#faq--which-edgeai-tidl-tools-version-should-i-use}

运行 `cat /etc/inhand-release` 并查看 `TIDL_TAG`。固件 V1.1.1 使用 `11_02_17_00`。在电脑上检出相同的标签，将 `SOC` 设为 `J721S2`，并使用 Ubuntu 22.04 和 Python 3.10。详见[搭建工具链](#application-development-ai-toolchain)。

### 8 TOPS 算力由两个推理内核共同提供吗？ {#faq--is-8-tops-delivered-by-two-inference-cores}

不是。TI TDA4VE88 有两个 C7x DSP，其中仅一个配有 MMA，8 TOPS 算力来自这一个内核。TIDL 模型运行在 C7x_1/MMA 上，第二个 DSP 无法提供另一套等效的推理引擎。详见[推理 API](#application-development-ai-inference-apis)。

### 应该使用什么电源？ {#faq--which-power-supply-should-i-use}

请选择可提供 5 V / 5 A 的 USB Type-C 适配器。须核对适配器在 5 V 档位下可提供的电流，不能只看总功率。详见[供电与散热](#hardware-development-power-and-thermal)。

### 是否需要风扇？ {#faq--do-i-need-a-fan}

需要。规格要求主动散热，风扇接到 J7（5 V，4 针）。内核自动控制风扇转速。在两个 DSP 和两个 CPU 内核都满载的测试中，我们记录到 101.76 °C 的芯片温度。允许的环境温度范围为 0 至 50 °C。详见[供电与散热](#hardware-development-power-and-thermal)。

### 首次登录应如何操作？ {#faq--how-do-i-log-in-for-the-first-time}

首次启动时，串口控制台会自动以 root 身份登录并提示设置新密码。Armbian 默认值见[官方首次登录说明](https://developer.inhand.com/docs/mo-68a/getting-started/first-boot/#without-a-profile-you-answer-the-setup-at-the-first-login)。随后创建自己的用户账户。也可以通过 Armbian Imager 的 Autoconfig 配置文件在首次启动前完成这些设置。详见[首次启动](#getting-started-first-boot)和[串口控制台](#low-level-development-serial-console)。

### 是否预装了 Docker？ {#faq--is-docker-installed}

未预装。使用 `sudo apt install docker.io` 即可安装，无需修改内核。详见[容器](#application-deployment-containers)。

### 40 针排针能否接入 5 V 信号？ {#faq--can-i-put-5-v-signals-on-the-40-pin-header}

不能。信号引脚为 3.3 V，不耐受 5 V。2 脚和 4 脚是为扩展板供电的 5 V 输出。详见[40 针 HAT 兼容性](#accessories-hat-compatibility)。

### 系统安装在哪里？ {#faq--where-is-the-system-installed}

microSD 卡既是启动介质，也存放根文件系统。开发板没有 eMMC。详见[存储与启动](#system-configuration-storage-and-boot)。

### 寻求支持时应提供哪些资料？ {#faq--what-should-i-send-when-i-ask-for-support}

请提供 `/etc/inhand-release` 的内容、串口启动日志、开发板型号和 PCB 版本。详见[串口控制台](#low-level-development-serial-console)。也可以通过[联系页面](https://developer.inhand.com/contact/)联系我们。

### 知识库 {#faq-knowledge-base}

每个条目描述一个问题的现象、原因和解决方法。

#### HDMI 显示器一直黑屏 {#faq-knowledge-base--an-hdmi-monitor-stays-dark}

<strong>现象</strong>。开发板已启动，可以通过 SSH 或串口控制台登录，但通过适配器接到 J9 的 HDMI 显示器没有画面。

<strong>原因</strong>。J9 是 Mini DisplayPort，仅输出 DP 信号，因此无源 Mini DP 转 HDMI 适配器无法驱动显示器。

<strong>检查</strong>。在开发板上执行以下命令。

```bash
cat /sys/class/drm/card*/card*-DP-*/status
```

`connected` 表示开发板已检测到显示器。

<strong>解决方法</strong>。使用内置转换芯片的有源 Mini DP 转 HDMI 适配器，或通过 Mini DP 转 DP 线缆连接 DisplayPort 显示器。线缆选择见[显示与音频](#mo-os-display-and-audio)。配件清单中的 1.8 m 转接线已经过测试，详见[支持的配件](#accessories-supported-accessories)。

若更换线缆后仍然黑屏，请检查 `/boot/uEnv.txt` 中的 `name_overlays`。覆盖层 `ti/k3-j721s2-mo68a-disable-edp-for-pcie.dtbo` 会关闭 J9 并启用 PCIe。组合方式见[SerDes 的 eDP、PCIe 和 USB 3.0 组合](#system-configuration-serdes)。DSI 覆盖层也可能使 J9 没有画面，请参见下一条。

#### 启用 DSI 显示屏后 Mini DisplayPort 停止输出 {#faq-knowledge-base--the-mini-displayport-output-stops-after-you-turn-on-the-dsi-display}

<strong>现象</strong>。在 `/boot/uEnv.txt` 中的 `name_overlays` 添加 `ti/k3-j721s2-mo68a-dsi-rpi-7inch-panel-mipi0.dtbo` 并重启后，接在 J9 上的显示器没有画面。

<strong>原因</strong>。已启用 DSI 覆盖层，但 J24 未连接面板。显示子系统初始化失败，Mini DisplayPort 也随之停止输出。

<strong>检查</strong>。打开 `/boot/uEnv.txt`，查看 `name_overlays` 所在行是否有该覆盖层。

<strong>解决方法</strong>。任选以下一种方式。

1. 关闭开发板电源，将面板接到 J24，重新上电并检查显示效果。
2. 此时显示器不可用，请通过 SSH 或[串口控制台](#low-level-development-serial-console)登录。以 root 身份编辑 `/boot/uEnv.txt`，从 `name_overlays` 行删除 DSI 覆盖层，保留其他覆盖层，尤其是 `ti/k3-j721s2-vision-apps.dtbo`。保存文件，执行 `sync` 并重启。

[设备树覆盖层](#system-configuration-device-tree-overlays)介绍如何编辑 `name_overlays`。[显示与音频](#mo-os-display-and-audio)介绍 DSI 面板设置和 J9 的工作情况。

## Mo 68A 资源下载 {#resource-download}

### 硬件文件 {#resource-download--hardware-files}

| 文档 | 下载 |
| --- | --- |
| 规格书 | [Mo68A_datasheet_V1.2-20261218.pdf](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_datasheet_V1.2-20261218.pdf) 2.6 MB |
| 用户手册（PDF） | [Mo68A_user_manual_V1.0-20261229.pdf](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_user_manual_V1.0-20261229.pdf) 2.7 MB |
| 原理图 | [Mo68A_schematic_V1.1-20261021.pdf](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_schematic_V1.1-20261021.pdf) 1018 KB |
| 40 针排针引脚定义 | [Mo68A_pinout_V1.0-20261028.pdf](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_pinout_V1.0-20261028.pdf) 80 KB<br>根据 Mo 68A 用户手册 V1.0 第 14 节生成。 |
| 机械图（二维） | [Mo68A_mechanical_drawing_V1.1-20261029.pdf](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_mechanical_drawing_V1.1-20261029.pdf) 156 KB<br>硬件工程团队于 2026-10-29 提供的 V1.1 图纸，原始 PDF，含尺寸标注视图和侧视图。 |
| 机械图（DXF） | [Mo68A_2d_dxf_V1.1-20261029.dxf](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_2d_dxf_V1.1-20261029.dxf) 3.0 MB<br>硬件工程团队 V1.1 带尺寸标注的机械图，原始 DXF。 |
| 三维模型（STEP） | [Mo68A_3d_model_V1.1-20261029.stp.zip](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_3d_model_V1.1-20261029.stp.zip) 17.3 MB<br>ZIP 中包含 MO_68a_pcb_mb_v1_1.stp（123,006,892 字节），为所提供的 V1.1 装配模型，STEP 内容未改动。 |
| 元件位号图 | [Mo68A_component_placement_V1.1-20260506.pdf](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_component_placement_V1.1-20260506.pdf) 295 KB |
| FCC 供应商符合性声明（第 15 部分，A 类） | [Mo68A_fcc_sdoc_V1.0-20261207.pdf](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_fcc_sdoc_V1.0-20261207.pdf) 819 KB<br>由 BACL（昆山）为 InHand Networks, Inc. 出具，报告编号 RKSA261105002-00A。 |
| FCC 第 15 部分 B 子部分测试报告（A 类） | [Mo68A_fcc_test_report_V1.0-20261207.pdf](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_fcc_test_report_V1.0-20261207.pdf) 3.4 MB<br>BACL 报告 RKSA261105002-00A，修订版 R1V1（初始版本）。 |
| ICES-003 符合性证明（A 类） | [Mo68A_ised_attestation_V1.0-20261207.pdf](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_ised_attestation_V1.0-20261207.pdf) 511 KB<br>BACL 证明 AOC RKSA261105002-08。 |
| ICES-003 第 7 版测试报告（A 类） | [Mo68A_ised_test_report_V1.0-20261207.pdf](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_ised_test_report_V1.0-20261207.pdf) 3.4 MB<br>BACL 报告 RKSA261105002-08A，修订版 R1V1（初始版本）。 |
| EMC 符合性证明（EN 55032 A 类、EN 55035、EN IEC 61000-3-2、EN 61000-3-3） | [Mo68A_ce_emc_attestation_V1.0-20261207.pdf](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_ce_emc_attestation_V1.0-20261207.pdf) 548 KB<br>BACL 证明 AOC RKSA261105002-02，不能替代欧盟符合性声明。 |
| EN 55032 / EN 55035 EMC 测试报告（A 类） | [Mo68A_ce_emc_test_report_V1.0-20261207.pdf](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_ce_emc_test_report_V1.0-20261207.pdf) 7.4 MB<br>BACL 报告 RKSA261105002-01A，修订版 R1V1（初始版本）。 |
| 安全符合性证明（EN IEC 62368-1:2024+A11:2024） | [Mo68A_ce_safety_attestation_V1.0-20261209.pdf](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_ce_safety_attestation_V1.0-20261209.pdf) 636 KB<br>BACL 证明 AOC RKSA261105002-10，不能替代欧盟符合性声明。 |
| EN IEC 62368-1:2024+A11:2024 安全测试报告 | [Mo68A_ce_safety_test_report_V1.0-20261207.pdf](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_ce_safety_test_report_V1.0-20261207.pdf) 1.8 MB<br>BACL 报告 RKSA261105002-SF。 |

每个文件的 SHA-256 校验值均收录在 [SHA256SUMS.txt](https://developer.inhand.com/docs/downloads/hardware/mo68a/SHA256SUMS.txt) 中。请用 `sha256sum -c SHA256SUMS.txt --ignore-missing` 校验下载文件。已撤回的版本不在列表中。

### 软件和源码 {#resource-download--software-and-source}

| 文档 | 下载 |
| --- | --- |
| 操作系统镜像 | [V1.1.1 →](https://developer.inhand.com/software/#mo-68a-images) |
| mo-models | [开发板资源 →](https://developer.inhand.com/models/#mo-68a) |
| mo-tools | [开发板资源 →](https://developer.inhand.com/tools/#mo-68a) |
| mo-examples | [开发板资源 →](https://developer.inhand.com/examples/#mo-68a) |
| 源代码（SDK、BSP） | [github.com/inhandnet/mo68a-armbian](https://github.com/inhandnet/mo68a-armbian) |
| 认证 | [状态和文档 →](https://developer.inhand.com/hardware/#certifications) |

另请参阅[发行说明](#resource-download-release-notes)和[版本对照表](#resource-download-version-map)。

### 发行说明 {#resource-download-release-notes}

Mo 68A 固件版本按从新到旧的顺序排列。镜像及校验值见[资源下载](#resource-download)，各版本包含的组件版本见[版本对照表](#resource-download-version-map)。

#### 1.1.1 - 2026-12-17 {#resource-download-release-notes--111---2026-12-17}

<em>Mo68A-8G-DC 和 Mo68A-4G-DC 现可共用同一镜像。</em>

##### 新增内容 {#resource-download-release-notes--added}

- 支持 Mo68A-4G-DC。

#### 1.1.0 - 2026-12-08 {#resource-download-release-notes--110---2026-12-08}

<em>首个正式版本。</em>

### 版本对照表 {#resource-download-version-map}

Mo 68A 镜像包含引导程序、内核、Debian 桌面系统、TI 设备固件和 TIDL 运行时，统一使用一个固件版本号。

#### 从 Mo 68A 读取版本 {#resource-download-version-map--read-the-versions-off-mo-68a}

`/etc/inhand-release` 记录固件版本、TI SDK 版本、TIDL 标签以及构建镜像所用的源码信息。

```bash
cat /etc/inhand-release
```

```text
# PLEASE DO NOT EDIT THIS FILE
MODEL_NAME=Mo68A
FIRMWARE_VERSION=1.1.1
BUILD_TIMESTAMP=2026-12-15T11:34:55Z
TI_SDK_VERSION=11.01.00.03
TIDL_TAG=11_02_17_00
ARMBIAN_UPSTREAM_COMMIT=1890d7f6566a65202f73730b469d024c20f863b8
MO68A_ARMBIAN_COMMIT=23b0e3852c93077d9009c5e46134f391536b2f63
TI_SDK_ARTIFACT_SHA256=e55872b726cfffd79f8f6f9184e2250f5176898a3268d016a3f199afdd4679ec
```

最后三行列出镜像的构建来源，包括 Armbian 上游提交、Mo 68A 构建仓库提交，以及解压到构建目录中的 TI SDK 产物校验值。

内核版本

```bash
uname -r
```

系统发行版本

```bash
cat /etc/os-release
```

Armbian 版本

```bash
cat /etc/armbian-release
```

U-Boot 版本

```bash
strings /proc/device-tree/chosen/u-boot,version
```

这些信息共同标识一个镜像。以下为固件 V1.1.1 报告的版本。

| 组件 | 参数值 |
| --- | --- |
| 固件 | `1.1.1` |
| TI SDK 版本 | `11.01.00.03` |
| TIDL 标签 | `11_02_17_00` |
| 内核 | `6.12.35-vendor-k3-mo68a` |
| 系统发行版本 | `13 (trixie)` |
| Armbian 版本 | `26.02.0-trunk` |
| 引导程序 | U-Boot `2025.01` |

#### 电脑编译模型时，edgeai-tidl-tools 必须使用 TIDL_TAG 指定的标签 {#resource-download-version-map--tidl_tag-is-the-edgeai-tidl-tools-tag-your-pc-must-use-to-compile-models}

请在电脑上使用 `edgeai-tidl-tools` 编译模型，然后在 Mo 68A 上执行推理。必须检出与 `/etc/inhand-release` 中 `TIDL_TAG` 相同的标签。使用其他标签编译的模型将无法加载。按该标签在电脑上安装 `edgeai-tidl-tools` 的步骤见[搭建工具链](#application-development-ai-toolchain)。
