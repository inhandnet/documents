# Mo 62A 快速入门 {#getting-started}

准备 Mo 62A，安装 Mo OS，登录系统并运行第一个 AI 演示。

- [准备工作](#getting-started-preparation) — Mo 62A 所需的电源、SD 卡、线缆和可选配件。
- [安装操作系统](#getting-started-install-os) — 将 Mo 62A 的 Debian 镜像写入 microSD 卡。
- [首次启动](#getting-started-first-boot) — 连接 Mo 62A、上电、登录并检查配置。
- [运行第一个 NPU 演示](#getting-started-first-npu-demo) — 在 Mo62A 上使用 IMX219 摄像头或示例视频进行目标检测，选择模型和推理后端，并了解 HDMI 屏幕上显示的结果。
- [后续步骤](#getting-started-next-steps) — 选择下一项 Mo62A 任务，探索 AI 模型、开发应用、配置网络或连接硬件。

## 准备工作 {#getting-started-preparation}

### 必备物品 {#getting-started-preparation--required-items}

设置 Mo62A 前，请准备以下四样物品。

| 物品 | 说明 |
| --- | --- |
| USB-C 电源 | 推荐 5 V / 5 A。只要满足板卡的供电要求，品牌不限。 |
| 计算机 | 运行 Windows、macOS 或 Linux，用于写入 SD 卡 |
| microSD 卡 | 推荐至少 32 GB。除非所选版本有更高要求，否则 Mo62A 操作系统镜像最低需要 16 GB。请选择速度等级为 Class 10 / U1 或更高的 UHS-I 卡。 |
| microSD 读卡器 | 使用与存储卡兼容的内置卡槽或 USB 读卡器写入操作系统镜像 |

### 连接与访问 {#getting-started-preparation--connection-and-access}

请选择一种访问方式，准备相应的设备，无需备齐三套。以太网用于网络访问，调试 UART 提供串口控制台，显示器配合键盘和鼠标可用于访问本地桌面。

| 方式 | 说明 |
| --- | --- |
| 以太网 | 准备一根网线，在计算机和 Mo62A 之间建立网络连接。网络配置完成后，可通过 SSH 等方式远程访问。 |
| 调试 UART | 准备一条与板上调试接口兼容的 USB 转 UART 适配线，并在计算机上安装串口终端。接线和设置方法见“[串口控制台](https://developer.inhand.com/docs/mo-62a/low-level-development/serial-console/)”。 |
| 本地桌面 | 一根 micro HDMI 转 HDMI 线、一台 HDMI 显示器或电视，以及 USB 键盘和鼠标 |

### 可选配件 {#getting-started-preparation--optional-accessories}

仅在需要相应功能时准备以下配件。

| 物品 | 说明 |
| --- | --- |
| 散热风扇 | 兼容的 4 针 5 V PWM 风扇，用于加强散热 |
| RTC 备用电池 | 兼容的电池，用于在板卡断电时维持实时时钟运行 |
| 耳机或耳麦 | 3.5 mm 音频插孔支持音频输出和麦克风输入。如需同时使用两种功能，请选用兼容的带麦克风耳麦。 |
| CSI 摄像头 | 兼容的 MIPI CSI-2 摄像头（如 IMX219）及配套排线，用于摄像头和 AI 示例 |
| Wi-Fi 天线 | 带 U.FL 接头的兼容天线，用于 Wi-Fi 连接 |

### 选择 microSD 卡 {#getting-started-preparation--choosing-a-microsd-card}

请使用容量为 **32 GB 或以上** 的 microSD 卡，为系统更新、应用、AI 模型和个人文件预留空间。品牌不限。

除非所选版本有更高要求，否则 Mo62A 操作系统镜像最低需要 **16 GB** 的卡。不同版本的镜像大小可能不同，请核对所下载版本的要求。卡的容量必须足以容纳完整的解压镜像，仅能存放下载的 `.xz` 或 `.zip` 文件还不够。存储卡容量以十进制 GB 标注，镜像大小可能采用二进制 GiB。

一般情况下，推荐使用 **UHS-I** 存储卡，速度等级为 **Class 10 / U1 或更高**。UHS-I 表示总线接口，Class 10 和 U1 表示速度等级，与容量无关。这些选购建议不能保证在 Mo62A 上达到特定传输速度。有关卡片上的标识，请参阅[SD 协会速度等级指南](https://www.sdcard.org/developers/sd-standard-overview/speed-class/)。

建议选用 **A1 级** 的卡存放系统和应用，因为该评级考虑了随机访问性能。无需专门选购 A2 卡，其额外性能取决于主机支持，仅凭 A2 标识无法保证在 Mo62A 上获得更高性能。请参阅[应用性能等级](https://www.sdcard.org/developers/sd-standard-overview/application-performance-class/)。

请为计算机准备兼容的 microSD 读卡器，并备份卡上需要保留的文件。写入操作系统镜像会替换分区表并擦除已有数据。写入完整镜像前无需手动格式化存储卡。安装步骤见[安装操作系统](#getting-started-install-os)。

## 安装操作系统 {#getting-started-install-os}

Mo 系列板卡从 microSD 卡启动。请在计算机上将系统镜像写入卡中，再将卡插入板卡。

!!! warning "警告"
    写入镜像会擦除卡上的全部内容。

### 1. 下载镜像 {#getting-started-install-os--1-download-the-image}

下载[所选的 Mo62A 操作系统镜像](https://github.com/inhandnet/Mo62A/releases/download/V1.1.3/mo62a-trixie-xfce-V1.1.3.img.xz)，也可以[查看所有发行版本](https://github.com/inhandnet/Mo62A/releases)。

!!! note "注意"
    请同时下载对应的 [SHA256SUMS](https://github.com/inhandnet/Mo62A/releases/download/V1.1.3/SHA256SUMS) 文件，用于校验镜像。

**检查签名（适用于 V1.1.3 及更高版本）。** 每个发行版本还包含 `IMAGE.sha256`，其中一行记录了镜像的 SHA-256 校验值。对应的 OpenPGP 签名文件为 `IMAGE.sha256.sig`，由 **InHand Mo62A 固件发行签名密钥** 生成（Ed25519，指纹为 `C8DF F666 B62E D518 696B CCE6 E8C8 421A 061C 3C72`，有效期至 2029-11-29）。签名可用于确认镜像由 InHand 发布，且发布后未经篡改。在已安装 `gpgv` 和 `sha256sum` 的 Linux 计算机上执行以下操作。

1. 从 Mo62A 仓库下载 [`verify-image`](https://github.com/inhandnet/Mo62A/blob/HEAD/scripts/security/verify-image) 和公钥 [`mo62a-release-signing-key.gpg`](https://github.com/inhandnet/Mo62A/blob/HEAD/scripts/security/mo62a-release-signing-key.gpg)。请核对密钥指纹是否与上文一致，例如可使用 `gpg --show-keys --with-fingerprint mo62a-release-signing-key.gpg` 检查。

2. 将镜像、对应的 `.sha256` 和 `.sha256.sig` 文件从[发行页](https://github.com/inhandnet/Mo62A/releases)下载到同一目录，然后运行以下命令。

    ```bash
    chmod +x verify-image
    ./verify-image mo62a-release-signing-key.gpg mo62a-trixie-xfce-V1.1.3.img.xz
    ```

    只有当输出中含有 `Good signature from "InHand Mo62A Firmware Release Signing Key"`，并以镜像文件名及其后的 `OK` 结尾时，才可写入镜像。

### 2. 使用 Armbian Imager 写入镜像 {#getting-started-install-os--2-write-the-image-with-armbian-imager}

以下步骤以 Armbian Imager 为例，其他镜像写入工具（如 [balenaEtcher](https://etcher.balena.io/)）也可以使用。

1. 下载并安装 [Armbian Imager](https://imager.armbian.com/)，请选择与计算机系统对应的 Windows、macOS 或 Linux 版本。

    [![在 Windows 上下载并安装 Armbian Imager](images/mo62a-quick-1e036888a2c2ef71.gif)](images/mo62a-quick-aeeb12a93904a279.png)

2. 点击 **Use Custom Image（使用自定义镜像）**，选择下载的操作系统镜像，再点击 **Open（打开）**。

    [![在 Armbian Imager 中点击 Use Custom Image，选择 Mo62A 操作系统镜像并点击 Open](images/mo62a-quick-9661cf5c48fb7567.gif)](images/mo62a-quick-af32bb451f3ab2bf.png)

3. 将 microSD 卡插入读卡器，再将读卡器连接到计算机。在 **Storage（存储设备）** 中选择这张卡。请核对设备名称和容量，确保选对了卡。

    [![在 Armbian Imager 中选择 microSD 卡并核对 Confirm Selection 下的内容](images/mo62a-quick-70563c6fc88b27bf.gif)](images/mo62a-quick-b29ce975e07b35c7.png)

4. 点击 **Erase & Flash（擦除并写入）**。在解压、写入和校验镜像期间，请勿断开读卡器。出现 **Flash complete!（写入完成）** 后，点击 **Done（完成）**。

    [![使用 Armbian Imager 写入并校验 microSD 卡，然后点击 Done](images/mo62a-quick-d4dd13cee1c699e3.gif)](images/mo62a-quick-8f0d1a546499ae01.png)

5. 安全弹出卡片。

### 3. 预配置板卡 {#getting-started-install-os--3-pre-configure-the-board}

从 V1.1.3 开始，镜像不再设置默认密码。请在首次启动前通过 `sysconfig.txt` 设置登录账号的密码。主机名、Wi-Fi 和其他选项也可在该文件中设置。

!!! warning "请预先设置密码或使用串口控制台"
    如果没有设置 `user_password`，首次启动会在网络启动前暂停，并通过[调试串口控制台](https://developer.inhand.com/docs/mo-62a/low-level-development/serial-console/)（115200 波特，8N1）提示输入密码。这一步无法通过 SSH 或 HDMI 显示屏完成。如果没有 USB 转 UART 适配器，板卡将无法完成首次启动。

1. 写入镜像后，在计算机上打开 microSD 卡的 **BOOT** 驱动器。如果已经弹出读卡器，请重新连接。此时先不要给板卡上电。

    ![在 Windows 文件资源管理器的 BOOT 驱动器中选中 sysconfig.txt](images/mo62a-quick-2629867c51319014.png)

2. 用纯文本编辑器打开已有的 `sysconfig.txt` 文件。V1.1.3 随附文件中的登录配置如下。

    **`BOOT/sysconfig.txt — 随附的登录配置段`**

    ```ini
    # ---- Login user (created with sudo access) --------------------------------
    # Set a strong password here before powering on, or set it on the serial
    # console (115200 8N1). Networking starts after enrollment and reboot.
    user_name=debian
    #user_password=
    #user_realname=MO-62A User
    ```

    按需修改各项的值。要启用已注释的设置，请删除行首的 `#`。按 `key=value` 的格式填写，不加引号。请直接编辑已有的配置项，避免重复添加。不需要的设置请保持注释状态。

    **登录和主机名**

    设置用户名、密码和主机名。

    **`BOOT/sysconfig.txt — 登录与主机名`**

    ```ini
    user_name=alice
    user_password=REPLACE_WITH_YOUR_VALUE
    hostname=mo62a-lab
    ```

    密码至少需要 12 个字符，且须包含小写字母、大写字母、数字和其他字符中的至少三类。同一字符不得连续出现超过三次，系统还会拒绝常见的字典单词。若文件中的密码不符合要求，首次启动时需在串口控制台设置新密码。

    **Wi-Fi（可选）**

    如果希望首次启动时就连上 Wi-Fi，还需启用以下设置。换成自己的 Wi-Fi 网络名称和密码，并将 `wifi_country` 设为板卡使用地的两位字母国家代码。

    **`BOOT/sysconfig.txt — Wi-Fi`**

    ```ini
    wifi_ssid=YourNetworkName
    wifi_password=REPLACE_WITH_YOUR_VALUE
    wifi_country=US
    ```

    如果使用 DHCP 以太网，无需修改此文件中的网络设置。如需通过 SSH 密钥登录，请将一整行 OpenSSH 公钥填入 `user_ssh_key`，不能使用网址。静态以太网 IP 地址、时区及其他选项见[sysconfig.txt 配置参考](https://developer.inhand.com/docs/mo-62a/system-configuration/sysconfig-reference/)。

3. 将文件保存为不带 BOM 的 UTF-8 纯文本文件，文件名保持为 `sysconfig.txt`，不要保存成 `sysconfig.txt.txt`。安全弹出 microSD 卡，将其插入 Mo62A，然后按[首次启动](#getting-started-first-boot)中的说明连接板卡并上电。

首次启动时，板卡会设置密码，从 `sysconfig.txt` 中删除密码，生成本机 SSH 主机密钥并重启。网络只会在这次重启后启动，随后板卡应用其余设置并删除 `sysconfig.txt`。以后启动时不再读取此文件。登录后请检查设置是否生效。文件被删除并不能证明所有设置都已成功应用。

如需从源码生成镜像，请参阅[从源码构建](https://developer.inhand.com/docs/mo-62a/low-level-development/build-from-source/)。

## 首次启动 {#getting-started-first-boot}

开始前，请按[安装操作系统](#getting-started-install-os)中的步骤将镜像写入 microSD 卡。自 V1.1.3 起，系统不再提供默认密码。请在上电前通过 `sysconfig.txt` 设置密码，具体方法见[预配置板卡](#getting-started-install-os--3-pre-configure-the-board)。也可以连接串口控制台，在首次启动时设置密码。

### 1. 连接板卡 {#getting-started-first-boot--1-connect-the-board}

插卡和连接配件时，请保持 USB-C 电源断开。

1. 将写有系统镜像的 microSD 卡插入 Mo62A。
2. 选择以下一种访问方式，准备对应设备即可，无需备齐三套。

| 访问方式 | 需要连接的设备 |
| --- | --- |
| 以太网 / SSH | 将 Mo62A 接到与计算机处于同一网络的路由器或交换机上。最简单的方式是使用支持 DHCP 的网络。如果已经在 `sysconfig.txt` 中配置了 Wi-Fi，也可以使用该无线网络，请在上电前接好兼容的 Wi-Fi 天线。 |
| 本地桌面 | 连接 micro HDMI 转 HDMI 线、HDMI 显示器或电视，以及 USB 键盘和鼠标。将显示设备切换到相应的 HDMI 输入源。 |
| 串口控制台 | 使用兼容的 USB 转 UART 适配器连接板卡的调试 UART 和计算机。接线方法见[串口控制台](https://developer.inhand.com/docs/mo-62a/low-level-development/serial-console/)。 |

动画展示了三种访问方式的接线过程。按所选方式连接配件，最后接入 USB-C 电源。

[![Mo62A 连接顺序，依次为 microSD 卡、Micro HDMI、调试 UART、以太网、USB 键盘、USB 鼠标，最后接入 USB-C 电源](images/mo62a-quick-5d3db84e244846ee.gif)](images/mo62a-quick-827c7c9487263b1c.png)

首次启动无需摄像头和其他可选外设。供电和配件要求见[准备工作](#getting-started-preparation)。

### 2. 上电并等待 {#getting-started-first-boot--2-power-on-and-wait}

最后接通 USB-C 电源，启动板卡。

首次启动时，系统先设置账号，然后才启动网络。

- 如果 `sysconfig.txt` 包含 `user_password`，板卡会设置该密码，生成本机 SSH 主机密钥并自动重启。
- 否则，串口控制台会依次显示 `Set password for USERNAME (12+ characters and 3 character classes).`、`New password:` 和 `Confirm password:`。请将密码输入两次，输入时屏幕不会显示任何字符。系统会反复提示，直到密码通过检查，随后板卡重启。此步骤无法通过 SSH 或 HDMI 显示屏完成。

设置账号期间，串口控制台还会显示板卡新生成的 ED25519 SSH 主机密钥的指纹。每块板卡都会生成自己的主机密钥，因此指纹各不相同。

重启后，固件开始初始化，安装随附的软件包，扩展根文件系统以利用 microSD 卡上的可用空间，并在存在 `sysconfig.txt` 时处理该文件。这一次启动可能比以后耗时更长。

请等待状态指示灯由红色常亮转为绿色闪烁。此时首次启动的初始化流程已结束，系统进入正常运行状态。绿灯闪烁频率随 CPU 活动情况变化。

!!! note "注意"
    初始化期间请保持供电，不要取出 microSD 卡，也不要重启板卡。状态指示灯开始闪绿光前，屏幕可能已经显示画面或登录提示。

待绿灯开始闪烁后，请按下面所选的方式登录。

### 3. 登录 {#getting-started-first-boot--3-log-in}

请使用 `sysconfig.txt` 中的用户名（如果没有修改，则为 `debian`）以及首次启动时设置的密码。上一页的用户名 `alice` 仅供示例，可以使用其他账号名。

请选择以下三种方式之一。三者访问的都是同一个系统，无需逐一登录。点击截图可查看原图。

!!! note "登录失败"
    如果 15 分钟内输错 5 次密码，该账号的密码登录功能会锁定 10 分钟，SSH 密钥登录仍可使用。密码规则和管理员解锁账号的方法见[用户与安全设置](https://developer.inhand.com/docs/mo-62a/mo-os/users-and-security/#password-rules-and-lockout)。

#### SSH {#getting-started-first-boot--ssh}

如果暂时无法通过 SSH 连接，请多等一会儿，让网络连接就绪，并确认板卡和计算机连接到同一个网络。

系统镜像支持 mDNS 发现，同一局域网中的计算机可通过 `BOARD_HOSTNAME.local` 找到板卡。请用在 `sysconfig.txt` 中设置的主机名替换 `BOARD_HOSTNAME`。

在计算机上打开终端，例如 Windows 上的 PowerShell，或 macOS、Linux 上的终端，使用配置好的用户名进行连接。

```bash
ssh YOUR_USERNAME@BOARD_HOSTNAME.local
```

计算机和网络都必须支持 mDNS 才能解析此名称。能否省略主机名后的 `.local` 取决于网络的名称解析设置。

如果名称无法解析，请改用板卡的 IP 地址。可以在路由器的 DHCP 客户端列表中查找，也可以在本地桌面终端或串口控制台运行 `hostname` 和 `ip -br address`，查看板卡当前的名称和地址。如果已在 `sysconfig.txt` 中配置静态地址，请使用该地址。

```bash
ssh YOUR_USERNAME@BOARD_IP_ADDRESS
```

将 `YOUR_USERNAME` 和 `BOARD_IP_ADDRESS` 替换为实际的登录名和板卡地址。按提示输入账号密码，输入时不会显示密码字符。如果配置了 SSH 公钥，请使用计算机上配套的私钥。

首次连接时，SSH 会要求确认主机密钥。接受前，请核实该地址和指纹确实属于你的板卡。如果首次启动时已连接串口控制台，请核对控制台显示的 ED25519 指纹。

验证通过后，终端会出现 shell 提示符。此处输入的命令在 Mo62A 上运行。可以执行以下命令确认终端并查看正在运行的软件。

```bash
tty
uname -r
cat /etc/os-release
```

下方终端输出展示了一次 SSH 登录。为隐藏账号和网络详情，示例将 shell 提示符简写为 `$`。实际软件版本可能不同。

[![已登录 Mo62A 的 SSH 终端显示伪终端、内核版本和 Debian 发行信息](images/mo62a-quick-f002c2ea1b838401.png)](images/mo62a-quick-f002c2ea1b838401.png)

连接失败时，请根据提示信息排查。

| 提示信息 | 检查内容 |
| --- | --- |
| Could not resolve hostname（无法解析主机名） | 尝试使用板卡 IP 地址，并在桌面或串口控制台核对当前主机名。 |
| Connection timed out 或 No route to host（连接超时或没有到主机的路由） | 检查以太网链路、地址以及计算机与板卡之间的网络连接。 |
| Connection refused（连接被拒绝） | 确认地址属于你的板卡，然后在桌面或串口控制台检查 `systemctl status ssh`。 |
| Permission denied（权限被拒绝） | 核对设置的用户名和密码，或检查计算机使用的 SSH 密钥。输错 5 次密码后，密码登录会锁定 10 分钟。 |

操作结束后，输入 `exit` 返回计算机的终端。此操作会结束 SSH 会话，Mo62A 将继续运行。

以太网直连方法和主机名发现的更多说明见[网络](https://developer.inhand.com/docs/mo-62a/mo-os/network/)。

#### 本地桌面 {#getting-started-first-boot--local-desktop}

连接显示器、键盘和鼠标后，将显示器切换到 HDMI 输入，等待图形登录界面出现。如果镜像已设置自动登录，请直接从桌面开始。

在第一个输入框填入配置好的用户名，在密码框填入密码，然后选择 **Log In（登录）**。验证失败时，请检查键盘布局和 Caps Lock 的状态。

[![Mo62A 的 HDMI 登录界面，含空白的用户名和密码框以及 Log In 按钮](images/mo62a-quick-0b9e19c6b283fe37.png)](images/mo62a-quick-0b9e19c6b283fe37.png)

登录后会出现 XFCE 桌面。打开 **Applications → Terminal Emulator（应用程序 → 终端模拟器）**，也可以点击底部面板上的终端图标。与 SSH 会话一样，在这里也可以运行 `tty`、`uname -r` 和 `cat /etc/os-release`。

[![通过 HDMI 显示的 Mo62A XFCE 桌面，本地终端显示当前内核和 Debian 发行信息](images/mo62a-quick-8dcb6eb25ff79a74.png)](images/mo62a-quick-8dcb6eb25ff79a74.png)

如果屏幕始终没有画面，请检查所选 HDMI 输入源和线缆连接。

#### 串口控制台 {#getting-started-first-boot--serial-console}

将调试 UART 适配器连接到计算机。此方式无需以太网连接或 HDMI 显示屏。接线方法和适配器要求见[串口控制台](https://developer.inhand.com/docs/mo-62a/low-level-development/serial-console/)。

查找系统为适配器分配的端口。在 Linux 上检查 `/dev/serial/by-id/` 或 `/dev/ttyUSB*`，在 Windows 上查看 **设备管理器 → 端口（COM 和 LPT）**。在串口终端打开该端口，参数设为 **波特率 115200、8 个数据位、无校验、1 个停止位，关闭流控**。硬件流控（RTS/CTS）和软件流控（XON/XOFF）均需关闭。

以下示例适用于安装了 `minicom` 的 Linux 计算机。

```bash
minicom -D /dev/ttyUSB0 -b 115200 -8
```

请将 `/dev/ttyUSB0` 替换为适配器的实际设备路径。在 minicom 中先按 **Ctrl+A**，再按 **O**，打开 **Serial port setup（串口设置）**，确认 **Hardware Flow Control（硬件流控）** 和 **Software Flow Control（软件流控）** 均为 **No（否）** 后返回终端。

首次启动时，如果 `user_password` 未在 `sysconfig.txt` 中配置，此处会出现[上电并等待](#getting-started-first-boot--2-power-on-and-wait)中所述的密码提示，取代 `login:`。如果板卡已启动但终端仍为空白，请按 **Enter（回车键）**。出现 `login:` 时输入配置好的用户名，出现 `Password:` 时输入密码。输入时不会显示密码字符。出现 shell 提示符后，运行 `tty` 确认板端控制台。本镜像使用 `/dev/ttyS2`。

[![调试 UART 实际会话，使用 ttyUSB0，波特率 115200、8N1、无流控，板端显示 ttyS2](images/mo62a-quick-2e98bca57b8eb44c.png)](images/mo62a-quick-2e98bca57b8eb44c.png)

乱码通常表示串口参数不正确。如果没有响应，请检查所选端口、流控和接线，关闭正在使用同一串口的其他应用程序。在 Linux 中，如果提示权限错误，需要为账号授予适配器设备的访问权限，通常可通过加入 `dialout` 组实现。

使用完毕后，输入 `exit` 从板卡注销。在 minicom 中先按 **Ctrl+A**，再按 **X**，确认关闭终端并释放端口。

### 4. 检查配置 {#getting-started-first-boot--4-check-your-setup}

通过 SSH、桌面终端或串口控制台在 Mo62A 上执行以下命令。

```bash
whoami
hostname
ip -br address
df -h /
```

根据结果逐项检查配置。

| 命令 | 核对事项 |
| --- | --- |
| `whoami` | 登录账号与预期配置的用户名一致。 |
| `hostname` | 当前主机名与 `sysconfig.txt` 的设置一致。 |
| `ip -br address` | 正在使用的接口拥有适合当前网络的地址。`169.254.x.x` 地址是链路本地地址，并非路由器分配的地址。 |
| `df -h /` | 根文件系统有可用空间，容量与首次启动时扩展后的根分区相符。 |

如需将根文件系统与存储卡分区布局进行比较，请再执行以下命令。

```bash
lsblk -o NAME,SIZE,TYPE,MOUNTPOINTS
```

[![Mo62A 存储检查结果，显示 29.7G 的 microSD 卡、BOOT 分区、交换分区及扩展后的根文件系统](images/mo62a-quick-32e16aefad352e58.png)](images/mo62a-quick-32e16aefad352e58.png)

本例使用标称容量为 32 GB 的 microSD 卡。系统显示存储卡容量约为 `29.7G`，而 `df -h /` 显示根文件系统容量约为 `25G`。两者的差额来自 BOOT 分区、交换分区及文件系统自身的开销。实际容量取决于卡片和镜像布局。请将根文件系统容量与所在分区进行比较，不要与压缩下载文件大小或整张卡的标称容量比较。

固件处理完 `sysconfig.txt` 后会将其从 BOOT 分区删除。文件消失或绿灯闪烁都不能证明每一步配置均已成功，请按上文检查结果。如果初始化没有完成或某项设置没有生效，请在板卡上检查 `/var/log/mo-62a-firstboot-install.log` 和 `/var/log/mo-62a-auto-config.log`。

以太网设置、Wi-Fi 配置和蓝牙 / BLE 的使用方法见[网络](https://developer.inhand.com/docs/mo-62a/mo-os/network/)。该页介绍共用天线接口 CON1 的连接、命令行及桌面配置方法和连接检查。

下一步，[运行第一个 NPU 演示](#getting-started-first-npu-demo)。

## 运行第一个 NPU 演示 {#getting-started-first-npu-demo}

使用预装的 `edgeai-demo` 启动器运行实时目标检测。IMX219 摄像头提供视频流，编译好的 YOLOX 模型检测常见物体，HDMI 屏幕显示带标注的图像和性能图表。运行本演示无需训练模型，也无需安装 AI 开发环境。

没有摄像头时也可[运行随附的示例视频](#getting-started-first-npu-demo--run-the-sample-video-no-camera-required)。两种方式都**在 Mo62A 上**运行推理。本页的结果截图和录像使用视频文件作为输入，摄像头接线和菜单操作另行说明。

Mo62A 使用 TI 的深度学习加速器 **带矩阵乘法加速器（MMA）的 C7x DSP**。TIDL 在这套硬件上执行受支持的模型运算。Python 和 C/C++ 是两种应用后端，选择 Python 并不意味着推理只在 CPU 上运行。

本页介绍如何连接摄像头并运行第一个 AI 演示。Bayer/NV12 格式、媒体拓扑、ISP 调优文件以及不含推理的摄像头采集与 JPEG 编码开发见[摄像头与视频](https://developer.inhand.com/docs/mo-62a/application-development/camera-and-video/)。软件栈和模型开发见[AI 开发](https://developer.inhand.com/docs/mo-62a/application-development/ai/)。

| 起点 | 操作路径 |
| --- | --- |
| 已连接 IMX219，准备演示实时画面 | 从[连接摄像头](#getting-started-first-npu-demo--1-connect-the-imx219-camera)开始，再初始化并选择模型。 |
| 没有摄像头，或希望重复演示相同场景 | 直接前往[设置示例视频](#getting-started-first-npu-demo--run-the-sample-video-no-camera-required)。 |
| 想先查看结果 | 打开[场景录像](#getting-started-first-npu-demo--actual-video-file-demonstration)，然后查看下方的 C/C++ 和 Python 对比。 |

### 开始前的准备 {#getting-started-first-npu-demo--before-you-start}

完成[首次启动](#getting-started-first-boot)后，请准备好以下条件。

- Mo62A 系统中已安装 `edgeai-demo`、兼容的 TIDL 运行时和 `/opt/model_zoo/`。本教程使用 V1.1.0 开发环境，不能仅凭版本号判定软件和视频解码器修复是否相同。
- 实时采集需要受支持的 IMX219 CSI 摄像头及与两端连接器兼容的排线。使用示例视频则不需要这些设备。
- 已接到板卡并通电的 HDMI 显示器。启动器的输出画布为 1920 × 1080。
- 用于独立控制演示的 SSH 或调试 UART 会话，不依赖 HDMI。
- 实时采集时，请准备一个光线充足、包含可识别物体（如杯子、瓶子、键盘或鼠标）的场景。取下镜头盖，保持镜头无遮挡。

当前测试板报告的版本为 TI ONNX Runtime 1.23.0、GStreamer 1.26.2 和 TI GStreamer 插件 0.7.0。固件及库文件的哈希值，以及此开发环境与原始发行镜像的区别，见[AI 软件栈实测版本对照表](https://developer.inhand.com/docs/mo-62a/resource-download/version-map/)。请勿为了运行本演示在板卡上安装 x86 编译环境。

!!! note "先保存桌面上的工作"
    演示会直接使用 HDMI 并停止 LightDM 以释放显示设备，当前图形桌面会话随之结束。请先保存打开的文件，再通过 SSH 或调试 UART 执行下方命令。演示结束时 LightDM 会重新启动，可能需要再次登录桌面。

### 1. 连接 IMX219 摄像头 {#getting-started-first-npu-demo--1-connect-the-imx219-camera}

如果板卡正在运行，请先使用 `sudo poweroff` 关机，等待关机完成后断开 USB-C 电源。板卡通电时请勿插拔 CSI 排线。

1. 在音频插孔和以太网口旁找到 **CSI** 连接器。轻轻抬起锁扣，切勿将连接器本体从板上拉起。
2. 将排线对正插入连接器。图示连接器要求裸露触点朝向板面。请分别核对所用排线两端的朝向，不能单凭背衬颜色判断触点面。
3. 均匀压下锁扣。排线在插座处应保持平直，不应轻易脱出。也请检查摄像头一端的连接器。
4. 将镜头对准测试物体。布线时避免排线出现死折或承受拉力，然后重新连接 HDMI 和电源。

动画仅展示摄像头的连接方式，省略了其他线缆。为便于观察，动画将排线拉直。实际布线时请在相邻连接器上方留出空间。

[![固定 Mo62A 板卡，打开 CSI 锁扣，插入 IMX219 排线并合上锁扣](images/mo62a-quick-3141305f7743aaed.gif)](images/mo62a-quick-a3e53ba5194a5b31.png)

### 2. 初始化并检查摄像头 {#getting-started-first-npu-demo--2-initialize-and-check-the-camera}

板卡启动后，通过 SSH 或调试 UART 登录并执行以下命令。

```bash
sudo init-imx219
```

该命令会配置 IMX219 媒体管线，创建稳定的摄像头设备链接，并写入启动器当前要使用的摄像头配置。每次开机后首次运行 CSI 演示前请执行此命令，仅接上排线不会完成初始化。

[![IMX219 实际初始化过程，检测传感器，配置 1920 × 1080 RGGB 采集并创建稳定的设备链接](images/mo62a-quick-136f5a374d999427.png)](images/mo62a-quick-136f5a374d999427.png)

检查启动器将使用的配置。

```bash
edgeai-demo status
```

对于这款摄像头，请查看是否有 `CAMERA_ID=imx219`、`VIDEO=/dev/video-imx219-cam0` 和 `SUBDEV=/dev/v4l-imx219-subdev0`。链接指向的设备节点编号可能因镜像而异。状态命令只报告配置和检测到的设备，需通过第 4 步的实时画面确认显示器收到有效的摄像头图像。

[![edgeai-demo 状态信息显示 IMX219 CSI 已初始化，未连接 USB 摄像头](images/mo62a-quick-2116c17582258da5.png)](images/mo62a-quick-2116c17582258da5.png)

不同镜像版本中显示的摄像头名称可能不同。请核对 `CAMERA_ID=imx219`、设备别名和采集格式，不要只看描述性名称。

### 3. 选择摄像头、模型和后端 {#getting-started-first-npu-demo--3-choose-a-camera-model-and-backend}

启动交互式启动器。

```bash
edgeai-demo
```

**选择摄像头。** 输入 `1` 选择 **CSI (IMX219)**，或按回车接受默认选项。如果提示 CSI 摄像头尚未初始化，请按 Ctrl+C 取消，然后完成第 2 步。

[![edgeai-demo 摄像头菜单提供 CSI IMX219 和 USB 两个选项，默认选择 CSI](images/mo62a-quick-f87ada89d7974cb5.png)](images/mo62a-quick-f87ada89d7974cb5.png)

**选择模型。** 首次演示建议选择 `ONR-OD-8220-yolox-s-lite-mmdet-coco-640x640`，即本教程使用的 COCO 通用目标检测器。请选 `coco` 变体，避免选成名称相近的 `widerface` 模型。下图中它的编号是 `3`。已安装的模型集合发生变化时，编号也可能改变，输入编号前请先核对名称。未选模型就按回车会退出启动器。

[![实际安装的模型按检测、分割、分类和姿态分组，YOLOX-S-Lite（8220）位于序号 3](images/mo62a-quick-6aca1291fa0af8dc.png)](images/mo62a-quick-6aca1291fa0af8dc.png)

**选择后端。** 按主演示流程请输入 `2` 选择 **C/C++**，也可输入 `1` 或按回车选择 **Python**。两者都使用模型的 TIDL 编译产物进行加速，但应用管线和后处理的实现方式不同，整体帧率可能不同。

[![在 edgeai-demo 中选择 YOLOX-S-Lite（8220）后，可选 Python 或 C/C++ 后端](images/mo62a-quick-dd1e470a7b9c440a.png)](images/mo62a-quick-dd1e470a7b9c440a.png)

如果 `sudo` 要求输入板卡登录密码，请按提示完成身份验证。启动器会显示所选摄像头、模型和后端，停止桌面，复位 C7x，重新初始化 CSI 摄像头，然后开始推理。请等待几秒钟完成切换，不要同时启动第二个演示。

#### 直接运行相同配置 {#getting-started-first-npu-demo--run-the-same-selection-directly}

初始化后，可用以下命令跳过菜单直接选择同一模型。

```bash
edgeai-demo run ONR-OD-8220-yolox-s-lite-mmdet-coco-640x640 \
  --camera csi --backend cpp
```

将 `cpp` 换成 `python` 即可使用 Python 后端。编写需要重复执行的操作步骤时，请使用模型全名，不要依赖模型编号。

如需查看已安装的选项而不启动推理，请执行以下命令。

```bash
edgeai-demo list
```

### 运行示例视频（无需摄像头） {#getting-started-first-npu-demo--run-the-sample-video-no-camera-required}

没有摄像头或希望重复测试同一场景时，可使用此方式。跳过第 1 至 3 步，无需连接 CSI，也无需执行 `init-imx219`。请保持 HDMI 连接，通过 SSH 或 UART 控制板卡。

当前 `edgeai-demo` 菜单支持 CSI 和 USB 摄像头。要使用文件输入，下方辅助脚本会按视频配置启动**相同的预装 EdgeAI Python 或 C/C++ 应用**。它使用**H.264 硬件解码**（`v4l2h264dec`），并通过**TIDL 加速**运行 YOLOX-S-Lite（8220）。VPU 负责解码，C7x DSP 和 MMA 负责推理。文件配置设置了 `drop: False`，因此当解码速度较快时，解码器会等待推理管线，避免多解码再丢弃不需要的帧。

!!! note "视频演示对镜像的要求"
    硬件解码示例已在一台测试设备上验证。该设备包含 Mo62A 源码树中针对 AM62A VPU 轮询和 GStreamer V4L2 格式的修复。这些更改尚未在新发布的镜像中验证。旧镜像即使包含演示和模型，也可能缺少上述修复。请使用包含这些修复的构建版本运行视频演示。上面的 CSI 操作无需 H.264 解码。

**1. 在 Mo62A 上**创建工作目录。

```bash
mkdir -p /tmp/mo-npu-video
```

**2. 在计算机上**将以下三个文件下载到同一目录。

- [traffic-sample.mp4](https://developer.inhand.com/docs/downloads/npu-demo/traffic-sample.mp4)，一段时长 20 秒、分辨率 1280 × 720 的 H.264 道路视频（约 11 MB）。
- [video-demo.yaml](https://developer.inhand.com/docs/downloads/npu-demo/video-demo.yaml)，使用 YOLOX-S-Lite（8220），检测阈值为 0.4，循环播放视频并通过 HDMI 输出。
- [run-video-demo.sh](https://developer.inhand.com/docs/downloads/npu-demo/run-video-demo.sh)，检查输入、停止桌面、运行推理，并在停止时恢复桌面服务。

在下载目录中将文件复制到板卡。请换成自己的用户名和地址。

```bash
scp traffic-sample.mp4 video-demo.yaml run-video-demo.sh \
  YOUR_USERNAME@BOARD_IP_ADDRESS:/tmp/mo-npu-video/
```

**3. 在板卡的 SSH 或 UART 会话中**启动 C/C++ 后端。

```bash
sudo bash /tmp/mo-npu-video/run-video-demo.sh cpp
```

道路场景会在板卡的 HDMI 显示器上循环播放。当车辆进入或离开画面时，观察车辆检测框和标签。请按**当前终端中的 Ctrl+C**，等待出现完成提示后再尝试 Python。

```bash
sudo bash /tmp/mo-npu-video/run-video-demo.sh python
```

两个后端均已在 Mo62A 上使用该视频和 YOLOX-S-Lite（8220）测试。`/tmp` 是临时目录，如果重启后文件被删除，请重新复制。要返回摄像头演示，请先停止本次运行，再执行第 2 至 3 步。

输入片段截自 [Queen Victoria Street (Fremantle Traffic Bridge) south](https://commons.wikimedia.org/wiki/File:Queen_Victoria_Street_%28Fremantle_Traffic_Bridge%29_south.ogv)，作者为 **Evad37**，按 [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) 许可发布。所附片段取自第 5 至 25 秒，已转换为 30 fps 的 H.264 无声视频。检测框由板卡上的模型生成。

### 4. 观察并理解结果 {#getting-started-first-npu-demo--4-watch-and-understand-the-results}

请查看连接到**板卡的 HDMI 接口**的显示器。SSH 终端用于控制进程，不接收视频流。

在 YOLOX 目标检测示例中，将可识别的物体移入画面。实时画面应持续更新，模型检测到物体时会显示检测框和类别标签。此模型识别 COCO 类别，无法识别任意商品或场景中的每个物体。没有检测框并不一定代表加速器故障，请检查光线、距离、取景和模型支持的类别。

#### 视频文件实测演示 {#getting-started-first-npu-demo--actual-video-file-demonstration}

请在下方选择场景或后端。每段录像均录自**Mo62A 实际的 HDMI 输出**，包含模型生成的检测框和性能叠加信息。其他场景展示了行人、物体相互遮挡和动物姿态变化时的检测效果。演示仅进行目标检测，不涉及人员身份识别、跟踪或计数。

这些录像约 12 秒，无声，采样率约 8 fps。板卡先缓存帧，录制结束后再传输。采样仍会增加 CPU 负担，因此录制期间的视频帧率和叠加读数**不能用于**下方的受控对比。不同次运行的录像在相同播放时间可能显示不同的输入帧。

- **道路 / C++** · [下载 C++ 道路录像](https://developer.inhand.com/docs/img/getting-started/mo62a-npu-video-result.mp4)
- **道路 / Python** · [下载 Python 道路录像](https://developer.inhand.com/docs/img/getting-started/mo62a-npu-road-python.mp4)
- **行人 / C++** · [下载行人录像](https://developer.inhand.com/docs/img/getting-started/mo62a-npu-people-cpp.mp4)
- **宠物 / C++** · [下载宠物录像](https://developer.inhand.com/docs/img/getting-started/mo62a-npu-pet-cpp.mp4)

[![Mo62A 使用 C++ 后端检测道路交通目标](images/mo62a-quick-769d4f8b1cdbb0e6.png)](https://developer.inhand.com/docs/img/getting-started/mo62a-npu-video-result.mp4)

#### 在板卡上试用其他场景 {#getting-started-first-npu-demo--try-the-other-scenes-on-your-board}

三种输入均使用 YOLOX-S-Lite COCO 8220、0.4 阈值、H.264 硬件解码、`drop: False` 和相同的 HDMI 布局。请将视频和配套配置下载到计算机。

| 场景 | 输入视频 | 配置 | 观察重点 |
| --- | --- | --- | --- |
| 道路交通 | [20 秒 MP4](https://developer.inhand.com/docs/downloads/npu-demo/traffic-sample.mp4) | [video-demo.yaml](https://developer.inhand.com/docs/downloads/npu-demo/video-demo.yaml) | 不同距离及不同遮挡程度下的车辆。 |
| 行人 | [12 秒 MP4](https://developer.inhand.com/docs/downloads/npu-demo/people-sample.mp4) | [people-demo.yaml](https://developer.inhand.com/docs/downloads/npu-demo/people-demo.yaml) | 相互经过、部分遮挡的行人。 |
| 宠物 | [20 秒 MP4](https://developer.inhand.com/docs/downloads/npu-demo/pet-sample.mp4) | [pet-demo.yaml](https://developer.inhand.com/docs/downloads/npu-demo/pet-demo.yaml) | 一只在室内移动并改变姿态的猫。 |

将选定的视频和配置复制到板卡工作目录，与上节的辅助脚本放在一起。例如，在计算机上执行以下命令。

```bash
scp people-sample.mp4 people-demo.yaml \
  YOUR_USERNAME@BOARD_IP_ADDRESS:/tmp/mo-npu-video/
```

然后在板卡的 SSH 或 UART 会话中运行以下命令。

```bash
sudo bash /tmp/mo-npu-video/run-video-demo.sh cpp /tmp/mo-npu-video/people-demo.yaml
```

宠物场景请改为复制 `pet-sample.mp4` 和 `pet-demo.yaml`，然后传入 `/tmp/mo-npu-video/pet-demo.yaml`。请按 Ctrl+C 停止当前任务，等待清理完毕再开始下一次运行。辅助脚本也接受 `python`，上面的其他场景录像使用 C/C++。

**视频来源。** 行人片段取自 [Sabana Grande Caracas](https://commons.wikimedia.org/wiki/File:Sabana_Grande_Caracas._People_walking_on_the_Boulevard_of_Sabana_Grande,_famous_in_Caracas,_Venezuela.webm) 的前 12 秒，作者为 **Vicente Quintero (QuinteroP)**，许可为 [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/)。宠物片段取自 [Cat playing in Taiwan](https://commons.wikimedia.org/wiki/File:Cat_playing_in_Taiwan.webm) 的第 25 至 45 秒，作者为 **MiNe**，许可为 [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/)。两段输入均已转换为 1280 × 720、30 fps 的 H.264 无声视频。结果录像叠加了板卡实际检测结果及性能信息。署名及修改详情另见 [SOURCE.txt](https://developer.inhand.com/docs/downloads/npu-demo/SOURCE.txt)。

#### C/C++ 与 Python 对比，使用相同模型和视频 {#getting-started-first-npu-demo--cc-and-python-same-model-same-video}

两种后端都通过 TIDL 调用 C7x DSP 和 MMA。C/C++ 可减少应用和管线的开销，但切换应用语言不会提高加速器的硬件算力。本例测得的优势是**端到端吞吐量更高**。

对同一段 20 秒的道路视频使用 8220 模型，每个后端各运行三次，结果如下。

| 指标 | C/C++ | Python |
| --- | --- | --- |
| 管线每秒完成的平均帧数 | **21.7 FPS** | **17.9 FPS** |
| 三次运行的 FPS 范围 | 21.67–21.73 | 17.82–17.90 |
| 整机 CPU 忙碌率，取四核平均值 | 31.4% | 31.2% |
| 应用端 `dl-inference` 调用的平均耗时 | 41.5 ms | 41.5 ms |

在 CPU 负载相近的情况下，C/C++ 大约**每秒多处理 21.5% 的帧**。两者推理调用耗时几乎一样。结果与推理前后调度、数据处理和后处理的差别相符，但本测试未单独验证 Python 解释器是否为唯一原因。调用计时包含运行时的调用开销，不能视为单独测得的 NPU 内核执行时间。

**测量条件和对比方法**

- 使用一台包含上述硬件解码修复的 Mo62A 测试设备。两个后端使用完全相同的视频数据和模型编译产物。
- 输入为 1280 × 720、30 fps，模型输入为 640 × 640，阈值为 0.4，采用 `drop: False`，HDMI 输出为 1920 × 1080，叠加相同的性能信息。
- 每次运行先预热，舍弃前 600 条已完成帧的报告，再测量接下来的 600 帧。每个后端运行三次，顺序为 C++、Python、Python、C++、C++、Python。
- FPS 和 CPU 负载均按远端单调时钟的同一测量区间计算。CPU 忙碌率来自 `/proc/stat`，按全部四个内核归一化。测量起止时 CPU 频率均为 1.4 GHz，记录的 SoC 传感器温度约为 76 至 85 °C。以上为观测条件，不能保证温度表现始终相同。
- 两个预装应用均启用了已有的 `-n -v` 帧报告和推理报告。测量期间不录屏，也不传输输入文件。通过 SSH 收集报告会增加少量开销。结果经过四舍五入，不代表单独的模型基准性能。
- 如需在自己的环境中对比，请使用**相同配置**，分别以 `cpp` 和 `python` 各运行一次。两次之间停止程序，留足预热时间，再交替重复运行。保持解码器、模型、场景、分辨率和阈值不变，将吞吐量和 CPU 负载与模型调用耗时分开比较。

[六次运行的测量数据](https://developer.inhand.com/docs/downloads/npu-demo/backend-comparison.json)包含输入校验值、配置、各次结果、温度和计时方法。这些测量只适用于本次板卡、模型和场景，其他工作负载的结果可能不同。

#### 查看原始分辨率的结果 {#getting-started-first-npu-demo--inspect-the-full-resolution-results}

原始分辨率的 C/C++ 截图显示所选的 8220 模型、实际车辆检测结果和加速器活动。录制前，本次运行显示的读数约为 **22 FPS**、**30% MPU** 和 **86% C7x**。这些只是一次测试的读数，不构成性能保证。

[![Mo62A 的 C/C++ HDMI 实际输出，使用 YOLOX-S-Lite 8220 处理硬件解码的道路视频，显示车辆检测框和性能图](images/mo62a-quick-769d4f8b1cdbb0e6.png)](images/mo62a-quick-769d4f8b1cdbb0e6.png)

Python 后端也在加速器上运行相同模型并处理同一视频。由于应用调度和后处理不同，整体吞吐量和利用率可能不同。该截图来自另一次运行中的不同时刻，不能用于逐帧比较精度。类别标签是预测结果，可能有误。

[![Mo62A 的 Python HDMI 实际输出，使用 YOLOX-S-Lite 8220 和 H.264 硬件解码检测车辆](images/mo62a-quick-c2226cc4fd26db18.png)](images/mo62a-quick-c2226cc4fd26db18.png)

使用实时 CSI 摄像头时，场景会变为镜头采集的画面。这些视频文件的测试结果展示了推理和显示流程，不能验证摄像头的曝光或图像质量。

| 屏幕项目 | 含义 |
| --- | --- |
| 模型名称 | 本次运行所选的已编译模型。 |
| 检测框和标签 | 检测器预测的物体位置和类别，预测可能出错。 |
| FPS | 性能叠加层测得的输出管线吞吐量，不代表模型本身的推理速度，也不保证摄像头能达到该帧率。 |
| TEMP | 性能叠加层报告的 SoC 温度。 |
| `mpu` | CPU 处理负载。应用逻辑、缓冲区复制和后处理仍需使用 CPU，软件视频解码还会增加负载。 |
| `c7x_1` | 执行 TIDL 推理的加速器的活动情况。 |
| `VISS`, `MSC0`, `MSC1` | VPAC 管线的图像处理和缩放活动。使用原始 CSI 摄像头时会用到 VISS，因此视频文件的截图中没有这一项。 |
| `DDR R`, `DDR W`, `DDR T` | 内存读取、写入和总带宽。 |

#### 确认硬件加速 {#getting-started-first-npu-demo--confirm-hardware-acceleration}

启动时，ONNX 模型会显示分配给 TIDL 的运算数量。在实测的 YOLOX-S-Lite（8220）运行中，两个后端均报告以下内容。

```text
Final number of subgraphs created are : 1, - Offloaded Nodes - 329, Total Nodes - 329
```

这表示该次运行中，全部 329 个模型节点都分配给了 TIDL 执行提供程序，但并不意味着从摄像头到显示屏的整个应用都在 C7x 上运行。检查时应结合启动报告、持续更新的视频画面和 `c7x_1` 活动综合判断。不同模型卸载到加速器的节点数可能不同。

#### 为什么文件输入和 CSI 输入的 CPU 负载可能不同 {#getting-started-first-npu-demo--why-file-input-and-csi-input-can-have-different-cpu-loads}

IMX219 向 CSI 接收器提供原始 Bayer 帧，TI 的 ISP 和缩放器承担大部分图像预处理。H.264 文件则需先解码。使用 `avdec_h264` 时由 CPU 解码，使用 `v4l2h264dec` 时由 VPU 解码。两种方式都仍需 CPU 处理应用任务，本例中的文件硬件解码流程还需将图像复制到兼容 TI 的缓冲区。

因此，仅凭 `mpu` 读数较高，不能判定推理已回退到 CPU。请检查解码器、TIDL 卸载报告和 `c7x_1` 活动。要重复演示同一视频文件，可使用 `drop: False` 避免处理多余的解码帧。实时摄像头则可丢弃旧帧以降低延迟。对比时请使用相同模型和后端，测量期间不要录屏或传输大文件。小模型可能很快完成推理，即使已加速，C7x 的活动量也可能较低。

帧率取决于摄像头、模型、后端、图像处理、显示和散热条件。单张演示截图不能代替基准测试，也不构成性能保证。

### 5. 停止演示或试用其他模型 {#getting-started-first-npu-demo--5-stop-or-try-another-model}

请按**启动演示的 SSH 或 UART 终端中的 Ctrl+C**。等待清理完成并出现 shell 提示符后，再启动下一次运行。启动器会复位 C7x 并重启 LightDM，HDMI 显示器将返回登录界面或桌面。

再次运行 `edgeai-demo` 可选择其他已安装的模型。不同任务显示的结果各不相同。

| 任务 | 预期结果 |
| --- | --- |
| 目标检测 | 在受支持的物体周围显示检测框和标签。 |
| 分类 | 预测整幅图像的类别，不给出物体位置。 |
| 语义分割 | 按预测类别为图像中的区域着色。 |
| 姿态估计 | 当画面中有人时，显示检测到的人体关键点或骨架。 |

摄像头教程使用 IMX219 和 YOLOX-S-Lite（8220），检测结果录像使用随附的视频文件。其他模型是否可用及运行表现取决于镜像和模型编译产物，详见[预编译模型](https://developer.inhand.com/docs/mo-62a/application-development/ai/model-hub/)和[已知问题](https://developer.inhand.com/docs/mo-62a/application-development/ai/known-issues/)。

#### 改用 USB 摄像头 {#getting-started-first-npu-demo--use-a-usb-camera-instead}

可以用兼容的 UVC 摄像头替代 IMX219，无需执行 `init-imx219`。连接后先检查 `edgeai-demo status`，然后在摄像头菜单中选择 **USB**，或在直接运行的命令中使用 `--camera usb`。启动器会选择采集节点，优先使用 MJPEG，不可用时改用 YUYV。不同摄像头支持的格式和分辨率各异。上面的截图和说明均以 IMX219 为例。

### 故障排查 {#getting-started-first-npu-demo--troubleshooting}

| 现象 | 检查内容 |
| --- | --- |
| 找不到 `edgeai-demo` | 确认启动的是已安装演示程序和模型库的 Mo62A 镜像。 |
| `No IMX219 found` | 先断电，再检查排线两端和锁扣。确认镜像启用了 IMX219 设备树叠加层。 |
| CSI 摄像头未初始化 | 开始推理前，先运行 `sudo init-imx219`，再运行 `edgeai-demo status`。 |
| 画面全黑或过暗 | 取下镜头盖并检查光线。更改推理设置前，先通过已验证的[JPEG 采集](https://developer.inhand.com/docs/mo-62a/application-development/camera-and-video/#capture-jpeg-frames)区分摄像头问题和模型问题。 |
| SSH 窗口没有画面 | 视频输出到板卡连接的 HDMI 显示器。请检查线缆、显示器输入源和显示连接。 |
| 桌面终端消失 | 演示会停止 LightDM。请通过 SSH 或 UART 控制演示。 |
| 摄像头或显示器被占用 | 停止此前的预览或演示。不要同时运行多个使用同一摄像头或 HDMI 输出的应用。 |
| 模型缺失或加载失败 | 检查 `edgeai-demo list`，使用已安装的编译模型，查看终端报错并核对模型兼容性。 |
| 有视频画面但没有检测框 | 检查模型任务、支持的类别、光线、对焦和物体尺寸。尝试使用清晰可见的 COCO 类别物体。 |
| 按 Ctrl+C 后桌面没有恢复 | 演示停止后，通过 SSH 或 UART 运行 `sudo systemctl start lightdm`。 |

### 继续进行 AI 开发 {#getting-started-first-npu-demo--continue-with-ai-development}

- [AI 概述](https://developer.inhand.com/docs/mo-62a/application-development/ai/overview/)介绍 C7x DSP 和 MMA、TIDL，以及从摄像头采集到推理的软件栈。
- [预编译模型](https://developer.inhand.com/docs/mo-62a/application-development/ai/model-hub/)介绍已安装的模型、任务类型和兼容性参考。
- [摄像头与视频](https://developer.inhand.com/docs/mo-62a/application-development/camera-and-video/)介绍媒体拓扑、Bayer/NV12 格式、ISP 调优及已验证的不含推理的摄像头采集与 JPEG 编码流程。
- [AI 开发](https://developer.inhand.com/docs/mo-62a/application-development/ai/)专门介绍工具链设置、模型编译、推理 API 和应用开发。
- [C/C++ SDK 示例指南](https://github.com/inhandnet/Mo62A/blob/HEAD/board-support/extra-applications/edgeai-cpp/examples/DEV_GUIDE.md)提供源码示例，包括不需要摄像头的 `hello_inference` 程序。

## 后续步骤 {#getting-started-next-steps}

快速入门介绍了从准备板卡、启动 Mo OS 到运行硬件加速演示的过程。请根据项目需要选择下一项任务，无需按顺序尝试所有路径。

### 选择下一项任务 {#getting-started-next-steps--choose-your-next-task}

| 我想要…… | 从这里开始 |
| --- | --- |
| 探索更多 AI 模型 | [预编译模型](https://developer.inhand.com/docs/mo-62a/application-development/ai/model-hub/)列出已安装的模型和任务类型。返回[演示页面](#getting-started-first-npu-demo--5-stop-or-try-another-model)可选择其他模型。 |
| 开发推理应用 | 通过[AI 开发](https://developer.inhand.com/docs/mo-62a/application-development/ai/)和下方的 SDK 指南了解 C7x DSP、MMA 和 TIDL，再从板载 C/C++ 示例入手。 |
| 使用自己训练的模型 | 请按[工具链与运行时兼容性](https://developer.inhand.com/docs/mo-62a/application-development/ai/toolchain/)中的说明，在准备模型编译产物之前，先将编译工具与板端运行时匹配。 |
| 改善摄像头输入 | 参阅[摄像头与视频](https://developer.inhand.com/docs/mo-62a/application-development/camera-and-video/)。先单独检查采集和预览，排除推理过程的影响，再针对应用调整输入。 |
| 配置网络连接 | 参阅[网络](https://developer.inhand.com/docs/mo-62a/mo-os/network/)，通过终端或桌面配置以太网或 Wi-Fi，也可以试用蓝牙 / BLE 示例。 |
| 连接外部硬件 | 接线前请通过[硬件接口](https://developer.inhand.com/docs/mo-62a/hardware-development/hardware-interfaces/)核对连接器引脚、信号电压和外设模式。 |

### 从演示过渡到自己的 AI 应用 {#getting-started-next-steps--move-from-the-demo-to-your-own-ai-application}

[第一个 NPU 演示](#getting-started-first-npu-demo)介绍如何运行现有应用并理解结果。模型转换、推理 API 和应用设计见[AI 开发](https://developer.inhand.com/docs/mo-62a/application-development/ai/)。

作为开发起点，镜像中的 C/C++ SDK 在 `/usr/share/edgeai-cpp-examples/` 下提供示例和配套的 `DEV_GUIDE.md`。持续维护的[mo-examples 中的 SDK 示例指南](https://github.com/inhandnet/mo-examples/blob/master/products/mo62a/ai/edgeai-cpp/DEV_GUIDE.md)目前使用中文编写。

- `hello_inference` 加载一个编译好的模型，使用全零输入执行一次推理并打印输出。无需摄像头或显示器就能检查推理环境，但不能用于评估真实场景的精度。
- `app_edgeai` 提供从摄像头或视频输入经推理到 HDMI 输出的应用，支持 YAML 配置，可作为搭建完整管线的起点。

更换运行时或编译模型前，请先查阅[版本对照表](https://developer.inhand.com/docs/mo-62a/resource-download/version-map/)。单独的模型文件无法替代兼容的 TIDL 编译产物。请根据所选路径查阅推理 API、模型编译和基准测试指南。板载示例副本随 BSP 镜像集成，应用源码由 mo-examples 维护。

旧版源码 SDK 指南中提到 ONNX Runtime 1.15，而当前板卡的 Python 和 C/C++ 运行时均报告 1.23.0。当前运行时基准请以[推理 API](https://developer.inhand.com/docs/mo-62a/application-development/ai/inference-apis/)和实测版本对照表为准，请勿沿用旧注释中的版本。

评估改动时，请固定输入、模型和分辨率。记录后端和解码器，留足预热时间，结合 CPU 负载及加速器活动对比吞吐量。演示中的[C/C++ 与 Python 对比](#getting-started-first-npu-demo--cc-and-python-same-model-same-video)展示了一次实测结果，不保证其他工作负载也能达到相同性能。

### 保留可复现的配置 {#getting-started-next-steps--keep-a-reproducible-setup}

记录验证有效的操作系统镜像版本、板卡版本、摄像头或输入视频、模型目录及应用配置。重新安装操作系统前，请保存配置文件和应用改动。写入新镜像会擦除所选存储设备。

系统配置请继续阅读[Mo OS](https://developer.inhand.com/docs/mo-62a/mo-os/)。更新镜像请参阅[安装操作系统](#getting-started-install-os)，并在写入前阅读发行说明。

### 获取帮助或改进文档 {#getting-started-next-steps--get-help-or-improve-the-documentation}

有关产品使用的问题，请通过[联系页面](https://developer.inhand.com/contact/)提交。请提供镜像版本、相关硬件、命令或配置、预期结果，以及能够说明问题的最短报错片段。分享日志和截图前，请删除密码、Wi-Fi 凭据、个人网络详情及其他私密信息。

如果发现文档有误或缺少内容，请使用相关页面的 **Report an issue（报告问题）**，也可直接[提交文档问题](https://github.com/inhandnet/mo-docs/issues/new/choose)。请附上页面链接和观察到的现象。
