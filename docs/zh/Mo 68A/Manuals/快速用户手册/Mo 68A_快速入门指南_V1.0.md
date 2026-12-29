# Mo 68A 快速入门 {#getting-started}

Mo 68A 从开箱到首次运行 AI 推理，约需 10 分钟。

- [准备工作](#getting-started-preparation) — Mo 68A 的电源、必需的散热装置、SD 卡、访问方式和可选配件。
- [安装操作系统](#getting-started-install-os) — 将 Mo 68A 的 Debian 镜像写入 microSD 卡。
- [首次启动](#getting-started-first-boot) — 在 Mo 68A 上完成 Armbian 设置并通过 SSH 连接。
- [首次运行 NPU 示例](#getting-started-first-npu-demo) — 在 Mo 68A 的 C7x-MMA 上运行 TIDL 示例模型。
- [后续步骤](#getting-started-next-steps) — Mo 68A 启动后的操作建议。

## 准备工作 {#getting-started-preparation}

Mo 68A 从 microSD 卡启动。先确定首次登录开发板的方式，再准备相应物品。

### 选择使用方式 {#getting-started-preparation--choose-your-use-case}

首次登录设置只在当前连接的控制台上运行一次。如果写卡时已通过 Armbian Imager 的首次启动配置文件填好所有设置，则会跳过此步骤。

| 使用方式 | 连接的设备 | 首次登录设置位置 |
| --- | --- | --- |
| <strong>桌面模式</strong> | 显示器、USB 键盘和鼠标 | 开发板连接的显示器 |
| <strong>无显示器模式</strong> | 通过 USB 转 UART 适配器连接电脑 | 电脑上的串口终端 |

两种模式下，开发板联网后均默认启用 SSH。

### 必备物品 {#getting-started-preparation--required-items}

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

### 显示器连接方案 {#getting-started-preparation--display-options}

Mini DisplayPort（J9）仅输出 DP 信号。请根据显示器的输入接口选择线缆。

| 显示器输入接口 | 所需线缆或转接器 |
| --- | --- |
| DisplayPort | Mini DP 转 DP 线缆 |
| HDMI | 内置 DP 转 HDMI 转换芯片的<strong>有源</strong> Mini DP 转 HDMI 适配器 |

!!! note "注意"

    Mo 68A 不支持无源 Mini DP 转 HDMI 适配器。如果 HDMI 显示器黑屏，请先检查适配器。

### 选择 microSD 卡 {#getting-started-preparation--choosing-a-microsd-card}

卡容量至少为 <strong>16 GB</strong>，速度等级为 <strong>Class 10 / UHS-I</strong>。容量更大的卡可为更新、AI 模型和个人数据预留更多空间。写入镜像会擦除卡上的内容，请先备份需要保留的数据。

### 准备串口控制台 {#getting-started-preparation--preparing-the-serial-console}

使用无显示器模式时，请先安装串口终端，再给开发板上电，以便完整记录启动日志。

<strong>串口设置</strong>为 115200 波特、8 位数据位、无校验、1 位停止位、无流控。

```bash
# Linux
minicom -D /dev/ttyUSB0 -b 115200

# macOS
screen /dev/cu.usbserial-* 115200
```

设备路径仅为示例，请使用系统实际分配的路径。Windows 用户可使用 PuTTY 或 Tera Term，选择适配器对应的 COM 口。

### 可选配件 {#getting-started-preparation--optional-accessories}

按需准备以下配件。

| 配件 | 规格 | 用途 |
| --- | --- | --- |
| RTC 电池 | CR2032，2 针 JST SH 插头，间距 1.0 mm | 开发板关机时维持时钟运行 |
| 摄像头模块 | MIPI CSI-2，例如 IMX219 | 运行摄像头和 AI 示例 |
| USB 无线网卡 | Wi-Fi 6，采用联发科 MT7921AU 芯片组 | 无网线时接入无线网络 |

#### PCIe 扩展 {#getting-started-preparation--pcie-expansion}

开发板通过 FPC 连接器 J10 引出 PCIe，每个设备还需一块转接板。

| 配件 | 规格 | 用途 |
| --- | --- | --- |
| PCIe M.2 转接板 | 用 FPC 排线连接 J10 | 安装 M.2 卡 |
| NVMe SSD | M.2, PCIe Gen3 x1 | 扩展 microSD 卡以外的存储空间 |
| Wi-Fi 6E 网卡 | M.2 2230 A+E 键位，例如 Intel AX210，另配两根天线 | 通过 PCIe 接入无线网络 |

PCIe 默认关闭。启用后需停用 Mini DisplayPort 或 USB 3.0。三种组合和切换方法见 [SerDes](https://developer.inhand.com/docs/mo-68a/system-configuration/serdes/)。

[配件](https://developer.inhand.com/docs/mo-68a/accessories/)一章列出了映翰通测试过的上述各类配件型号。

## 安装操作系统 {#getting-started-install-os}

Mo 系列开发板从 microSD 卡启动。在电脑上将操作系统镜像写入卡，再把卡插入开发板。

!!! warning "警告"

    写入镜像会擦除卡上的所有内容。

### 1. 下载镜像 {#getting-started-install-os--1-download-the-image}

从[映翰通资源中心](https://www.inhand.com/en/resources-center/#/IndustrialDigitalization/AISingleBoardComputer/MO68A)下载最新镜像。

写入前请计算下载文件的 SHA-256 校验值。以下以 V1.1.0 固件为例。

```bash
sha256sum Armbian-Mo68A_1.1.0_Mo68a_trixie_vendor_6.12.35_xfce_desktop.img.xz
```

计算结果必须与[软件](https://developer.inhand.com/software/#mo-68a-images)页面中该版本的<strong>文件详情与校验（File details and verification）</strong>所列 SHA-256 值一致。若不一致，说明下载文件不完整或已损坏，请重新下载。

### 2. 使用 Armbian Imager 写入镜像 {#getting-started-install-os--2-write-the-image-with-armbian-imager}

1. 下载并安装 [Armbian Imager](https://imager.armbian.com/)。根据电脑的操作系统选择 Windows、macOS 或 Linux 版本。

    ![在 Windows 上下载并安装 Armbian Imager](images/mo68a-quick-c50298bbf52a826a.gif)

2. 单击 <strong>Use Custom Image</strong>，选择已下载的操作系统镜像，然后单击 <strong>Open</strong>。

    ![在 Armbian Imager 中单击 Use Custom Image，选择 Mo 68A 操作系统镜像，再单击 Open](images/mo68a-quick-1b02d6357917477e.gif)

3. 将 microSD 卡插入读卡器并连接电脑。在 <strong>Storage</strong> 中选择 microSD 卡。核对设备名称和容量，确认选中了正确的卡。

    ![在 Armbian Imager 中选择 microSD 卡，检查 Confirm Selection 并选择 Autoconfig 配置文件](images/mo68a-quick-7b5ebb86ac132767.gif)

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

    ![在 Armbian Imager 中写入并校验 microSD 卡，然后单击 Done](images/mo68a-quick-37cfa4a1f58a4c15.gif)

5. 安全弹出并取出卡。

写卡完成后，继续阅读[首次启动](#getting-started-first-boot)，连接开发板、上电并完成设置。

如需从源码创建镜像，请参见[从源码构建](https://developer.inhand.com/docs/mo-68a/low-level-development/build-from-source/)。

## 首次启动 {#getting-started-first-boot}

写好镜像后，选择开发板的使用方式，连接设备并上电。可通过卡中的 Armbian Imager 首次启动配置文件完成设置，也可以在首次登录时手动设置。

### 1. 选择使用方式 {#getting-started-first-boot--1-choose-your-use-case}

开发板可以在桌面模式或无显示器模式下运行。选择的模式决定了要连接哪些设备、在哪里完成设置以及后续如何使用开发板。

#### 桌面模式 {#getting-started-first-boot--run-as-a-desktop-computer}

- <strong>连接</strong>显示器、键盘、鼠标和网线。还可接入 USB 转 UART 适配器查看启动日志。
- 在开发板本机控制台上<strong>完成设置</strong>。卡中已有完整首次启动配置文件时跳过此步骤。
- 在 Xfce 桌面环境中<strong>工作</strong>。

#### 无显示器模式 {#getting-started-first-boot--run-as-a-headless-computer}

- <strong>连接</strong> USB 转 UART 适配器和网线。
- 通过串口控制台<strong>完成设置</strong>。卡中已有完整首次启动配置文件时跳过此步骤。
- 从另一台电脑通过 SSH <strong>访问</strong>开发板。

### 2. 连接开发板 {#getting-started-first-boot--2-connect-the-board}

务必在上电前接好所有设备。带电插入外设可能会损坏开发板或外设。

![Mo 68A 俯视图，各接口已标出位号，包括 J7 风扇、J23 microSD、J9 Mini DisplayPort、J2 和 J3 USB、J1 以太网、J6 调试 UART、J5 USB-C 电源](images/mo68a-quick-6e982a39e3500686.webp)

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

如果接入了串口适配器，也要在上电前打开串口终端，否则会错过早期启动日志。设置方法见[串口控制台](https://developer.inhand.com/docs/mo-68a/low-level-development/serial-console/)。

### 3. 上电 {#getting-started-first-boot--3-power-on}

将电源适配器接到 J5，再接通市电。指示灯 D1 立即亮红灯，系统就绪后变为绿灯常亮。

### 4. 完成设置 {#getting-started-first-boot--4-finish-the-setup}

#### 已有完整的首次启动配置文件时无需手动设置 {#getting-started-first-boot--with-a-complete-first-boot-profile-there-is-no-setup-to-do}

若配置文件包含 root 密码、用户账户、区域设置和时区，系统将自动完成设置，开发板即可使用。

桌面模式下，开发板直接进入 Xfce 桌面。

无显示器模式下，串口控制台将进入 root shell，SSH 已就绪。请使用配置文件中的账户，按[通过 SSH 连接](#getting-started-first-boot--5-connect-over-ssh)中的说明操作。

#### 没有配置文件时，在首次登录时手动完成设置 {#getting-started-first-boot--without-a-profile-you-answer-the-setup-at-the-first-login}

首次启动时，控制台会自动以 `root` 身份登录并立即运行 Armbian 设置程序。此时键盘采用 QWERTY 布局。请按提示完成以下操作。

1. 设置新的 root 密码。Armbian 公布的默认值见[官方首次登录说明](https://developer.inhand.com/docs/mo-68a/getting-started/first-boot/#without-a-profile-you-answer-the-setup-at-the-first-login)。
2. 选择默认 shell，可选 `bash` 或 `zsh`。
3. 创建具有 `sudo` 权限的普通用户账户，用于日常操作。仅在管理系统时使用 `root`。
4. 设置系统区域和时区。

设置完成后，桌面模式将启动 Xfce 桌面。无显示器模式下，串口控制台会显示 shell 提示符，SSH 已就绪。请使用刚创建的账户，按[通过 SSH 连接](#getting-started-first-boot--5-connect-over-ssh)中的说明操作。

### 5. 通过 SSH 连接 {#getting-started-first-boot--5-connect-over-ssh}

SSH 默认启用。如果首次启动配置文件中未指定固定地址，开发板会通过 DHCP 获取地址。在开发板上执行以下命令查看地址。

```bash
ip addr show
```

然后在电脑上执行以下命令。

```bash
ssh "${BOARD_USER:?Set BOARD_USER}@${BOARD_IP:?Set BOARD_IP}"
```

请先在电脑上设置两个变量。`BOARD_USER` 是在设置程序或首次启动配置文件中指定的账户，`BOARD_IP` 是上一步查到的地址。任一变量未设置时，命令会停止并提示需要设置的变量名。

### 6. 检查系统 {#getting-started-first-boot--6-check-the-system}

执行以下命令查看开发板当前的系统信息。

```bash
uname -r                  # kernel version
cat /etc/inhand-release   # model and versions
lsblk                     # partitions
ip addr show              # network interfaces and addresses
timedatectl status        # time and timezone
```

开发板启动后，继续阅读[首次运行 NPU 示例](#getting-started-first-npu-demo)。

## 首次运行 NPU 示例 {#getting-started-first-npu-demo}

本节介绍如何在 Mo 68A 上运行 TI 示例模型，并查看 TIDL 将每个模型的多少计算节点卸载到 C7x-MMA。部署自己的模型前，可用此方法快速确认加速器能否完成整个推理流程。

先在 x86 电脑上编译模型，再把模型及编译产物传到 Mo 68A 上进行板端推理。具体步骤见[搭建工具链](https://developer.inhand.com/docs/mo-68a/application-development/ai/toolchain/)和[编译自己的模型](https://developer.inhand.com/docs/mo-68a/application-development/ai/compile-your-own-model/)。

### 1. 在 Mo 68A 上克隆 edgeai-tidl-tools {#getting-started-first-npu-demo--1-clone-edgeai-tidl-tools-on-mo-68a}

镜像已预装 TIDL 运行时库，尚未包含代码仓库。请在 Mo 68A 上读取 `TIDL_TAG` 并检出对应标签。

```bash
cat /etc/inhand-release
```

将 `TIDL_TAG` 手动设为文件中显示的标签，再运行以下命令。变量为空时，检查会中止后续命令。

```bash
: "${TIDL_TAG:?Set TIDL_TAG first}" && cd ~ && git clone https://github.com/TexasInstruments/edgeai-tidl-tools.git && cd edgeai-tidl-tools && git checkout "$TIDL_TAG"
```

### 2. 设置环境变量 {#getting-started-first-npu-demo--2-setup-environment-variables}

```bash
export SOC=J721S2
```

### 3. 传输模型编译产物 {#getting-started-first-npu-demo--3-transfer-compiled-model-artifacts}

在编译模型的电脑上执行以下命令。手动将 `BOARD_USER` 设为开发板上创建的账户，将 `BOARD_IP` 设为板端地址。若任一变量为空，检查会中止管道命令。

```bash
: "${BOARD_USER:?Set BOARD_USER first}" && \
: "${BOARD_IP:?Set BOARD_IP first}" && \
cd ~/edgeai-tidl-tools/runtimes/examples && \
tar -czf - data/ model-artifacts/ \
  | ssh "$BOARD_USER@$BOARD_IP" \
      "cd ~/edgeai-tidl-tools/runtimes/examples && tar -xzf -"
```

### 4. 运行示例模型 {#getting-started-first-npu-demo--4-run-the-example-models}

在 Mo 68A 上分别使用两种运行时进行推理。在 C7x-MMA 上推理需要 root 权限。

```bash
cd ~/edgeai-tidl-tools/runtimes/examples/python/basic_example
sudo python3 basic_example.py --config ./config.yaml -r onnxrt   --infer
sudo python3 basic_example.py --config ./config.yaml -r tflitert --infer
```

输出将保存到 `~/edgeai-tidl-tools/runtimes/examples/python/basic_example/outputs/{model_name}/offload/frame_{frame_num}/`。

### 5. 检查卸载到加速器的节点数 {#getting-started-first-npu-demo--5-check-how-much-was-offloaded}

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

## 后续步骤 {#getting-started-next-steps}

快速入门到此结束。后续可根据开发目标选择相应章节。

| 目标 | 建议阅读 |
| --- | --- |
| 运行预编译模型 | [预编译模型](https://developer.inhand.com/docs/mo-68a/application-development/ai/model-hub/)，涵盖 `/opt/model_zoo` 下的目标检测、人脸检测、人体姿态估计和语义分割模型 |
| 围绕模型构建应用 | [YOLO 从检测结果到业务事件](https://developer.inhand.com/docs/mo-68a/application-development/ai/tutorial-yolo/)，检测视频片段中的行人并生成区域占用事件 |
| 在自己的代码中调用模型 | [推理 API](https://developer.inhand.com/docs/mo-68a/application-development/ai/inference-apis/)，在 Python 中通过 ONNX Runtime 或 TFLite Runtime 调用 TIDL |
| 自行编译模型 | 先[搭建工具链](https://developer.inhand.com/docs/mo-68a/application-development/ai/toolchain/)，再[编译自己的模型](https://developer.inhand.com/docs/mo-68a/application-development/ai/compile-your-own-model/)，两步都在 x86 电脑上完成 |
| 了解模型运行速度 | [性能与基准测试](https://developer.inhand.com/docs/mo-68a/application-development/ai/benchmarks/)，列出镜像内各模型的实测耗时，并介绍如何测试自己的模型 |
| 从摄像头采集图像 | [摄像头与视频](https://developer.inhand.com/docs/mo-68a/application-development/camera-and-video/)，介绍 CSI-2 采集、传感器配置和 GStreamer 预览 |
| 使用 40 针排针 | [GPIO 与外设](https://developer.inhand.com/docs/mo-68a/application-development/gpio-and-peripherals/)，介绍两个 GPIO 域以及 SPI、UART、I2C 和 PWM |
| 启用默认关闭的外设 | [设备树覆盖层](https://developer.inhand.com/docs/mo-68a/system-configuration/device-tree-overlays/)，列出镜像附带的覆盖层并说明启用方法 |
| 添加 NVMe SSD 或 PCIe 无线网卡 | [SerDes](https://developer.inhand.com/docs/mo-68a/system-configuration/serdes/)，PCIe 默认关闭，启用后需停用 Mini DisplayPort 或 USB 3.0 |
| 接入网络 | [网络](https://developer.inhand.com/docs/mo-68a/mo-os/network/)，介绍以太网、PoE 和无线网卡 |
| 运行容器 | [容器](https://developer.inhand.com/docs/mo-68a/application-deployment/containers/)，介绍如何安装和运行 Docker |
| 自行构建镜像 | [从源码构建](https://developer.inhand.com/docs/mo-68a/low-level-development/build-from-source/)，在 x86_64 Ubuntu 22.04 主机上构建 Armbian |
