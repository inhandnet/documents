# Mo 62A 用户手册 {#mo-62a}

从首次启动到产品量产，本手册介绍 Mo 62A 的使用和开发方法。配件指南、生态合作伙伴及安全报告见[文档首页](https://developer.inhand.com/)。

- [快速入门](#getting-started) — 5 项
- [Mo OS](#mo-os) — 5 项
- [系统配置](#system-configuration) — 4 项
- [应用部署](#application-deployment) — 3 项
- [应用开发](#application-development) — 4 项
- [实时核（R5F）](#real-time-cores) — 6 项
- [硬件开发](#hardware-development) — 6 项
- [合规](#compliance) — 4 项
- [底层开发](#low-level-development) — 5 项
- [其他系统](#other-systems) — 2 项
- [配件](#accessories) — 2 项
- [常见问题](#faq) — 1 项
- [资源下载](#resource-download) — 2 项

## Mo 62A 快速入门 {#getting-started}

准备 Mo 62A，安装 Mo OS，登录系统并运行第一个 AI 演示。

- [准备工作](#getting-started-preparation) — Mo 62A 所需的电源、SD 卡、线缆和可选配件。
- [安装操作系统](#getting-started-install-os) — 将 Mo 62A 的 Debian 镜像写入 microSD 卡。
- [首次启动](#getting-started-first-boot) — 连接 Mo 62A、上电、登录并检查配置。
- [运行第一个 NPU 演示](#getting-started-first-npu-demo) — 在 Mo62A 上使用 IMX219 摄像头或示例视频进行目标检测，选择模型和推理后端，并了解 HDMI 屏幕上显示的结果。
- [后续步骤](#getting-started-next-steps) — 选择下一项 Mo62A 任务，探索 AI 模型、开发应用、配置网络或连接硬件。

### 准备工作 {#getting-started-preparation}

#### 必备物品 {#getting-started-preparation--required-items}

设置 Mo62A 前，请准备以下四样物品。

| 物品 | 说明 |
| --- | --- |
| USB-C 电源 | 推荐 5 V / 5 A。只要满足板卡的供电要求，品牌不限。 |
| 计算机 | 运行 Windows、macOS 或 Linux，用于写入 SD 卡 |
| microSD 卡 | 推荐至少 32 GB。除非所选版本有更高要求，否则 Mo62A 操作系统镜像最低需要 16 GB。请选择速度等级为 Class 10 / U1 或更高的 UHS-I 卡。 |
| microSD 读卡器 | 使用与存储卡兼容的内置卡槽或 USB 读卡器写入操作系统镜像 |

#### 连接与访问 {#getting-started-preparation--connection-and-access}

请选择一种访问方式，准备相应的设备，无需备齐三套。以太网用于网络访问，调试 UART 提供串口控制台，显示器配合键盘和鼠标可用于访问本地桌面。

| 方式 | 说明 |
| --- | --- |
| 以太网 | 准备一根网线，在计算机和 Mo62A 之间建立网络连接。网络配置完成后，可通过 SSH 等方式远程访问。 |
| 调试 UART | 准备一条与板上调试接口兼容的 USB 转 UART 适配线，并在计算机上安装串口终端。接线和设置方法见“[串口控制台](#low-level-development-serial-console)”。 |
| 本地桌面 | 一根 micro HDMI 转 HDMI 线、一台 HDMI 显示器或电视，以及 USB 键盘和鼠标 |

#### 可选配件 {#getting-started-preparation--optional-accessories}

仅在需要相应功能时准备以下配件。

| 物品 | 说明 |
| --- | --- |
| 散热风扇 | 兼容的 4 针 5 V PWM 风扇，用于加强散热 |
| RTC 备用电池 | 兼容的电池，用于在板卡断电时维持实时时钟运行 |
| 耳机或耳麦 | 3.5 mm 音频插孔支持音频输出和麦克风输入。如需同时使用两种功能，请选用兼容的带麦克风耳麦。 |
| CSI 摄像头 | 兼容的 MIPI CSI-2 摄像头（如 IMX219）及配套排线，用于摄像头和 AI 示例 |
| Wi-Fi 天线 | 带 U.FL 接头的兼容天线，用于 Wi-Fi 连接 |

#### 选择 microSD 卡 {#getting-started-preparation--choosing-a-microsd-card}

请使用容量为 **32 GB 或以上** 的 microSD 卡，为系统更新、应用、AI 模型和个人文件预留空间。品牌不限。

除非所选版本有更高要求，否则 Mo62A 操作系统镜像最低需要 **16 GB** 的卡。不同版本的镜像大小可能不同，请核对所下载版本的要求。卡的容量必须足以容纳完整的解压镜像，仅能存放下载的 `.xz` 或 `.zip` 文件还不够。存储卡容量以十进制 GB 标注，镜像大小可能采用二进制 GiB。

一般情况下，推荐使用 **UHS-I** 存储卡，速度等级为 **Class 10 / U1 或更高**。UHS-I 表示总线接口，Class 10 和 U1 表示速度等级，与容量无关。这些选购建议不能保证在 Mo62A 上达到特定传输速度。有关卡片上的标识，请参阅[SD 协会速度等级指南](https://www.sdcard.org/developers/sd-standard-overview/speed-class/)。

建议选用 **A1 级** 的卡存放系统和应用，因为该评级考虑了随机访问性能。无需专门选购 A2 卡，其额外性能取决于主机支持，仅凭 A2 标识无法保证在 Mo62A 上获得更高性能。请参阅[应用性能等级](https://www.sdcard.org/developers/sd-standard-overview/application-performance-class/)。

请为计算机准备兼容的 microSD 读卡器，并备份卡上需要保留的文件。写入操作系统镜像会替换分区表并擦除已有数据。写入完整镜像前无需手动格式化存储卡。安装步骤见[安装操作系统](#getting-started-install-os)。

### 安装操作系统 {#getting-started-install-os}

Mo 系列板卡从 microSD 卡启动。请在计算机上将系统镜像写入卡中，再将卡插入板卡。

!!! warning "警告"
    写入镜像会擦除卡上的全部内容。

#### 1. 下载镜像 {#getting-started-install-os--1-download-the-image}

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

#### 2. 使用 Armbian Imager 写入镜像 {#getting-started-install-os--2-write-the-image-with-armbian-imager}

以下步骤以 Armbian Imager 为例，其他镜像写入工具（如 [balenaEtcher](https://etcher.balena.io/)）也可以使用。

1. 下载并安装 [Armbian Imager](https://imager.armbian.com/)，请选择与计算机系统对应的 Windows、macOS 或 Linux 版本。

    [![在 Windows 上下载并安装 Armbian Imager](images/mo62a-manual-1e036888a2c2ef71.gif)](images/mo62a-manual-aeeb12a93904a279.png)

2. 点击 **Use Custom Image（使用自定义镜像）**，选择下载的操作系统镜像，再点击 **Open（打开）**。

    [![在 Armbian Imager 中点击 Use Custom Image，选择 Mo62A 操作系统镜像并点击 Open](images/mo62a-manual-9661cf5c48fb7567.gif)](images/mo62a-manual-af32bb451f3ab2bf.png)

3. 将 microSD 卡插入读卡器，再将读卡器连接到计算机。在 **Storage（存储设备）** 中选择这张卡。请核对设备名称和容量，确保选对了卡。

    [![在 Armbian Imager 中选择 microSD 卡并核对 Confirm Selection 下的内容](images/mo62a-manual-70563c6fc88b27bf.gif)](images/mo62a-manual-b29ce975e07b35c7.png)

4. 点击 **Erase & Flash（擦除并写入）**。在解压、写入和校验镜像期间，请勿断开读卡器。出现 **Flash complete!（写入完成）** 后，点击 **Done（完成）**。

    [![使用 Armbian Imager 写入并校验 microSD 卡，然后点击 Done](images/mo62a-manual-d4dd13cee1c699e3.gif)](images/mo62a-manual-8f0d1a546499ae01.png)

5. 安全弹出卡片。

#### 3. 预配置板卡 {#getting-started-install-os--3-pre-configure-the-board}

从 V1.1.3 开始，镜像不再设置默认密码。请在首次启动前通过 `sysconfig.txt` 设置登录账号的密码。主机名、Wi-Fi 和其他选项也可在该文件中设置。

!!! warning "请预先设置密码或使用串口控制台"
    如果没有设置 `user_password`，首次启动会在网络启动前暂停，并通过[调试串口控制台](#low-level-development-serial-console)（115200 波特，8N1）提示输入密码。这一步无法通过 SSH 或 HDMI 显示屏完成。如果没有 USB 转 UART 适配器，板卡将无法完成首次启动。

1. 写入镜像后，在计算机上打开 microSD 卡的 **BOOT** 驱动器。如果已经弹出读卡器，请重新连接。此时先不要给板卡上电。

    ![在 Windows 文件资源管理器的 BOOT 驱动器中选中 sysconfig.txt](images/mo62a-manual-2629867c51319014.png)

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

    如果使用 DHCP 以太网，无需修改此文件中的网络设置。如需通过 SSH 密钥登录，请将一整行 OpenSSH 公钥填入 `user_ssh_key`，不能使用网址。静态以太网 IP 地址、时区及其他选项见[sysconfig.txt 配置参考](#system-configuration-sysconfig-reference)。

3. 将文件保存为不带 BOM 的 UTF-8 纯文本文件，文件名保持为 `sysconfig.txt`，不要保存成 `sysconfig.txt.txt`。安全弹出 microSD 卡，将其插入 Mo62A，然后按[首次启动](#getting-started-first-boot)中的说明连接板卡并上电。

首次启动时，板卡会设置密码，从 `sysconfig.txt` 中删除密码，生成本机 SSH 主机密钥并重启。网络只会在这次重启后启动，随后板卡应用其余设置并删除 `sysconfig.txt`。以后启动时不再读取此文件。登录后请检查设置是否生效。文件被删除并不能证明所有设置都已成功应用。

如需从源码生成镜像，请参阅[从源码构建](#low-level-development-build-from-source)。

### 首次启动 {#getting-started-first-boot}

开始前，请按[安装操作系统](#getting-started-install-os)中的步骤将镜像写入 microSD 卡。自 V1.1.3 起，系统不再提供默认密码。请在上电前通过 `sysconfig.txt` 设置密码，具体方法见[预配置板卡](#getting-started-install-os--3-pre-configure-the-board)。也可以连接串口控制台，在首次启动时设置密码。

#### 1. 连接板卡 {#getting-started-first-boot--1-connect-the-board}

插卡和连接配件时，请保持 USB-C 电源断开。

1. 将写有系统镜像的 microSD 卡插入 Mo62A。
2. 选择以下一种访问方式，准备对应设备即可，无需备齐三套。

| 访问方式 | 需要连接的设备 |
| --- | --- |
| 以太网 / SSH | 将 Mo62A 接到与计算机处于同一网络的路由器或交换机上。最简单的方式是使用支持 DHCP 的网络。如果已经在 `sysconfig.txt` 中配置了 Wi-Fi，也可以使用该无线网络，请在上电前接好兼容的 Wi-Fi 天线。 |
| 本地桌面 | 连接 micro HDMI 转 HDMI 线、HDMI 显示器或电视，以及 USB 键盘和鼠标。将显示设备切换到相应的 HDMI 输入源。 |
| 串口控制台 | 使用兼容的 USB 转 UART 适配器连接板卡的调试 UART 和计算机。接线方法见[串口控制台](#low-level-development-serial-console)。 |

动画展示了三种访问方式的接线过程。按所选方式连接配件，最后接入 USB-C 电源。

[![Mo62A 连接顺序，依次为 microSD 卡、Micro HDMI、调试 UART、以太网、USB 键盘、USB 鼠标，最后接入 USB-C 电源](images/mo62a-manual-5d3db84e244846ee.gif)](images/mo62a-manual-827c7c9487263b1c.png)

首次启动无需摄像头和其他可选外设。供电和配件要求见[准备工作](#getting-started-preparation)。

#### 2. 上电并等待 {#getting-started-first-boot--2-power-on-and-wait}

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

#### 3. 登录 {#getting-started-first-boot--3-log-in}

请使用 `sysconfig.txt` 中的用户名（如果没有修改，则为 `debian`）以及首次启动时设置的密码。上一页的用户名 `alice` 仅供示例，可以使用其他账号名。

请选择以下三种方式之一。三者访问的都是同一个系统，无需逐一登录。点击截图可查看原图。

!!! note "登录失败"
    如果 15 分钟内输错 5 次密码，该账号的密码登录功能会锁定 10 分钟，SSH 密钥登录仍可使用。密码规则和管理员解锁账号的方法见[用户与安全设置](#mo-os-users-and-security--password-rules-and-lockout)。

##### SSH {#getting-started-first-boot--ssh}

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

[![已登录 Mo62A 的 SSH 终端显示伪终端、内核版本和 Debian 发行信息](images/mo62a-manual-f002c2ea1b838401.png)](images/mo62a-manual-f002c2ea1b838401.png)

连接失败时，请根据提示信息排查。

| 提示信息 | 检查内容 |
| --- | --- |
| Could not resolve hostname（无法解析主机名） | 尝试使用板卡 IP 地址，并在桌面或串口控制台核对当前主机名。 |
| Connection timed out 或 No route to host（连接超时或没有到主机的路由） | 检查以太网链路、地址以及计算机与板卡之间的网络连接。 |
| Connection refused（连接被拒绝） | 确认地址属于你的板卡，然后在桌面或串口控制台检查 `systemctl status ssh`。 |
| Permission denied（权限被拒绝） | 核对设置的用户名和密码，或检查计算机使用的 SSH 密钥。输错 5 次密码后，密码登录会锁定 10 分钟。 |

操作结束后，输入 `exit` 返回计算机的终端。此操作会结束 SSH 会话，Mo62A 将继续运行。

以太网直连方法和主机名发现的更多说明见[网络](#mo-os-network)。

##### 本地桌面 {#getting-started-first-boot--local-desktop}

连接显示器、键盘和鼠标后，将显示器切换到 HDMI 输入，等待图形登录界面出现。如果镜像已设置自动登录，请直接从桌面开始。

在第一个输入框填入配置好的用户名，在密码框填入密码，然后选择 **Log In（登录）**。验证失败时，请检查键盘布局和 Caps Lock 的状态。

[![Mo62A 的 HDMI 登录界面，含空白的用户名和密码框以及 Log In 按钮](images/mo62a-manual-0b9e19c6b283fe37.png)](images/mo62a-manual-0b9e19c6b283fe37.png)

登录后会出现 XFCE 桌面。打开 **Applications → Terminal Emulator（应用程序 → 终端模拟器）**，也可以点击底部面板上的终端图标。与 SSH 会话一样，在这里也可以运行 `tty`、`uname -r` 和 `cat /etc/os-release`。

[![通过 HDMI 显示的 Mo62A XFCE 桌面，本地终端显示当前内核和 Debian 发行信息](images/mo62a-manual-8dcb6eb25ff79a74.png)](images/mo62a-manual-8dcb6eb25ff79a74.png)

如果屏幕始终没有画面，请检查所选 HDMI 输入源和线缆连接。

##### 串口控制台 {#getting-started-first-boot--serial-console}

将调试 UART 适配器连接到计算机。此方式无需以太网连接或 HDMI 显示屏。接线方法和适配器要求见[串口控制台](#low-level-development-serial-console)。

查找系统为适配器分配的端口。在 Linux 上检查 `/dev/serial/by-id/` 或 `/dev/ttyUSB*`，在 Windows 上查看 **设备管理器 → 端口（COM 和 LPT）**。在串口终端打开该端口，参数设为 **波特率 115200、8 个数据位、无校验、1 个停止位，关闭流控**。硬件流控（RTS/CTS）和软件流控（XON/XOFF）均需关闭。

以下示例适用于安装了 `minicom` 的 Linux 计算机。

```bash
minicom -D /dev/ttyUSB0 -b 115200 -8
```

请将 `/dev/ttyUSB0` 替换为适配器的实际设备路径。在 minicom 中先按 **Ctrl+A**，再按 **O**，打开 **Serial port setup（串口设置）**，确认 **Hardware Flow Control（硬件流控）** 和 **Software Flow Control（软件流控）** 均为 **No（否）** 后返回终端。

首次启动时，如果 `user_password` 未在 `sysconfig.txt` 中配置，此处会出现[上电并等待](#getting-started-first-boot--2-power-on-and-wait)中所述的密码提示，取代 `login:`。如果板卡已启动但终端仍为空白，请按 **Enter（回车键）**。出现 `login:` 时输入配置好的用户名，出现 `Password:` 时输入密码。输入时不会显示密码字符。出现 shell 提示符后，运行 `tty` 确认板端控制台。本镜像使用 `/dev/ttyS2`。

[![调试 UART 实际会话，使用 ttyUSB0，波特率 115200、8N1、无流控，板端显示 ttyS2](images/mo62a-manual-2e98bca57b8eb44c.png)](images/mo62a-manual-2e98bca57b8eb44c.png)

乱码通常表示串口参数不正确。如果没有响应，请检查所选端口、流控和接线，关闭正在使用同一串口的其他应用程序。在 Linux 中，如果提示权限错误，需要为账号授予适配器设备的访问权限，通常可通过加入 `dialout` 组实现。

使用完毕后，输入 `exit` 从板卡注销。在 minicom 中先按 **Ctrl+A**，再按 **X**，确认关闭终端并释放端口。

#### 4. 检查配置 {#getting-started-first-boot--4-check-your-setup}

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

[![Mo62A 存储检查结果，显示 29.7G 的 microSD 卡、BOOT 分区、交换分区及扩展后的根文件系统](images/mo62a-manual-32e16aefad352e58.png)](images/mo62a-manual-32e16aefad352e58.png)

本例使用标称容量为 32 GB 的 microSD 卡。系统显示存储卡容量约为 `29.7G`，而 `df -h /` 显示根文件系统容量约为 `25G`。两者的差额来自 BOOT 分区、交换分区及文件系统自身的开销。实际容量取决于卡片和镜像布局。请将根文件系统容量与所在分区进行比较，不要与压缩下载文件大小或整张卡的标称容量比较。

固件处理完 `sysconfig.txt` 后会将其从 BOOT 分区删除。文件消失或绿灯闪烁都不能证明每一步配置均已成功，请按上文检查结果。如果初始化没有完成或某项设置没有生效，请在板卡上检查 `/var/log/mo-62a-firstboot-install.log` 和 `/var/log/mo-62a-auto-config.log`。

以太网设置、Wi-Fi 配置和蓝牙 / BLE 的使用方法见[网络](#mo-os-network)。该页介绍共用天线接口 CON1 的连接、命令行及桌面配置方法和连接检查。

下一步，[运行第一个 NPU 演示](#getting-started-first-npu-demo)。

### 运行第一个 NPU 演示 {#getting-started-first-npu-demo}

使用预装的 `edgeai-demo` 启动器运行实时目标检测。IMX219 摄像头提供视频流，编译好的 YOLOX 模型检测常见物体，HDMI 屏幕显示带标注的图像和性能图表。运行本演示无需训练模型，也无需安装 AI 开发环境。

没有摄像头时也可[运行随附的示例视频](#getting-started-first-npu-demo--run-the-sample-video-no-camera-required)。两种方式都**在 Mo62A 上**运行推理。本页的结果截图和录像使用视频文件作为输入，摄像头接线和菜单操作另行说明。

Mo62A 使用 TI 的深度学习加速器 **带矩阵乘法加速器（MMA）的 C7x DSP**。TIDL 在这套硬件上执行受支持的模型运算。Python 和 C/C++ 是两种应用后端，选择 Python 并不意味着推理只在 CPU 上运行。

本页介绍如何连接摄像头并运行第一个 AI 演示。Bayer/NV12 格式、媒体拓扑、ISP 调优文件以及不含推理的摄像头采集与 JPEG 编码开发见[摄像头与视频](#application-development-camera-and-video)。软件栈和模型开发见[AI 开发](#application-development-ai)。

| 起点 | 操作路径 |
| --- | --- |
| 已连接 IMX219，准备演示实时画面 | 从[连接摄像头](#getting-started-first-npu-demo--1-connect-the-imx219-camera)开始，再初始化并选择模型。 |
| 没有摄像头，或希望重复演示相同场景 | 直接前往[设置示例视频](#getting-started-first-npu-demo--run-the-sample-video-no-camera-required)。 |
| 想先查看结果 | 打开[场景录像](#getting-started-first-npu-demo--actual-video-file-demonstration)，然后查看下方的 C/C++ 和 Python 对比。 |

#### 开始前的准备 {#getting-started-first-npu-demo--before-you-start}

完成[首次启动](#getting-started-first-boot)后，请准备好以下条件。

- Mo62A 系统中已安装 `edgeai-demo`、兼容的 TIDL 运行时和 `/opt/model_zoo/`。本教程使用 V1.1.0 开发环境，不能仅凭版本号判定软件和视频解码器修复是否相同。
- 实时采集需要受支持的 IMX219 CSI 摄像头及与两端连接器兼容的排线。使用示例视频则不需要这些设备。
- 已接到板卡并通电的 HDMI 显示器。启动器的输出画布为 1920 × 1080。
- 用于独立控制演示的 SSH 或调试 UART 会话，不依赖 HDMI。
- 实时采集时，请准备一个光线充足、包含可识别物体（如杯子、瓶子、键盘或鼠标）的场景。取下镜头盖，保持镜头无遮挡。

当前测试板报告的版本为 TI ONNX Runtime 1.23.0、GStreamer 1.26.2 和 TI GStreamer 插件 0.7.0。固件及库文件的哈希值，以及此开发环境与原始发行镜像的区别，见[AI 软件栈实测版本对照表](#resource-download-version-map)。请勿为了运行本演示在板卡上安装 x86 编译环境。

!!! note "先保存桌面上的工作"
    演示会直接使用 HDMI 并停止 LightDM 以释放显示设备，当前图形桌面会话随之结束。请先保存打开的文件，再通过 SSH 或调试 UART 执行下方命令。演示结束时 LightDM 会重新启动，可能需要再次登录桌面。

#### 1. 连接 IMX219 摄像头 {#getting-started-first-npu-demo--1-connect-the-imx219-camera}

如果板卡正在运行，请先使用 `sudo poweroff` 关机，等待关机完成后断开 USB-C 电源。板卡通电时请勿插拔 CSI 排线。

1. 在音频插孔和以太网口旁找到 **CSI** 连接器。轻轻抬起锁扣，切勿将连接器本体从板上拉起。
2. 将排线对正插入连接器。图示连接器要求裸露触点朝向板面。请分别核对所用排线两端的朝向，不能单凭背衬颜色判断触点面。
3. 均匀压下锁扣。排线在插座处应保持平直，不应轻易脱出。也请检查摄像头一端的连接器。
4. 将镜头对准测试物体。布线时避免排线出现死折或承受拉力，然后重新连接 HDMI 和电源。

动画仅展示摄像头的连接方式，省略了其他线缆。为便于观察，动画将排线拉直。实际布线时请在相邻连接器上方留出空间。

[![固定 Mo62A 板卡，打开 CSI 锁扣，插入 IMX219 排线并合上锁扣](images/mo62a-manual-3141305f7743aaed.gif)](images/mo62a-manual-a3e53ba5194a5b31.png)

#### 2. 初始化并检查摄像头 {#getting-started-first-npu-demo--2-initialize-and-check-the-camera}

板卡启动后，通过 SSH 或调试 UART 登录并执行以下命令。

```bash
sudo init-imx219
```

该命令会配置 IMX219 媒体管线，创建稳定的摄像头设备链接，并写入启动器当前要使用的摄像头配置。每次开机后首次运行 CSI 演示前请执行此命令，仅接上排线不会完成初始化。

[![IMX219 实际初始化过程，检测传感器，配置 1920 × 1080 RGGB 采集并创建稳定的设备链接](images/mo62a-manual-136f5a374d999427.png)](images/mo62a-manual-136f5a374d999427.png)

检查启动器将使用的配置。

```bash
edgeai-demo status
```

对于这款摄像头，请查看是否有 `CAMERA_ID=imx219`、`VIDEO=/dev/video-imx219-cam0` 和 `SUBDEV=/dev/v4l-imx219-subdev0`。链接指向的设备节点编号可能因镜像而异。状态命令只报告配置和检测到的设备，需通过第 4 步的实时画面确认显示器收到有效的摄像头图像。

[![edgeai-demo 状态信息显示 IMX219 CSI 已初始化，未连接 USB 摄像头](images/mo62a-manual-2116c17582258da5.png)](images/mo62a-manual-2116c17582258da5.png)

不同镜像版本中显示的摄像头名称可能不同。请核对 `CAMERA_ID=imx219`、设备别名和采集格式，不要只看描述性名称。

#### 3. 选择摄像头、模型和后端 {#getting-started-first-npu-demo--3-choose-a-camera-model-and-backend}

启动交互式启动器。

```bash
edgeai-demo
```

**选择摄像头。** 输入 `1` 选择 **CSI (IMX219)**，或按回车接受默认选项。如果提示 CSI 摄像头尚未初始化，请按 Ctrl+C 取消，然后完成第 2 步。

[![edgeai-demo 摄像头菜单提供 CSI IMX219 和 USB 两个选项，默认选择 CSI](images/mo62a-manual-f87ada89d7974cb5.png)](images/mo62a-manual-f87ada89d7974cb5.png)

**选择模型。** 首次演示建议选择 `ONR-OD-8220-yolox-s-lite-mmdet-coco-640x640`，即本教程使用的 COCO 通用目标检测器。请选 `coco` 变体，避免选成名称相近的 `widerface` 模型。下图中它的编号是 `3`。已安装的模型集合发生变化时，编号也可能改变，输入编号前请先核对名称。未选模型就按回车会退出启动器。

[![实际安装的模型按检测、分割、分类和姿态分组，YOLOX-S-Lite（8220）位于序号 3](images/mo62a-manual-6aca1291fa0af8dc.png)](images/mo62a-manual-6aca1291fa0af8dc.png)

**选择后端。** 按主演示流程请输入 `2` 选择 **C/C++**，也可输入 `1` 或按回车选择 **Python**。两者都使用模型的 TIDL 编译产物进行加速，但应用管线和后处理的实现方式不同，整体帧率可能不同。

[![在 edgeai-demo 中选择 YOLOX-S-Lite（8220）后，可选 Python 或 C/C++ 后端](images/mo62a-manual-dd1e470a7b9c440a.png)](images/mo62a-manual-dd1e470a7b9c440a.png)

如果 `sudo` 要求输入板卡登录密码，请按提示完成身份验证。启动器会显示所选摄像头、模型和后端，停止桌面，复位 C7x，重新初始化 CSI 摄像头，然后开始推理。请等待几秒钟完成切换，不要同时启动第二个演示。

##### 直接运行相同配置 {#getting-started-first-npu-demo--run-the-same-selection-directly}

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

#### 运行示例视频（无需摄像头） {#getting-started-first-npu-demo--run-the-sample-video-no-camera-required}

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

#### 4. 观察并理解结果 {#getting-started-first-npu-demo--4-watch-and-understand-the-results}

请查看连接到**板卡的 HDMI 接口**的显示器。SSH 终端用于控制进程，不接收视频流。

在 YOLOX 目标检测示例中，将可识别的物体移入画面。实时画面应持续更新，模型检测到物体时会显示检测框和类别标签。此模型识别 COCO 类别，无法识别任意商品或场景中的每个物体。没有检测框并不一定代表加速器故障，请检查光线、距离、取景和模型支持的类别。

##### 视频文件实测演示 {#getting-started-first-npu-demo--actual-video-file-demonstration}

请在下方选择场景或后端。每段录像均录自**Mo62A 实际的 HDMI 输出**，包含模型生成的检测框和性能叠加信息。其他场景展示了行人、物体相互遮挡和动物姿态变化时的检测效果。演示仅进行目标检测，不涉及人员身份识别、跟踪或计数。

这些录像约 12 秒，无声，采样率约 8 fps。板卡先缓存帧，录制结束后再传输。采样仍会增加 CPU 负担，因此录制期间的视频帧率和叠加读数**不能用于**下方的受控对比。不同次运行的录像在相同播放时间可能显示不同的输入帧。

- **道路 / C++** · [下载 C++ 道路录像](https://developer.inhand.com/docs/img/getting-started/mo62a-npu-video-result.mp4)
- **道路 / Python** · [下载 Python 道路录像](https://developer.inhand.com/docs/img/getting-started/mo62a-npu-road-python.mp4)
- **行人 / C++** · [下载行人录像](https://developer.inhand.com/docs/img/getting-started/mo62a-npu-people-cpp.mp4)
- **宠物 / C++** · [下载宠物录像](https://developer.inhand.com/docs/img/getting-started/mo62a-npu-pet-cpp.mp4)

[![Mo62A 使用 C++ 后端检测道路交通目标](images/mo62a-manual-769d4f8b1cdbb0e6.png)](https://developer.inhand.com/docs/img/getting-started/mo62a-npu-video-result.mp4)

##### 在板卡上试用其他场景 {#getting-started-first-npu-demo--try-the-other-scenes-on-your-board}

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

##### C/C++ 与 Python 对比，使用相同模型和视频 {#getting-started-first-npu-demo--cc-and-python-same-model-same-video}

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

##### 查看原始分辨率的结果 {#getting-started-first-npu-demo--inspect-the-full-resolution-results}

原始分辨率的 C/C++ 截图显示所选的 8220 模型、实际车辆检测结果和加速器活动。录制前，本次运行显示的读数约为 **22 FPS**、**30% MPU** 和 **86% C7x**。这些只是一次测试的读数，不构成性能保证。

[![Mo62A 的 C/C++ HDMI 实际输出，使用 YOLOX-S-Lite 8220 处理硬件解码的道路视频，显示车辆检测框和性能图](images/mo62a-manual-769d4f8b1cdbb0e6.png)](images/mo62a-manual-769d4f8b1cdbb0e6.png)

Python 后端也在加速器上运行相同模型并处理同一视频。由于应用调度和后处理不同，整体吞吐量和利用率可能不同。该截图来自另一次运行中的不同时刻，不能用于逐帧比较精度。类别标签是预测结果，可能有误。

[![Mo62A 的 Python HDMI 实际输出，使用 YOLOX-S-Lite 8220 和 H.264 硬件解码检测车辆](images/mo62a-manual-c2226cc4fd26db18.png)](images/mo62a-manual-c2226cc4fd26db18.png)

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

##### 确认硬件加速 {#getting-started-first-npu-demo--confirm-hardware-acceleration}

启动时，ONNX 模型会显示分配给 TIDL 的运算数量。在实测的 YOLOX-S-Lite（8220）运行中，两个后端均报告以下内容。

```text
Final number of subgraphs created are : 1, - Offloaded Nodes - 329, Total Nodes - 329
```

这表示该次运行中，全部 329 个模型节点都分配给了 TIDL 执行提供程序，但并不意味着从摄像头到显示屏的整个应用都在 C7x 上运行。检查时应结合启动报告、持续更新的视频画面和 `c7x_1` 活动综合判断。不同模型卸载到加速器的节点数可能不同。

##### 为什么文件输入和 CSI 输入的 CPU 负载可能不同 {#getting-started-first-npu-demo--why-file-input-and-csi-input-can-have-different-cpu-loads}

IMX219 向 CSI 接收器提供原始 Bayer 帧，TI 的 ISP 和缩放器承担大部分图像预处理。H.264 文件则需先解码。使用 `avdec_h264` 时由 CPU 解码，使用 `v4l2h264dec` 时由 VPU 解码。两种方式都仍需 CPU 处理应用任务，本例中的文件硬件解码流程还需将图像复制到兼容 TI 的缓冲区。

因此，仅凭 `mpu` 读数较高，不能判定推理已回退到 CPU。请检查解码器、TIDL 卸载报告和 `c7x_1` 活动。要重复演示同一视频文件，可使用 `drop: False` 避免处理多余的解码帧。实时摄像头则可丢弃旧帧以降低延迟。对比时请使用相同模型和后端，测量期间不要录屏或传输大文件。小模型可能很快完成推理，即使已加速，C7x 的活动量也可能较低。

帧率取决于摄像头、模型、后端、图像处理、显示和散热条件。单张演示截图不能代替基准测试，也不构成性能保证。

#### 5. 停止演示或试用其他模型 {#getting-started-first-npu-demo--5-stop-or-try-another-model}

请按**启动演示的 SSH 或 UART 终端中的 Ctrl+C**。等待清理完成并出现 shell 提示符后，再启动下一次运行。启动器会复位 C7x 并重启 LightDM，HDMI 显示器将返回登录界面或桌面。

再次运行 `edgeai-demo` 可选择其他已安装的模型。不同任务显示的结果各不相同。

| 任务 | 预期结果 |
| --- | --- |
| 目标检测 | 在受支持的物体周围显示检测框和标签。 |
| 分类 | 预测整幅图像的类别，不给出物体位置。 |
| 语义分割 | 按预测类别为图像中的区域着色。 |
| 姿态估计 | 当画面中有人时，显示检测到的人体关键点或骨架。 |

摄像头教程使用 IMX219 和 YOLOX-S-Lite（8220），检测结果录像使用随附的视频文件。其他模型是否可用及运行表现取决于镜像和模型编译产物，详见[预编译模型](#application-development-ai-model-hub)和[已知问题](#application-development-ai-known-issues)。

##### 改用 USB 摄像头 {#getting-started-first-npu-demo--use-a-usb-camera-instead}

可以用兼容的 UVC 摄像头替代 IMX219，无需执行 `init-imx219`。连接后先检查 `edgeai-demo status`，然后在摄像头菜单中选择 **USB**，或在直接运行的命令中使用 `--camera usb`。启动器会选择采集节点，优先使用 MJPEG，不可用时改用 YUYV。不同摄像头支持的格式和分辨率各异。上面的截图和说明均以 IMX219 为例。

#### 故障排查 {#getting-started-first-npu-demo--troubleshooting}

| 现象 | 检查内容 |
| --- | --- |
| 找不到 `edgeai-demo` | 确认启动的是已安装演示程序和模型库的 Mo62A 镜像。 |
| `No IMX219 found` | 先断电，再检查排线两端和锁扣。确认镜像启用了 IMX219 设备树叠加层。 |
| CSI 摄像头未初始化 | 开始推理前，先运行 `sudo init-imx219`，再运行 `edgeai-demo status`。 |
| 画面全黑或过暗 | 取下镜头盖并检查光线。更改推理设置前，先通过已验证的[JPEG 采集](#application-development-camera-and-video--capture-jpeg-frames)区分摄像头问题和模型问题。 |
| SSH 窗口没有画面 | 视频输出到板卡连接的 HDMI 显示器。请检查线缆、显示器输入源和显示连接。 |
| 桌面终端消失 | 演示会停止 LightDM。请通过 SSH 或 UART 控制演示。 |
| 摄像头或显示器被占用 | 停止此前的预览或演示。不要同时运行多个使用同一摄像头或 HDMI 输出的应用。 |
| 模型缺失或加载失败 | 检查 `edgeai-demo list`，使用已安装的编译模型，查看终端报错并核对模型兼容性。 |
| 有视频画面但没有检测框 | 检查模型任务、支持的类别、光线、对焦和物体尺寸。尝试使用清晰可见的 COCO 类别物体。 |
| 按 Ctrl+C 后桌面没有恢复 | 演示停止后，通过 SSH 或 UART 运行 `sudo systemctl start lightdm`。 |

#### 继续进行 AI 开发 {#getting-started-first-npu-demo--continue-with-ai-development}

- [AI 概述](#application-development-ai-overview)介绍 C7x DSP 和 MMA、TIDL，以及从摄像头采集到推理的软件栈。
- [预编译模型](#application-development-ai-model-hub)介绍已安装的模型、任务类型和兼容性参考。
- [摄像头与视频](#application-development-camera-and-video)介绍媒体拓扑、Bayer/NV12 格式、ISP 调优及已验证的不含推理的摄像头采集与 JPEG 编码流程。
- [AI 开发](#application-development-ai)专门介绍工具链设置、模型编译、推理 API 和应用开发。
- [C/C++ SDK 示例指南](https://github.com/inhandnet/Mo62A/blob/HEAD/board-support/extra-applications/edgeai-cpp/examples/DEV_GUIDE.md)提供源码示例，包括不需要摄像头的 `hello_inference` 程序。

### 后续步骤 {#getting-started-next-steps}

快速入门介绍了从准备板卡、启动 Mo OS 到运行硬件加速演示的过程。请根据项目需要选择下一项任务，无需按顺序尝试所有路径。

#### 选择下一项任务 {#getting-started-next-steps--choose-your-next-task}

| 我想要…… | 从这里开始 |
| --- | --- |
| 探索更多 AI 模型 | [预编译模型](#application-development-ai-model-hub)列出已安装的模型和任务类型。返回[演示页面](#getting-started-first-npu-demo--5-stop-or-try-another-model)可选择其他模型。 |
| 开发推理应用 | 通过[AI 开发](#application-development-ai)和下方的 SDK 指南了解 C7x DSP、MMA 和 TIDL，再从板载 C/C++ 示例入手。 |
| 使用自己训练的模型 | 请按[工具链与运行时兼容性](#application-development-ai-toolchain)中的说明，在准备模型编译产物之前，先将编译工具与板端运行时匹配。 |
| 改善摄像头输入 | 参阅[摄像头与视频](#application-development-camera-and-video)。先单独检查采集和预览，排除推理过程的影响，再针对应用调整输入。 |
| 配置网络连接 | 参阅[网络](#mo-os-network)，通过终端或桌面配置以太网或 Wi-Fi，也可以试用蓝牙 / BLE 示例。 |
| 连接外部硬件 | 接线前请通过[硬件接口](#hardware-development-hardware-interfaces)核对连接器引脚、信号电压和外设模式。 |

#### 从演示过渡到自己的 AI 应用 {#getting-started-next-steps--move-from-the-demo-to-your-own-ai-application}

[第一个 NPU 演示](#getting-started-first-npu-demo)介绍如何运行现有应用并理解结果。模型转换、推理 API 和应用设计见[AI 开发](#application-development-ai)。

作为开发起点，镜像中的 C/C++ SDK 在 `/usr/share/edgeai-cpp-examples/` 下提供示例和配套的 `DEV_GUIDE.md`。持续维护的[mo-examples 中的 SDK 示例指南](https://github.com/inhandnet/mo-examples/blob/master/products/mo62a/ai/edgeai-cpp/DEV_GUIDE.md)目前使用中文编写。

- `hello_inference` 加载一个编译好的模型，使用全零输入执行一次推理并打印输出。无需摄像头或显示器就能检查推理环境，但不能用于评估真实场景的精度。
- `app_edgeai` 提供从摄像头或视频输入经推理到 HDMI 输出的应用，支持 YAML 配置，可作为搭建完整管线的起点。

更换运行时或编译模型前，请先查阅[版本对照表](#resource-download-version-map)。单独的模型文件无法替代兼容的 TIDL 编译产物。请根据所选路径查阅推理 API、模型编译和基准测试指南。板载示例副本随 BSP 镜像集成，应用源码由 mo-examples 维护。

旧版源码 SDK 指南中提到 ONNX Runtime 1.15，而当前板卡的 Python 和 C/C++ 运行时均报告 1.23.0。当前运行时基准请以[推理 API](#application-development-ai-inference-apis)和实测版本对照表为准，请勿沿用旧注释中的版本。

评估改动时，请固定输入、模型和分辨率。记录后端和解码器，留足预热时间，结合 CPU 负载及加速器活动对比吞吐量。演示中的[C/C++ 与 Python 对比](#getting-started-first-npu-demo--cc-and-python-same-model-same-video)展示了一次实测结果，不保证其他工作负载也能达到相同性能。

#### 保留可复现的配置 {#getting-started-next-steps--keep-a-reproducible-setup}

记录验证有效的操作系统镜像版本、板卡版本、摄像头或输入视频、模型目录及应用配置。重新安装操作系统前，请保存配置文件和应用改动。写入新镜像会擦除所选存储设备。

系统配置请继续阅读[Mo OS](#mo-os)。更新镜像请参阅[安装操作系统](#getting-started-install-os)，并在写入前阅读发行说明。

#### 获取帮助或改进文档 {#getting-started-next-steps--get-help-or-improve-the-documentation}

有关产品使用的问题，请通过[联系页面](https://developer.inhand.com/contact/)提交。请提供镜像版本、相关硬件、命令或配置、预期结果，以及能够说明问题的最短报错片段。分享日志和截图前，请删除密码、Wi-Fi 凭据、个人网络详情及其他私密信息。

如果发现文档有误或缺少内容，请使用相关页面的 **Report an issue（报告问题）**，也可直接[提交文档问题](https://github.com/inhandnet/mo-docs/issues/new/choose)。请附上页面链接和观察到的现象。

## Mo OS — Mo 62A {#mo-os}

介绍如何使用基于 Debian 的 Mo OS，包括软件包、网络、显示和音频、远程登录、用户与安全设置。

- [使用 Mo OS](#mo-os-using-mo-os) — 使用 Mo62A 桌面和终端，管理 Debian 软件包和服务，检查系统并安全关机。
- [网络](#mo-os-network) — 在 Mo 62A 上通过命令行或桌面配置以太网、Wi-Fi 和低功耗蓝牙。
- [显示与音频](#mo-os-display-and-audio) — 配置 Mo62A 的 Micro HDMI 显示、DPMS 息屏、PipeWire 播放输出和耳麦麦克风。
- [远程访问](#mo-os-remote-access) — 通过 SSH 登录 Mo62A，设置密钥登录，复制文件，通过 VNC 访问桌面并通过 SSH 运行图形应用。
- [用户与安全设置](#mo-os-users-and-security) — 管理 Mo62A 的账号和密码，控制 sudo 和设备权限，加固 SSH 服务器并启用防火墙。

### 使用 Mo OS {#mo-os-using-mo-os}

Mo OS 是为 Mo62A 提供的软件环境，整合了 Debian GNU/Linux、XFCE 桌面、Linux 内核、板级支持和 TI Edge AI 运行时。除明确要求使用图形桌面的操作外，其他管理任务在本地桌面终端、SSH 或调试 UART 中都能完成。

!!! info "测试所用软件"
    本页操作已在 **Mo62A 镜像 V1.1.0**（构建于 2026-08-19）上测试，系统为 Debian 13（Trixie）和 Linux 6.12.35。后续版本的命令和界面布局可能不同。请查阅[发行说明](#resource-download-release-notes)，了解影响所用镜像的变更。

#### 使用 XFCE 桌面 {#mo-os-using-mo-os--use-the-xfce-desktop}

本地登录后，点击左上角的 **Applications（应用程序）** 打开程序和设置。常用选项如下。

- **Terminal Emulator（终端模拟器）**，用于在 Mo62A 上运行命令。
- **File Manager（文件管理器）**，用于管理主目录和已挂载存储设备中的文件。
- **Settings（设置）**，包含桌面、显示器、键盘、鼠标、会话和网络工具。
- **Log Out（注销）**，用于切换用户、重启或关机。

底部面板也提供常用应用的快捷方式。具体菜单项取决于镜像中安装的软件包。

[![Mo62A 的 XFCE 桌面，已展开 Applications 菜单](images/mo62a-manual-4f5247efcc719f0d.png)](images/mo62a-manual-4f5247efcc719f0d.png)

首次使用桌面、SSH 和串口控制台登录的步骤见[首次启动](#getting-started-first-boot)。网络配置见[网络](#mo-os-network)，显示器和声音设置见[显示与音频](#mo-os-display-and-audio)。

#### 识别软件和系统资源 {#mo-os-using-mo-os--identify-the-software-and-resources}

调试或报告问题前，请记录镜像、Debian 和内核版本。

```bash
mo-version
grep '^PRETTY_NAME=' /etc/os-release
uname -r
```

检查系统运行时间、内存、已挂载的文件系统和块设备。

```bash
uptime -p
free -h
df -h
lsblk -o NAME,SIZE,FSTYPE,MOUNTPOINTS
```

`free -h` 区分正在使用的内存和 Linux 可以回收的缓存。`df -h` 显示文件系统空间，`lsblk` 显示底层设备和分区。如果根文件系统即将占满，可能无法安装软件包，服务也可能无法写入数据。

下方终端输出通过 SSH 在测试镜像上记录。你的板卡资源使用量和可用存储空间会有所不同。为隐藏账号和网络详情，shell 提示符简写为 `$`。

[![Mo62A SSH 终端显示 Mo OS 版本、Debian 版本、内核、运行时间、内存和根文件系统使用情况](images/mo62a-manual-9b8d199baa69d1ec.png)](images/mo62a-manual-9b8d199baa69d1ec.png)

#### 文件和存储管理 {#mo-os-using-mo-os--work-with-files-and-storage}

个人文件请存放在主目录下。使用 `pwd` 显示当前目录，使用 `ls` 查看其内容。

```bash
pwd
ls -la
mkdir -p ~/projects
cp SOURCE_FILE ~/projects/
```

路径包含空格时请加引号。若希望覆盖或删除文件前先收到确认提示，请将 `-i` 添加到 `cp`、`mv` 或 `rm` 命令中。Mo62A 运行时，请勿从其他计算机编辑其启动文件系统或根文件系统。

Mo 镜像的组件和示例也可能存放在主目录之外。在测试镜像中，常见位置如下。

- `/opt/model_zoo` 指向已安装的 TI 模型集合。
- `/usr/share/edgeai-cpp-examples/` 包含 C++ Edge AI 示例。
- `/var/log/` 包含许多系统服务的持久化日志或轮转日志。

目录位置可能随镜像版本改变。脚本使用某目录前，请先检查它是否存在，例如执行 `test -d /usr/share/edgeai-cpp-examples`。

AI 开发请参考[AI 软件栈实测版本对照表](#resource-download-version-map)。当前板卡的 Python 和运行时软件包与 TI 的 x86 编译环境不同，仅凭 Mo OS 镜像的版本标识无法确定所有已安装组件或开发补丁。

分区、启动介质和备份建议见[存储与启动](#system-configuration-storage-and-boot)。

#### 执行管理命令 {#mo-os-using-mo-os--run-administrative-commands}

使用普通账号有助于避免误改操作系统。仅当命令需要管理员权限时，才在其前面加上 `sudo`。

```bash
sudo systemctl status ssh
```

按提示输入 Mo62A 账号密码，输入时不会显示密码字符。`sudo` 只会提升该条命令的执行权限。在使用 `sudo` 执行下载的命令或脚本前，请先检查其内容。

账号权限、修改密码、SSH 密钥和安全配置见[用户与安全设置](#mo-os-users-and-security)。

#### 安装 Debian 软件包 {#mo-os-using-mo-os--install-debian-packages}

Mo OS 通过 APT 管理标准 Debian 用户空间软件包。安装前先搜索并查看软件包信息。

```bash
apt search SEARCH_TERM
apt show PACKAGE_NAME
```

刷新软件包索引，安装软件包并验证程序。

```bash
sudo apt update
sudo apt install PACKAGE_NAME
PACKAGE_COMMAND --version
```

以下终端输出以安装 `ripgrep` 并运行 `rg --version` 为例。请换成你需要的软件包。

[![Mo62A 终端演示 apt update、安装 ripgrep 和检查已安装版本](images/mo62a-manual-5c10984bb1e00dc3.gif)](images/mo62a-manual-a68d6e4bde6ff82f.png)

可用以下命令移除不再需要的软件包。

```bash
sudo apt remove PACKAGE_NAME
```

仅当还需要删除该软件包的系统级配置时，才使用 `sudo apt purge PACKAGE_NAME`。无论选择哪种操作，确认前都要检查即将执行的变更。

##### 安全更新软件包 {#mo-os-using-mo-os--update-packages-safely}

`sudo apt update` 只刷新软件包列表，不安装升级。请先查看有哪些 Debian 软件包可升级。

```bash
apt list --upgradable
sudo apt upgrade --dry-run
```

!!! caution "更新 Debian 软件包不能完成整套 Mo 平台升级"
    APT 可用于更新标准 Debian 用户空间软件包，但无法将完整的 Mo BSP、定制内核和设备树、TI 固件及经过验证的 Edge AI 软件栈作为一整套经过测试的组件统一替换。升级前请备份重要数据，阅读 Mo [发行说明](#resource-download-release-notes)，检查软件包列表。相关库发生变更后，请重新测试摄像头、媒体和 AI 管线。如需完整更新平台，请使用正式发布的 Mo OS 镜像。

除非已测试过升级后的软件包组合并备有恢复方案，否则请勿在生产设备上执行无人值守的完整升级。

#### 管理服务和查看日志 {#mo-os-using-mo-os--manage-services-and-read-logs}

Mo OS 使用 systemd。请用以下命令检查失败的服务，并直接查看单个服务的信息，不打开分页查看器。

```bash
systemctl --failed --no-pager
systemctl status SERVICE_NAME --no-pager
```

查看本次启动以来的消息，必要时继续跟踪新消息。

```bash
sudo journalctl -u SERVICE_NAME -b -n 100 --no-pager
sudo journalctl -u SERVICE_NAME -f
```

按 **Ctrl+C** 停止跟踪日志。可用以下命令管理服务。

```bash
sudo systemctl restart SERVICE_NAME
sudo systemctl enable --now SERVICE_NAME
sudo systemctl disable --now SERVICE_NAME
```

!!! warning "警告"
    重启或停止网络、登录或远程访问服务可能导致会话断开。更改远程访问所依赖的服务时，请核对服务名称，并确保可以使用本地桌面或串口控制台。

下方终端输出显示没有失败的单元，并确认 `NetworkManager`、`lightdm` 和 `s1-powerkey` 均处于活动状态。接着显示 `s1-powerkey` 的状态及本次启动以来的日志。你的板卡上的时间戳、进程 ID 和资源使用量会有所不同。

[![在 Mo62A SSH 终端检查失败的 systemd 单元、活动服务和 s1-powerkey 日志](images/mo62a-manual-b46de3028cf9e8cf.png)](images/mo62a-manual-b46de3028cf9e8cf.png)

#### 设置时间、时区和时间同步 {#mo-os-using-mo-os--set-time-time-zone-and-synchronization}

TLS 证书验证、软件仓库访问和可靠的日志记录都需要准确的系统时间。请检查时钟和网络时间同步状态。

```bash
timedatectl
```

从系统列表中选择时区，并开启网络时间同步。

```bash
timedatectl list-timezones
sudo timedatectl set-timezone Region/City
sudo timedatectl set-ntp true
timedatectl
```

将 `Region/City` 替换为列表中的值，例如 `Asia/Shanghai`。网络时间同步要求板卡能通过网络访问时间源，开机后可能需要等待片刻。请确认 `System clock synchronized` 变为 `yes`，仅看到 NTP 已启用不能证明同步已经完成。

#### 安全重启和关机 {#mo-os-using-mo-os--restart-and-shut-down-safely}

重启或关机前先保存工作。在终端中使用以下命令。

```bash
sudo systemctl reboot
sudo systemctl poweroff
```

请只执行与所需操作对应的命令。执行 `poweroff` 后，等关机完成再断开 USB-C 电源或取出 microSD 卡。

在 XFCE 桌面上选择 **Applications → Log Out（应用程序 → 注销）**，再选择 **Restart（重启）** 或 **Shut Down（关机）**。对话框标题中的账号名已匿名化。

[![Mo62A 的 XFCE 注销对话框，提供重启和关机选项，账号名已匿名化](images/mo62a-manual-61e887467d91c796.png)](images/mo62a-manual-61e887467d91c796.png)

在测试镜像中，短按板卡的 **S1** 按钮可打开桌面关机对话框。长按 S1 约 5 秒会请求操作系统关机，长按约 7 秒可强制硬件断电。强制断电可能导致尚未写入的数据丢失或文件系统损坏，请仅在系统无响应时使用。S1 的按压时长与行为由随附镜像和板卡硬件共同决定，后续版本可能不同。

#### 故障排查 {#mo-os-using-mo-os--troubleshooting}

| 现象 | 检查内容 |
| --- | --- |
| 找不到命令 | 检查拼写和 `command -v COMMAND`。用 APT 搜索相应的软件包，并确认操作说明适用于当前镜像版本。 |
| APT 无法下载软件包 | 检查地址、路由、DNS 和系统时间。后续步骤见[网络](#mo-os-network)。 |
| APT 提示锁被占用 | 等待当前软件包操作结束。请勿删除锁文件或中断软件包配置。 |
| 服务无法启动 | 运行 `systemctl status SERVICE_NAME --no-pager` 和 `sudo journalctl -u SERVICE_NAME -b --no-pager`，先解决第一条相关错误。 |
| 根文件系统空间已满 | 使用 `df -h /` 和 `sudo du -xhd1 /var /home 2>/dev/null` 查找占用空间较大的目录或文件。只备份并移除你能确认用途的文件。 |
| 无法使用桌面 | 通过 SSH 或调试 UART 检查 `systemctl status lightdm --no-pager`，并查看它在本次启动以来的日志。 |

#### 进一步使用 Mo OS {#mo-os-using-mo-os--continue-with-mo-os}

- [网络](#mo-os-network)介绍以太网、Wi-Fi 和低功耗蓝牙。
- [显示与音频](#mo-os-display-and-audio)介绍显示器模式和声音设备。
- [远程访问](#mo-os-remote-access)介绍 SSH、文件传输和远程桌面访问。
- [用户与安全设置](#mo-os-users-and-security)介绍账号、凭据、权限和安全加固。
- [应用开发](#application-development)介绍摄像头、外设和 AI 应用。

### 网络 {#mo-os-network}

Mo62A 使用 NetworkManager 管理以太网和 Wi-Fi，使用 BlueZ 管理蓝牙。可在终端或 XFCE 桌面上配置网络。首次连接和登录请先参阅[首次启动](#getting-started-first-boot)。

#### 以太网 {#mo-os-network--ethernet}

将千兆以太网口接到路由器或交换机。以太网默认配置会通过 DHCP 自动请求地址。如需通过 SSH 连接，请让板卡和计算机位于同一局域网。

##### 命令行 {#mo-os-network--command-line}

确认以太网接口及其当前启用的连接配置。

```bash
nmcli device status
nmcli -f NAME,TYPE,DEVICE connection show --active
ip -br address
```

以下示例使用 `end0` 和 `Wired connection 1`。请换成板卡显示的接口名和配置名。连接配置用于保存各项设置，接口则对应实际的网络设备。

**自动获取地址（DHCP）**

```bash
sudo nmcli connection modify "Wired connection 1" \
  ipv4.method auto ipv4.addresses "" ipv4.gateway "" \
  ipv4.dns "" ipv4.ignore-auto-dns no
sudo nmcli connection up "Wired connection 1"
```

**使用静态 IPv4 地址**

向网络管理员获取未占用的地址、前缀长度、网关和 DNS 服务器。以下地址仅供文档示例使用，请逐一替换为适用于实际网络的值。

```bash
sudo nmcli connection modify "Wired connection 1" \
  ipv4.method manual ipv4.addresses "192.0.2.20/24" \
  ipv4.gateway "192.0.2.1" ipv4.dns "192.0.2.53"
sudo nmcli connection up "Wired connection 1"
```

!!! note "注意"
    应用配置可能中断使用此接口的 SSH 会话。尽量通过本地桌面或调试 UART 更改地址。使变更生效后，请通过新地址重新连接。

要在首次启动前设置静态地址，请将 `static_ip`、`static_mask`、`static_gateway` 和 `static_dns` 写入 [`sysconfig.txt`](#system-configuration-sysconfig-reference)。后续变更请使用 NetworkManager，首次启动配置文件不会在每次开机时重新读取。

##### 桌面 {#mo-os-network--desktop}

**1. 选择以太网配置。** 打开 **Applications → Settings → Advanced Network Configuration（应用程序 → 设置 → 高级网络配置）**，或在桌面终端运行 `nm-connection-editor`。在 **以太网** 下选中要修改的连接，点击齿轮形编辑按钮。截图中保存的 Wi-Fi 配置名称已匿名化。

[![网络连接窗口选中 Wired connection 1，已保存的 Wi-Fi 名称已匿名化](images/mo62a-manual-71f336ea8af36575.png)](images/mo62a-manual-71f336ea8af36575.png)

**2. 选择自动或手动分配地址。** 打开 **IPv4 Settings（IPv4 设置）**。如果网络中有 DHCP 服务器，请保留 **Automatic (DHCP)（自动获取）**。地址、网关和 DNS 均由网络提供。

[![Mo62A 桌面上的以太网 IPv4 设置，采用 DHCP 自动获取地址](images/mo62a-manual-ee4fb821d9f26657.png)](images/mo62a-manual-ee4fb821d9f26657.png)

要设置静态地址，请选择 **Manual（手动）**，点击 **Add（添加）**，填入地址、子网掩码或前缀长度，以及网关。在地址表下方填入 DNS 服务器。截图使用专供文档示例使用的地址，请替换为实际网络设置。

[![以太网手动 IPv4 配置草稿，示例地址 192.0.2.20、前缀长度 24、网关 192.0.2.1、DNS 192.0.2.53](images/mo62a-manual-b1383b518de6a22f.png)](images/mo62a-manual-b1383b518de6a22f.png)

**3. 应用并验证。** 点击 **Save（保存）**，如有提示请完成身份验证。使用顶部面板上的网络图标断开并重新启用该以太网连接，再按下文检查地址。此操作会中断该接口的通信。若仅查看配置草稿，请选择 **Cancel（取消）**。上述静态地址示例没有实际应用到测试板。

##### 检查连接 {#mo-os-network--check-the-connection}

```bash
nmcli -f GENERAL.STATE,IP4.ADDRESS,IP4.GATEWAY,IP4.DNS device show end0
ip route
```

`connected` 表示 NetworkManager 已激活接口。请分别核对地址、子网、路由和 DNS。仅有链路本地地址无法访问互联网。如果以太网和 Wi-Fi 同时连接，Linux 会根据目的地址和路由度量值选择路由，仅凭一次成功的互联网请求无法判断使用了哪个接口。

下方终端输出显示以太网链路已接通、默认使用 DHCP，且已启用链路本地寻址。为隐藏账号和网络详情，shell 提示符简写为 `$`。

[![Mo62A 以太网实测检查，显示已检测到载波、使用 DHCP 并启用 IPv4 链路本地寻址](images/mo62a-manual-e0ff98b2bb99a143.png)](images/mo62a-manual-e0ff98b2bb99a143.png)

##### 查找板卡 {#mo-os-network--find-the-board}

在 `sysconfig.txt` 中设置的主机名后加上 `.local`，例如 `BOARD_HOSTNAME.local`。镜像内置 Avahi，用于 mDNS 发现。计算机必须支持 mDNS，所在局域网也需允许该协议。能否省略 `.local` 取决于网络中的 DNS 或其他名称解析设置。

如果无法发现板卡，请在路由器的 DHCP 客户端列表中查找，或在板卡桌面或串口控制台运行 `hostname` 和 `ip -br address`。然后按[首次启动中的 SSH 登录](#getting-started-first-boot--ssh)中的步骤用 IP 地址连接。

通过网线直连板卡与计算机且没有 DHCP 服务器时，请在计算机上配置 IPv4 链路本地寻址。板卡默认的以太网配置在启用 DHCP 的同时也启用了 IPv4 链路本地地址（`169.254.x.x`）。两端需使用兼容的链路本地地址，使用 `.local` 还需确保 mDNS 正常运行。仅靠网线直连无法访问互联网。

#### Wi-Fi 和 BLE 共用天线 {#mo-os-network--shared-wi-fi-and-ble-antenna}

Wi-Fi 和低功耗蓝牙共用接在 **CON1** 上的天线。使用任一无线功能前请先接上兼容的天线。若板卡正在运行，请执行 `sudo poweroff` 关机，等关机完成后断开 USB-C 电源，再操作天线连接器。

将小型卡扣接头对准 CON1，对接面朝下正对板卡。垂直向下轻按至完全就位，不要从侧面推入插座或拉扯线缆。动画先展示将组件移至对应位置，再展示最后的按压动作。为便于观察，图中省略了其他线缆。

[![直杆式 Wi-Fi 和 BLE 天线组件移向 Mo62A，向下按入 CON1](images/mo62a-manual-3114f8129f2493da.gif)](images/mo62a-manual-4e3ec39fd98d4d11.png)

#### Wi-Fi {#mo-os-network--wi-fi}

Mo62A 支持双频 Wi-Fi 5（802.11ac）。请连接 CON1 共用天线，任选下述方法配置。配置期间请保留以太网、本地桌面或串口会话作为备用。

##### 命令行 {#mo-os-network--command-line-1}

检查接口、启用 Wi-Fi 并扫描接入点。

```bash
nmcli device status
nmcli radio wifi on
nmcli device wifi list ifname wlan0 --rescan yes
```

如果所用镜像显示的无线接口名不同，请替换 `wlan0`。选定准确的网络名称（SSID）后进行连接。

```bash
nmcli --ask device wifi connect "YOUR_WIFI_SSID" ifname wlan0
```

在交互式提示下输入 Wi-Fi 密码。输入时密码不会显示，也不会出现在命令行或 shell 历史记录中。如果 NetworkManager 请求管理员授权，请按提示完成验证，也可以通过串口或 SSH 会话用 `sudo` 运行命令。

对于已知 SSID 和安全设置的隐藏网络，请使用以下命令。

```bash
nmcli --ask device wifi connect "YOUR_WIFI_SSID" ifname wlan0 hidden yes
```

连接成功后，NetworkManager 会保存连接配置。可用以下命令列出配置并重新连接已有网络。

```bash
nmcli -f NAME,TYPE,DEVICE connection show
nmcli connection up "YOUR_WIFI_PROFILE"
```

如需使用企业 Wi-Fi，请向管理员获取认证方式及所需证书。上述个人网络示例不适用于企业网络。

##### 桌面 {#mo-os-network--desktop-1}

下图展示在 Mo62A 的 XFCE 桌面上连接 Wi-Fi 的步骤。网络名称已换成通用标签，密码已隐藏。点击截图可查看原图。

**1. 选择网络。** 点击顶部面板中的网络图标。在 **Wi-Fi Networks（Wi-Fi 网络）** 下，如显示 **Available networks（可用网络）**，请先将其展开，再选择接入点。若 Wi-Fi 未启用，请先右键点击网络图标将其启用。

[![XFCE 网络菜单显示可用的加密 Wi-Fi 网络，所有 SSID 均已匿名化](images/mo62a-manual-2e4283f4fdfcac2c.png)](images/mo62a-manual-2e4283f4fdfcac2c.png)

**2. 验证身份。** 在 **Wi-Fi Network Authentication Required（需要 Wi-Fi 网络认证）** 对话框中输入接入点的密码。不要勾选 **Show password（显示密码）**，然后点击 **Connect（连接）**。这里使用的是 Wi-Fi 密码，可能与 Mo62A 的登录密码不同。

[![点击 Connect 前的 Wi-Fi 身份验证对话框，SSID 已匿名化，密码已隐藏](images/mo62a-manual-d823753b910b68f4.png)](images/mo62a-manual-d823753b910b68f4.png)

**3. 确认连接。** 等待验证完成并分配地址。再次打开网络菜单，已连接的 Wi-Fi 网络会显示在 **Disconnect（断开连接）** 上方。以太网可以同时保持连接。

[![Wi-Fi 连接成功后的 XFCE 菜单，显示已匿名化的当前网络及断开连接选项](images/mo62a-manual-d40852858c19bd6b.png)](images/mo62a-manual-d40852858c19bd6b.png)

##### 检查和管理 Wi-Fi {#mo-os-network--check-and-manage-wi-fi}

```bash
nmcli -f DEVICE,TYPE,STATE device
nmcli -f GENERAL.STATE,IP4.ADDRESS,IP4.GATEWAY,IP4.DNS device show wlan0
ip route
```

请确认 `wlan0` 处于已连接状态，并且地址适用于当前网络。连接到接入点不代表能访问互联网。访客网络可能要求通过浏览器登录。

[![Mo62A 终端实测结果，确认 Wi-Fi 已启用且 wlan0 已连接](images/mo62a-manual-9795a6875d6dd535.png)](images/mo62a-manual-9795a6875d6dd535.png)

要断开 Wi-Fi 但保留已保存的配置，请执行以下命令。

```bash
nmcli device disconnect wlan0
```

要忘记已保存的网络，请打开 **Advanced Network Configuration（高级网络配置）**，选中相应的 Wi-Fi 配置并点击删除按钮，或执行以下命令。

```bash
nmcli connection delete "YOUR_WIFI_PROFILE"
```

如果当前 SSH 会话使用该连接，删除配置或断开连接都会结束会话。请先切换到其他访问方式。

要在首次启动前预配置 Wi-Fi，请将 `wifi_ssid`、`wifi_password` 和合适的 `wifi_country` 写入 [`sysconfig.txt`](#system-configuration-sysconfig-reference)。请选择板卡实际使用的国家或地区，各地允许使用的信道不同。认证及法规信息将在可用时发布到[合规](#compliance)。

#### 低功耗蓝牙（BLE） {#mo-os-network--bluetooth-low-energy-ble}

BLE 与 Wi-Fi 共用 CON1 天线，但需要分别配置。BlueZ 提供命令行控制，**Bluetooth Manager（蓝牙管理器）**（Blueman）用于在桌面上发现设备和配对。配对建立绑定关系，连接建立实时链路。发现 GATT 服务、读取和写入特征值是独立的操作，具体取决于外设。

##### 开启蓝牙 {#mo-os-network--turn-bluetooth-on}

从 V1.1.3 开始，蓝牙默认关闭。连接蓝牙控制器的服务和 BlueZ 服务均被禁用，系统中没有控制器（`hci0`）。要开启蓝牙并在重启后保持启用，请执行以下命令。

```bash
sudo systemctl unmask dbus-org.bluez.service
sudo systemctl enable --now rtk-hciattach.service bluetooth.service
```

第一条命令解除对 BlueZ 的 D-Bus 名称的限制，第二条命令立即启动控制器和 BlueZ，并设置为开机自动启动。要再次关闭蓝牙，请执行 `sudo systemctl disable --now bluetooth.service rtk-hciattach.service`。V1.1.1 及更早版本的镜像默认启动蓝牙。

##### 命令行 {#mo-os-network--command-line-2}

确认蓝牙服务正在运行，再打开 BlueZ 交互式控制器。

```bash
systemctl is-active bluetooth
bluetoothctl
```

在 `bluetoothctl` 提示符下执行以下命令。

```text
power on
agent on
default-agent
scan le
```

将外设设为广播或配对模式，通过广播名称和地址识别设备。请将下方的 `DEVICE_ADDRESS` 替换为实际发现的地址，切勿使用附近无关设备的地址。

```text
scan off
pair DEVICE_ADDRESS
trust DEVICE_ADDRESS
connect DEVICE_ADDRESS
info DEVICE_ADDRESS
```

请按两台设备上的提示输入配对码或确认。仅信任你认识的外设。部分 BLE 外设无需配对即可进行未加密的 GATT 访问，其他外设则需先配对。`Paired: yes`、`Trusted: yes`、`Connected: yes` 和 `ServicesResolved: yes` 描述的是不同状态，请根据外设要求逐一检查。

要查看已连接设备的 GATT 属性，请执行以下命令。

```text
menu gatt
list-attributes DEVICE_ADDRESS
select-attribute CHARACTERISTIC_UUID
read
back
```

请将 `CHARACTERISTIC_UUID` 替换为外设服务规范中可读取的特征。写入时必须使用该特征规定的格式及其支持的写入类型，随意写入数据可能改变外设设置。下方可复现的演示提供了专用于测试的特征。

操作完成后执行以下命令。

```text
disconnect DEVICE_ADDRESS
quit
```

要移除绑定关系及保存的信任设置，请使用 `remove DEVICE_ADDRESS` 命令，操作环境为 `bluetoothctl`。重新配对前，可能还需清除外设端的旧绑定。

##### 桌面 {#mo-os-network--desktop-2}

**1. 打开蓝牙管理器。** 选择 **Applications → Settings → Bluetooth Manager（应用程序 → 设置 → 蓝牙管理器）**，或在桌面终端执行 `blueman-manager`。确认蓝牙开关已打开，在外设广播时点击 **Search（搜索）**，选中你认识的设备。截图中的 Linux 计算机使用测试名称 **Mo BLE Demo** 广播，地址已隐藏。

[![Mo62A 蓝牙管理器已选中搜索到的 Mo BLE Demo 外设，地址已隐藏](images/mo62a-manual-ad4062e419c3dc2e.png)](images/mo62a-manual-ad4062e419c3dc2e.png)

**2. 配对。** 点击钥匙形的 **Pair（配对）** 按钮。按两台设备的提示确认或输入配对码。无输入、无输出的外设可能无需弹出配对码对话框即可完成配对。等待显示已配对状态后再继续。

[![Mo62A 蓝牙管理器已成功与 BLE 测试外设配对，地址已隐藏](images/mo62a-manual-cada05a1a02a8c6c.png)](images/mo62a-manual-cada05a1a02a8c6c.png)

**3. 信任并使用外设。** 如需允许今后连接这台已知设备，请点击带对勾的 **Trust（信任）** 按钮。可用的连接操作取决于外设服务。Blueman 负责设备发现、配对和受支持的桌面蓝牙配置，不提供通用的 GATT 特征编辑功能。要处理自定义传感器数据或读写特征值，请使用 BLE 应用或命令行 GATT 操作流程。仅支持 GATT 的外设上，**Send File（发送文件）** 按钮不可用属于正常现象。

[![蓝牙管理器中受信任的测试外设带有绿色对勾，连接处于活动状态，地址已隐藏](images/mo62a-manual-ce086f23951dd435.png)](images/mo62a-manual-ce086f23951dd435.png)

设备图标上的绿色对勾表示已信任。图中的连接为下方 GATT 测试而建立。设备类别或图标可能因计算机广播的蓝牙设备类别而异。

若要忘记外设，请选中它，选择 **Remove（移除）** 并确认。仅在不再需要任何蓝牙连接时，才使用开关关闭蓝牙。

##### 验证 BLE 数据传输 {#mo-os-network--verify-ble-data-transfer}

配对成功并不能验证数据传输。要复现测试，请另备一台装有 BlueZ 的 Linux 计算机和一个支持 BLE 外设广播的适配器。Mo62A 作为中心设备，计算机提供一个支持读写的简单 GATT 服务。

本演示的服务 UUID 为 `12345678-1234-5678-1234-56789abcdef0`，特征 UUID 为 `12345678-1234-5678-1234-56789abcdef1`，特征值为一段简短的测试字符串。这些 UUID 仅适用于本例，并非所有 BLE 设备通用。

**1. 准备两台设备。** 在 Mo62A 和另一台 Linux 计算机上按需安装依赖包（Debian/Ubuntu）。

```bash
sudo apt update
sudo apt install bluez python3-dbus python3-gi
sudo systemctl start bluetooth
bluetoothctl power on
```

如果无线设备被软件禁用，请用 `sudo rfkill unblock bluetooth` 解除限制。硬件限制需要通过计算机开关或固件设置解除。计算机的适配器必须支持 LE 广播和 BlueZ GATT 服务器 API，仅支持中心模式的蓝牙适配器无法完成此测试。

在 Mo62A 上运行 `bluetoothctl show`，记下其中的 **Controller** 地址。这是板卡的蓝牙地址，与以太网或 Wi-Fi 地址不同。

**2. 在 Linux 计算机上启动外设。** 将 [mo-ble-demo-peripheral.py](https://developer.inhand.com/docs/downloads/network/mo-ble-demo-peripheral.py) 下载到该计算机，然后在文件所在目录执行以下命令。

```bash
sudo python3 mo-ble-demo-peripheral.py BOARD_BLUETOOTH_ADDRESS
```

将 `BOARD_BLUETOOTH_ADDRESS` 替换为第 1 步记录的板卡地址。等待出现 `GATT application ready` 和 `Advertising Mo BLE Demo`，并保持此终端运行。脚本会选择第一个支持 GATT 和 LE 广播的适配器，临时将其命名为 **Mo BLE Demo**，仅接受指定板卡的配对请求。如有需要，请在 Mo62A 上按前述任一方式配对并信任它。

此演示服务仅供短时测试，读写的测试值未经加密。它不提供安全的应用协议，请勿用它传输凭据或敏感数据。

**3. 在 Mo62A 上运行中心设备程序。** 将 [mo-ble-gatt-check.py](https://developer.inhand.com/docs/downloads/network/mo-ble-gatt-check.py) 下载到 Mo62A，另存为 `/tmp/mo-ble-gatt-check.py`，然后运行以下命令。

```bash
python3 /tmp/mo-ble-gatt-check.py --name "Mo BLE Demo"
```

确保通信范围内仅有一个使用该名称的外设。客户端会按需发现外设、建立连接、等待服务发现完成、读取测试特征值、写入 `Mo62A BLE OK`，再读一次特征值。成功时最后会显示 `PASS: read-back matches the written value`。如果在远程终端中访问被拒绝，请使用 `sudo` 重新运行。

下方终端输出展示了 Mo62A 与 Linux 计算机之间的测试。建立连接并完成服务解析后，先读取特征值，再写入 `Mo62A BLE OK`，重新读取时得到相同的值。如果此前运行过该示例，首次读取可能显示上次测试的值。

[![Mo62A 的 BLE GATT 测试，显示已连接、服务已解析、写入成功且读回的值相符](images/mo62a-manual-c0646416cbb6e990.png)](images/mo62a-manual-c0646416cbb6e990.png)

**4. 结束测试。** 客户端会断开自己建立的连接，原本已连接的设备会保持连接。如有需要，可在 Mo62A 上执行 `disconnect DEVICE_ADDRESS`，操作环境为 `bluetoothctl`。在外设终端按 **Ctrl+C**，停止广播、注销演示服务，并恢复脚本改动的适配器设置。配对绑定会一直保留到手动移除。如果只是临时配对，请在两台设备上分别使用 **Remove（移除）** 操作或 `bluetoothctl remove DEVICE_ADDRESS` 命令。如果仅为测试而开启蓝牙或解除禁用，测试后请恢复原有的电源和禁用状态。

#### 故障排查 {#mo-os-network--troubleshooting}

| 现象 | 检查内容 |
| --- | --- |
| 以太网未检测到载波 | 检查 RJ45 网线、交换机端口和链路指示灯。使用 `nmcli device status` 和 `nmcli -f WIRED-PROPERTIES.CARRIER device show end0` 检查。 |
| 以太网链路已接通，但无法联网 | 核对地址、前缀、网关、DNS 和路由，避免静态地址冲突。 |
| 无法解析 `.local` 名称 | 确认主机名配置正确、两端位于同一局域网且支持 mDNS。尝试使用板卡 IP 地址。 |
| 找不到 Wi-Fi 网络或信号弱 | 检查 CON1 天线、距离、Wi-Fi 无线功能状态、信道和国家或地区设置，以及 SSID 是否隐藏。启用 Wi-Fi 后重新扫描。 |
| Wi-Fi 身份验证失败 | 核对 SSID 的准确拼写、密码、键盘布局及要求的安全方式。登录密码与 Wi-Fi 密码可能不同。 |
| Wi-Fi 已连接，但无法访问互联网 | 检查地址分配、网关和 DNS。访客网络可能需要在浏览器中登录。若同时连接以太网，请检查实际使用的路由。 |
| 蓝牙控制器不可用 | 检查 `systemctl status bluetooth` 和 `bluetoothctl show`，确认无线设备已通电且未被禁用。 |
| 找不到 BLE 外设 | 接上共用天线，开启外设的广播或配对模式，缩短两台设备间的距离并扫描 LE 设备。 |
| BLE 已配对，但无法访问数据 | 检查实时连接和服务解析状态，再确认服务与特征的 UUID、权限和数据格式均正确。配对不会创建 GATT 服务。 |

账号访问和终端登录方法见[首次启动](#getting-started-first-boot)。

### 显示与音频 {#mo-os-display-and-audio}

Mo62A 通过 Micro HDMI 接口输出视频和立体声音频。3.5 mm CTIA 耳麦接口支持耳机立体声播放和麦克风录音。Mo OS 使用 PipeWire 和 WirePlumber 管理桌面音频，并为应用提供兼容 PulseAudio 的工具。

!!! info "测试所用软件"
    本页操作已在 **Mo62A 镜像 V1.1.0** 上测试，使用 Debian 13、Linux 6.12.35、PipeWire 1.4.2 和 WirePlumber 0.5.8。检测到的显示模式和可用控件取决于显示器、适配器和后续镜像更新。

#### 连接显示器 {#mo-os-display-and-audio--connect-a-display}

请使用 **Micro HDMI 转 HDMI** 线缆或适配器。为使首次启动更顺利，请先连接显示器并选好 HDMI 输入，再给 Mo62A 接通 USB-C 电源。该接口同时传输视频和音频。无源 HDMI 转 DVI 适配器可以传输视频，但通常不能传输音频。

桌面使用显示器 EDID 报告的显示模式。对于测试使用的显示器，Mo OS 选择了 1920 × 1080、60 Hz。你的显示器可能报告其他首选模式。

板卡的完整接线顺序和首次本地登录方法见[首次启动](#getting-started-first-boot)。

#### 在 XFCE 中配置显示器 {#mo-os-display-and-audio--configure-the-display-from-xfce}

打开 **Applications → Settings → Display（应用程序 → 设置 → 显示器）**，或在本地桌面终端执行以下命令。

```bash
xfce4-display-settings
```

选择已连接的显示器，然后设置分辨率、刷新率、缩放和旋转。请使用显示器报告支持的模式。核对变更后点击 **Apply（应用）**。

[![Mo62A 的 XFCE 显示器设置，已连接的 HDMI 显示器分辨率为 1920 × 1080，刷新率为 60 Hz，缩放比例为 1](images/mo62a-manual-9aa69d4b014b7090.png)](images/mo62a-manual-9aa69d4b014b7090.png)

如果切换模式后黑屏或画面不稳定，且界面提供超时恢复功能，请等待确认超时。也可以通过 SSH 或调试 UART 恢复到已知可用的模式。系统写入文件期间请勿断电。

#### 在终端中查看或设置显示模式 {#mo-os-display-and-audio--inspect-or-set-a-mode-from-the-terminal}

列出连接器、当前模式及显示器报告的模式。

```bash
xrandr --current
```

当前模式标有 `*`，首选模式标有 `+`。在 Mo62A 上，桌面 HDMI 连接器通常名为 `HDMI-1`。请以实际板卡报告的名称为准，不要在脚本中预设名称。

选择列表中提供的一种模式。

```bash
xrandr --output HDMI-1 --mode 1920x1080 --rate 60
```

让 X11 自动选择合适的模式。

```bash
xrandr --output HDMI-1 --auto
```

通过 `xrandr` 所做的更改作用于当前 X11 会话。若需保存配置供后续会话使用，请使用 XFCE 的显示器设置。

下方终端输出显示已连接的显示器、当前模式及显示电源设置。为隐藏账号和网络详情，shell 提示符简写为 `$`。

[![Mo62A 终端显示 HDMI-1 分辨率为 1920 × 1080，已启用 DPMS，关闭超时为 600 秒](images/mo62a-manual-ee48bbe47a363e5d.png)](images/mo62a-manual-ee48bbe47a363e5d.png)

#### 息屏与唤醒 {#mo-os-display-and-audio--screen-blanking-and-wake-up}

Mo OS 启用了显示器电源管理信号（DPMS）。随附的桌面配置禁用了 X11 屏幕保护程序，连续 **600 秒（10 分钟）** 无操作后关闭显示器。操作键盘或鼠标即可唤醒。

检查当前会话。

```bash
xset q
```

相关输出行应显示 `DPMS is Enabled`，其中 `Off` 的值为 `600`，并显示显示器当前开启还是关闭。要手动测试息屏并恢复显示，请执行以下命令。

```bash
xset dpms force off
xset dpms force on
```

第一条命令会立即息屏，如果本地输入无法恢复画面，请通过 SSH 或调试 UART 执行第二条命令。要恢复镜像随附的 10 分钟超时策略，请执行以下命令。

```bash
xset +dpms
xset dpms 0 0 600
xset s off
xset s noblank
```

这些命令只改变当前 X11 会话。桌面会话启动时，镜像将重新应用标准策略。

#### 选择音频输出 {#mo-os-display-and-audio--choose-an-audio-output}

打开 **Applications → Multimedia → PulseAudio Volume Control（应用程序 → 多媒体 → PulseAudio 音量控制）**，或执行以下命令。

```bash
pavucontrol
```

打开 **Output Devices（输出设备）**。Mo OS 提供两条音频播放路径。

| 输出 | 用途 |
| --- | --- |
| Mo62A Headset Output（Mo62A 耳麦输出） | 通过 3.5 mm CTIA 耳麦接口播放立体声。 |
| Mo62A HDMI Output（Mo62A HDMI 输出） | 通过 Micro HDMI 向支持 HDMI 音频的显示器、电视或接收器输出立体声。 |

使用扬声器按钮将输出静音或取消静音，调节音量，并点击绿色的默认设备按钮，指定新应用优先使用的输出。已经开始播放的应用也可在 **Playback（播放）** 选项卡中切换输出。

[![Mo62A 的 PulseAudio 音量控制窗口分别列出 Mo62A Headset Output 和 Mo62A HDMI Output 设备](images/mo62a-manual-72764f074ca69be6.png)](images/mo62a-manual-72764f074ca69be6.png)

截图中使用当前 Mo62A 板级配置提供的设备名称。早期镜像可能将两个输出都显示为 **Built-in Audio Stereo**。此时可通过下文命令行部分的固定节点名区分。`platform-sound` 对应耳麦编解码器，`platform-sound-hdmi` 对应 HDMI。

HDMI 音频还取决于接收设备。请确认显示器带有扬声器或音频输出，所选 HDMI 输入能接收音频，设备没有静音且音量合适。仅凭播放命令执行成功无法确认接收端能够听到声音。

#### 配置耳麦麦克风 {#mo-os-display-and-audio--configure-the-headset-microphone}

在 PulseAudio 音量控制中打开 **Input Devices（输入设备）**。**Mo62A Headset Microphone（Mo62A 耳麦麦克风）** 对应 CTIA 耳麦的麦克风触点采集通道。选择 **All Except Monitors（除监听源外的全部设备）**，该选项位于 **Show（显示）** 列表中，可隐藏回环监听源。确认麦克风未静音，然后说话并观察电平表。

[![Mo62A 的 PulseAudio 音量控制窗口，输入设备选项卡显示 Mo62A 耳麦麦克风和输入电平表](images/mo62a-manual-79f6cd496fb1dfc0.png)](images/mo62a-manual-79f6cd496fb1dfc0.png)

如需在同一个插头上同时使用耳机和麦克风，请选择兼容 CTIA 的四触点耳麦。三触点立体声耳机插头仅支持播放。独立麦克风或按 OMTP 标准接线的耳麦可能需要适配器。

Mo62A 的 HDMI 仅用于播放，不提供麦克风输入。

#### 在终端中管理音频 {#mo-os-display-and-audio--manage-audio-from-the-terminal}

列出 PipeWire 设备并确认默认设备。

```bash
wpctl status
pactl get-default-sink
pactl get-default-source
```

`wpctl status` 中的星号标记当前默认设备。重启系统或服务后，WirePlumber 数字 ID 可能发生变化。要重复执行同一组命令，请使用固定节点名。

```bash
# 3.5 mm headset output
pactl set-default-sink alsa_output.platform-sound.stereo-fallback

# HDMI output
pactl set-default-sink alsa_output.platform-sound-hdmi.stereo-fallback

# 3.5 mm headset microphone
pactl set-default-source alsa_input.platform-sound.stereo-fallback
```

将当前默认输出音量设为 50%，或切换静音状态。

```bash
wpctl set-volume @DEFAULT_AUDIO_SINK@ 50%
wpctl set-mute @DEFAULT_AUDIO_SINK@ toggle
```

使用耳机时应避免音量突然过高。请先调低音量，再逐渐调高。

下方终端输出显示两个音频设备、两条播放路径、麦克风采集路径及当前默认设备。测试时，两条播放节点均进入运行状态，麦克风也成功录制了 48 kHz PCM 音频。结果仅验证软件音频路径，不代表实际响度或音质。

[![Mo62A 终端显示 PipeWire 的模拟和 HDMI 设备名称、两个播放输出、耳麦麦克风输入源及默认节点](images/mo62a-manual-891ee16f4dbdb965.png)](images/mo62a-manual-891ee16f4dbdb965.png)

##### 测试播放和录音 {#mo-os-display-and-audio--test-playback-and-recording}

使用指定的输出播放 WAV 文件，保持系统默认设备不变。

```bash
pw-play --target alsa_output.platform-sound.stereo-fallback FILE.wav
pw-play --target alsa_output.platform-sound-hdmi.stereo-fallback FILE.wav
```

通过耳麦麦克风录音，按 **Ctrl+C** 停止。

```bash
pw-record \
  --target alsa_input.platform-sound.stereo-fallback \
  --rate 48000 --channels 2 --format s16 recording.wav
```

通过选定的默认输出回放录音文件。

```bash
pw-play recording.wav
```

如果缺少 PipeWire 节点，可通过底层 ALSA 设备枚举辅助排查。

```bash
aplay -l
arecord -l
```

在测试硬件上，ALSA 声卡 0 是支持播放和采集的 TLV320AIC3106 模拟编解码器，声卡 1 用于 HDMI 播放。

#### 故障排查 {#mo-os-display-and-audio--troubleshooting}

| 现象 | 检查内容 |
| --- | --- |
| 启动时没有画面 | 检查 Micro HDMI 线、适配器、显示器电源和输入源。先连接显示器再上电，然后通过 SSH 或调试 UART 检查 `xrandr --current`。 |
| `HDMI-1` 显示未连接 | 重新插紧线缆，移除不必要的适配器，换用另一条已知正常的线缆或其他可用输入，并查看 `dmesg` 中有无显示或 DRM 错误。 |
| 桌面模式不受支持或画面不稳定 | 选择 `xrandr` 列出的模式，使用 `xrandr --output HDMI-1 --mode MODE --rate RATE` 恢复可用模式。 |
| 一段时间无操作后黑屏 | 移动鼠标或按键。请检查 `xset q`，随附镜像默认在空闲 10 分钟后关闭显示器。 |
| 唤醒操作后仍然黑屏 | 通过 SSH 或 UART 运行 `DISPLAY=:0 XAUTHORITY=~/.Xauthority xset dpms force on`，然后检查桌面会话和 `/tmp/dpms-wakeup.log`。 |
| XFCE 桌面未启动 | 检查 `systemctl status lightdm --no-pager` 和 `sudo journalctl -u lightdm -b --no-pager`。 |
| HDMI 没有声音 | 选择 HDMI 输出，分别取消 Mo62A 和显示器的静音，确认接收设备支持 HDMI 音频，再用 `pw-play --target` 试播 WAV 文件。 |
| 耳麦没有声音 | 选择耳麦输出，检查静音状态和音量，重新插紧插头，再用另一副兼容 CTIA 的耳麦测试。 |
| 麦克风没有电平信号 | 使用 CTIA 四触点耳麦，选择耳麦麦克风并取消静音，确认应用选择了同一输入源。 |
| 找不到音频设备 | 运行 `systemctl --user status pipewire pipewire-pulse wireplumber` 和 `wpctl status`，再检查 `journalctl --user -u wireplumber -b`。 |

桌面和终端基础操作见[使用 Mo OS](#mo-os-using-mo-os)。连接器和引脚信息见[硬件接口](#hardware-development-hardware-interfaces)。

### 远程访问 {#mo-os-remote-access}

可在同一网络的另一台计算机上操作 Mo62A，包括登录 Shell、复制文件、查看 XFCE 桌面或打开单个图形应用。本页所有方法均通过 SSH 连接，计算机与板卡之间的通信均已加密。

!!! info "测试所用软件"
    本页在 **Mo62A 镜像 V1.1.0**（构建于 2026-08-19）上测试，系统为 Debian 13（Trixie），内核为 Linux 6.12.35。计算机端使用 Ubuntu 24.04、OpenSSH 9.6 和 Remmina 测试。后续版本中的命令和界面布局可能有所变化。

#### 选择连接方式 {#mo-os-remote-access--choose-a-method}

| 方式 | 用途 | 所需条件 |
| --- | --- | --- |
| [SSH](#mo-os-remote-access--log-in-with-ssh) | 在终端中执行命令 | SSH 客户端，Linux、macOS 和 Windows 10/11 均自带。 |
| [文件传输](#mo-os-remote-access--transfer-files) | 复制文件和目录 | `scp`、`sftp`、`rsync` 或图形化 SFTP 客户端 |
| [VNC](#mo-os-remote-access--use-the-desktop-with-vnc) | 查看和控制 XFCE 桌面 | 板卡上的 `x11vnc` 和计算机上的 VNC 查看器 |
| [X11 转发](#mo-os-remote-access--run-one-graphical-application) | 在计算机的窗口中打开单个图形应用 | 计算机上运行 X 服务器 |
| [串口控制台](#getting-started-first-boot--serial-console) | 在网络不可用时恢复板卡 | USB 转 UART 适配器和调试 UART 接口 |

板卡默认运行 OpenSSH 服务器，在 22 端口接受密码和 SSH 密钥登录，`root` 账号无法使用密码登录。示例使用账号 `alice` 和主机名 `BOARD_HOSTNAME.local`，截图中为测试板 `mo62a-demo`。请替换为自己的用户名以及板卡的主机名或 IP 地址。如果不知道地址，请参阅[查找板卡](#mo-os-network--find-the-board)。

#### 通过 SSH 登录 {#mo-os-remote-access--log-in-with-ssh}

在计算机终端（包括 Windows 上的 PowerShell）中执行以下命令。

```bash
ssh alice@BOARD_HOSTNAME.local
```

如果无法解析 `.local` 名称，请改用板卡的 IP 地址，例如 `ssh [email protected]`。

首次连接时，SSH 会显示板卡的主机密钥指纹并询问是否继续。接受前，请在板卡本地控制台或串口控制台运行 `ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub` 并比对指纹（也可查看匹配类型的主机密钥）。仅在指纹一致时输入 `yes`。后续连接会与保存的密钥核对。然后输入密码，输入时屏幕不会显示任何字符。

下面的录屏展示首次登录和在板卡上执行的两项检查。板卡会在提示输入密码前显示简短的 `Debian GNU/Linux 13` 横幅。板卡网络地址已替换为文档示例地址。

[![计算机终端通过 SSH 登录 Mo62A，接受主机密钥、输入密码并执行 hostname 和 whoami](images/mo62a-manual-a266473745b152e1.gif)](images/mo62a-manual-84f129abfac49557.png)

输入 `exit` 或按 **Ctrl+D** 关闭会话。

!!! warning "警告"
    重新安装镜像后，板卡会获得新的主机密钥，SSH 会显示 `REMOTE HOST IDENTIFICATION HAS CHANGED` 警告并拒绝连接。仅移除旧条目，然后重新连接并检查新指纹。

    ```bash
    ssh-keygen -R BOARD_HOSTNAME.local
    ```

    只有在确认板卡已重装的情况下才能执行此操作。密钥意外变化可能表示连接到了其他设备。

#### 使用 SSH 密钥 {#mo-os-remote-access--use-ssh-keys}

使用密钥登录可避免发送账号密码。如果 SSH 代理尚未解锁受保护的私钥，仍可能需要输入私钥口令。以下命令请在计算机上运行，勿在板卡上运行。

**1. 创建或复用密钥对。** 先检查 `~/.ssh/id_ed25519.pub` 是否存在。可复用合适的密钥或选择其他文件名，请勿覆盖已有私钥。口令可在计算机丢失时保护私钥，SSH 代理可在会话期间记住口令。

```bash
ssh-keygen -t ed25519 -C "alice@workstation"
```

**2. 将公钥复制到板卡。** 最后输入一次板卡账号密码。

```bash
ssh-copy-id alice@BOARD_HOSTNAME.local
```

Windows 不自带 `ssh-copy-id`。请在 PowerShell 中执行以下命令。

```powershell
type $env:USERPROFILE\.ssh\id_ed25519.pub | ssh alice@BOARD_HOSTNAME.local "mkdir -p ~/.ssh && chmod 700 ~/.ssh && cat >> ~/.ssh/authorized_keys && chmod 600 ~/.ssh/authorized_keys"
```

**3. 添加别名。** 在计算机上的 `~/.ssh/config`（Windows 上为 `%USERPROFILE%\.ssh\config`）末尾添加一个条目。

```text
Host mo62a
    HostName BOARD_HOSTNAME.local
    User alice
```

现在可通过 `ssh mo62a` 登录，无需输入板卡账号密码。私钥口令提示与账号密码无关，可由 SSH 代理处理。如果使用了其他密钥文件名，请通过 `ssh-copy-id -i PATH.pub` 指定对应公钥，并在这段 SSH 配置中添加 `IdentityFile PATH`。此别名同样适用于 `scp`、`sftp`、`rsync` 和下文的隧道命令。

为简洁起见，下面的录屏创建了不设口令的密钥，安装公钥后分别使用密钥和别名登录。本地路径显示为 `/home/you`。

[![计算机终端创建 ed25519 密钥，使用 ssh-copy-id 将公钥复制到 Mo62A，添加 Host 条目并免密登录](images/mo62a-manual-9d93c73b9b3368a3.gif)](images/mo62a-manual-882ff015997f6fa8.png)

确认所有需要远程访问的账号均可通过密钥登录后，可以在板卡上禁用密码登录。请参阅[用户与安全设置](#mo-os-users-and-security)，修改 SSH 设置时应确保本地桌面或串口控制台可用。

#### 传输文件 {#mo-os-remote-access--transfer-files}

板卡自带 SFTP 服务器和 `rsync`。请在计算机上运行以下命令。示例使用上一节配置的别名 `mo62a`，未配置时请改用 `alice@BOARD_HOSTNAME.local`。

将文件复制到板卡上的用户主目录，再从板卡复制一个文件回来。

```bash
scp notes.txt mo62a:~/
scp mo62a:/etc/os-release ./mo62a-os-release
```

同步目录。`rsync` 只传输有变化的文件，重复复制时更快。

```bash
rsync -av --progress project/ mo62a:~/project/
```

`project/` 末尾的 `/` 表示复制目录中的内容。一次性递归复制可用 `scp -r`，也可用 `sftp mo62a` 开启交互式会话并使用 `put`、`get` 和 `ls`。也可使用 FileZilla 或 WinSCP 等图形客户端，选择 **SFTP** 协议和 22 端口，使用板卡账号登录。

[![计算机终端使用 scp 与 Mo62A 互传文件，使用 rsync 同步目录并列出结果](images/mo62a-manual-dc27c20ac3f36fa1.gif)](images/mo62a-manual-b03f090f53b8f3a4.png)

#### 通过 VNC 使用桌面 {#mo-os-remote-access--use-the-desktop-with-vnc}

VNC 显示 HDMI 显示器上的 XFCE 桌面，并将键盘和鼠标操作传递给桌面。以下步骤使用 `x11vnc` 共享现有桌面。VNC 本身不加密通信，因此服务器仅在板卡本机监听，计算机通过 SSH 隧道访问。

以下步骤在已连接显示器且有用户登录桌面的条件下经过测试。

**1. 在板卡上安装 x11vnc。** 使用 SSH 或桌面终端执行以下命令。

```bash
sudo apt update
sudo apt install x11vnc
```

**2. 设置 VNC 密码。** 使用当前登录桌面的用户账号登录，然后运行以下命令。

```bash
x11vnc -storepasswd
```

密码保存在 `~/.vnc/passwd`。VNC 只使用前八个字符，请勿复用登录密码。

**3. 为当前桌面启动服务器。**

```bash
x11vnc -display :0 -auth guess -localhost -rfbauth ~/.vnc/passwd -forever -shared
```

`-localhost` 表示仅接受来自板卡本机的连接，`-forever` 使服务器在查看器断开后继续运行。保持此命令运行，按 **Ctrl+C** 可停止共享桌面。

**4. 从计算机建立隧道。** 在计算机上新开一个终端，执行以下命令。

```bash
ssh -N -L 5900:localhost:5900 mo62a
```

隧道打开期间，该命令不会显示任何输出。请保持其运行。

**5. 将 VNC 查看器连接到 `localhost:5900`。** 可在 Linux 上使用 Remmina，在 Windows 和 macOS 上使用 TigerVNC Viewer 或 RealVNC Viewer 等。出现提示时输入 VNC 密码。

[![计算机上的 Remmina 提示输入 Mo62A 桌面连接的 VNC 密码](images/mo62a-manual-2772bc5f0fd34610.png)](images/mo62a-manual-2772bc5f0fd34610.png)

随后在查看器中打开板卡桌面。面板中的账号名已做匿名处理。

[![在计算机的 Remmina 中通过 SSH 隧道显示 Mo62A 的 XFCE 桌面](images/mo62a-manual-ceff270ede477638.png)](images/mo62a-manual-ceff270ede477638.png)

使用完毕后关闭查看器，在隧道终端中按 **Ctrl+C**，然后停止板卡上的 `x11vnc`。如果查看器只显示黑屏，显示器可能处于节能模式，请在查看器内移动鼠标或唤醒显示器。

#### 运行单个图形应用 {#mo-os-remote-access--run-one-graphical-application}

通过 X11 转发，可将板卡上的单个应用以窗口形式显示在计算机上，无需共享整个桌面。计算机需要 X 服务器。Linux 桌面自带 X 服务器，macOS 需要 XQuartz，Windows 需另行安装 X 服务器。

```bash
ssh -X mo62a mousepad
```

应用在 Mo62A 上运行，仅在计算机上绘制窗口。关闭窗口即可结束命令。截图显示从计算机终端启动的 Mousepad 文本编辑器。

[![计算机终端运行 ssh -X 连接 Mo62A，旁边显示来自板卡的 Mousepad 窗口](images/mo62a-manual-1f204d9ff802c192.png)](images/mo62a-manual-1f204d9ff802c192.png)

转发时每次画面更新均通过网络传输，适合偶尔使用工具和设置对话框。长时间操作桌面或播放视频请使用 VNC。

#### 从局域网外访问 {#mo-os-remote-access--access-from-outside-your-local-network}

请勿将路由器的 22 或 5900 端口转发至板卡。暴露在外的 SSH 和 VNC 端口会持续受到扫描和攻击。异地访问时，请先通过单位的 VPN 或 WireGuard 隧道等 VPN 方式将计算机接入板卡所在网络，然后按本页介绍的局域网方法操作。

#### 故障排查 {#mo-os-remote-access--troubleshooting}

| 现象 | 检查内容 |
| --- | --- |
| 连接超时 | SSH 报告 `Connection timed out` 或 `No route to host`。检查板卡是否已供电并连网，计算机是否与板卡在同一网络。尝试使用从板卡桌面或串口控制台查到的 IP 地址。 |
| 无法解析 `.local` 名称 | SSH 报告 `Could not resolve hostname`。请改用 IP 地址。解析 `.local` 名称需要计算机和网络支持 mDNS，详见[查找板卡](#mo-os-network--find-the-board)。 |
| 连接被拒绝 | SSH 报告 `Connection refused`。在板卡上使用 `systemctl status ssh --no-pager` 检查 SSH 服务。 |
| 主机密钥已更改 | SSH 报告 `REMOTE HOST IDENTIFICATION HAS CHANGED`。如果已重装板卡系统，请使用 `ssh-keygen -R BOARD_HOSTNAME.local` 移除旧密钥。否则请检查连接的设备是否正确。 |
| 密钥登录时要求输入密码 | 检查复制密钥和登录使用的用户名是否相同，并确认板卡上 `~/.ssh` 的权限为 `700`，`~/.ssh/authorized_keys` 的权限为 `600`。 |
| VNC 查看器无法连接 | 保持 `ssh -L` 隧道和 `x11vnc` 运行，连接 `localhost:5900`，不要直接连接板卡地址。 |
| VNC 查看器黑屏 | 在查看器中移动鼠标唤醒显示器，并检查是否有用户已登录桌面。 |
| `ssh -X` 无法打开显示器 | 应用报告 `cannot open display`。在计算机上启动 X 服务器并使用 `ssh -X`。检查转发会话中 `echo $DISPLAY` 的输出是否有值。 |

#### 进一步使用 Mo OS {#mo-os-remote-access--continue-with-mo-os}

- [用户与安全设置](#mo-os-users-and-security)介绍账号、SSH 设置和安全加固。
- [网络](#mo-os-network)介绍以太网、Wi-Fi 和低功耗蓝牙。
- [使用 Mo OS](#mo-os-using-mo-os)介绍软件包、服务和安全关机。

### 用户与安全设置 {#mo-os-users-and-security}

Mo OS 是标准的 Debian 系统，账号、密码、`sudo` 和 SSH 均使用 Debian 工具管理。防火墙前端等依赖内核的功能仍需针对板卡验证。本页从首次启动时创建的账号讲起，介绍可从网络访问的板卡应关注的设置。

!!! info "测试所用软件"
    本页中的账号、密码、`sudo` 和 SSH 默认设置取自 **Mo62A 镜像 V1.1.3**，已于 2026 年 12 月对照镜像源码并在搭载 V1.1.3 候选发布版的板卡上核实。其余步骤在 **V1.1.0**（构建于 2026-08-19）上测试，系统为 Debian 13（Trixie），内核为 Linux 6.12.35。

#### 首次启动时创建的账号 {#mo-os-users-and-security--accounts-created-at-first-boot}

首次启动会从 `BOOT` 分区读取 `sysconfig.txt`，在启动网络之前创建其中指定的账号（见[预配置板卡](#getting-started-install-os--3-pre-configure-the-board)）。密码由 `user_password` 提供或在串口控制台输入。自 V1.1.3 起不再提供默认密码。此账号具有以下特性。

- 属于 `sudo` 组，使用 `sudo` 时需要输入账号密码。
- 加入下表中从 `audio` 到 `i2c` 的硬件组，但不加入 `docker` 组。
- 如果设置了 SSH 公钥，将从 `user_ssh_key` 获取该公钥。

`root` 账号保持锁定，SSH 服务器拒绝 root 登录。每块板卡均在首次启动时生成自己的 SSH 主机密钥。

!!! note "V1.1.1 及更早版本的镜像"
    V1.1.1 及更早版本的镜像提供了公开的默认密码，首个账号可免密运行 `sudo`，并支持 `root_password` 和 `root_ssh_key`。如果板卡仍在使用这类镜像，请更改密码并按[要求 sudo 验证密码](#mo-os-users-and-security--require-a-password-for-sudo)中的说明操作。

#### 密码规则与锁定机制 {#mo-os-users-and-security--password-rules-and-lockout}

自 V1.1.3 起，使用 `passwd` 设置的所有密码均应满足下列规则，管理员设置的密码也适用。

- 至少 12 个字符，包含小写字母、大写字母、数字、其他字符中的至少三类。
- 相同字符连续出现不得超过三次。
- 不能使用常见字典词。

同一账号在 15 分钟内输错五次密码后，密码登录将被锁定 10 分钟。锁定期间，登录和使用 `sudo` 时即使输入正确密码也会被拒绝，SSH 密钥登录仍然有效。锁定会自动解除，管理员也可检查并手动解除锁定。

```bash
sudo faillock --user USERNAME
sudo faillock --user USERNAME --reset
```

这些规则来自 `/etc/security/pwquality.conf.d/90-mo62a.conf` 和 `/etc/security/faillock.conf`。

#### 更改密码 {#mo-os-users-and-security--change-your-password}

以要更改密码的用户身份运行 `passwd`。输入一次当前密码，再输入两次新密码。输入时屏幕不会显示任何字符。

```bash
passwd
```

`passwd -S` 显示账号状态。`P` 表示已设置密码且可用，`L` 表示密码认证已锁定，其他登录方式仍可能有效。

[![Mo62A 终端使用 passwd 更改用户密码并使用 passwd -S 显示账号状态](images/mo62a-manual-2d56be84e49941b9.png)](images/mo62a-manual-2d56be84e49941b9.png)

管理员可以使用 `sudo passwd USERNAME` 设置其他用户的密码，或使用 `sudo passwd -l USERNAME` 锁定该用户的密码。SSH 密钥等其他认证方式仍有可能允许访问，禁用账号时应分别检查这些方式。

#### 添加用户并授予权限 {#mo-os-users-and-security--add-users-and-grant-permissions}

创建用户、设置密码并加入所需的组。组成员身份在下次登录时生效。

```bash
sudo adduser --gecos 'Bob Example' --disabled-password bob
sudo passwd bob
sudo usermod -aG sudo,dialout,video,render bob
groups bob
```

[![Mo62A 终端创建用户 bob、设置密码、使用 usermod 添加组并列出结果](images/mo62a-manual-8265d828b45724a5.png)](images/mo62a-manual-8265d828b45724a5.png)

以下组控制对 Mo62A 硬件和服务的访问。

| 组 | 授予的访问权限 |
| --- | --- |
| `sudo` | 通过 `sudo` 执行管理命令 |
| `dialout` | 串口，包括 USB 转 UART 适配器 |
| `video`, `render` | 摄像头、显示控制器和 GPU |
| `audio` | 音频设备 |
| `plugdev` | 可移动 USB 设备 |
| `netdev`, `bluetooth` | 从桌面更改网络连接和蓝牙设置 |
| `i2c`, `gpio` | 40 针排针上的 I²C 和 GPIO 字符设备 |
| `docker` | Docker 守护进程，相当于拥有 root 权限 |

AI 演示和 TI Edge AI 运行时使用 `/dev/mem`、DMA 堆和 C7x 远程处理器。在测试镜像上，使用这些资源需要 root 权限，请通过 `sudo` 或随附的 `edgeai-demo` 启动器运行。可使用 `sudo deluser --remove-home USERNAME` 删除用户。

#### 要求 sudo 验证密码 {#mo-os-users-and-security--require-a-password-for-sudo}

自 V1.1.3 起，`sudo` 始终要求输入密码。V1.1.1 及更早版本的镜像中，首次启动创建的账号可免密运行 `sudo`。这在开发台上很方便，但任何以该用户身份运行的进程都能取得 root 权限。要在此类镜像中恢复密码要求，请删除附加配置文件并检查结果。

```bash
sudo rm /etc/sudoers.d/010-USERNAME-nopasswd
sudo -k
sudo -l
```

请将 `USERNAME` 替换为账号名。`sudo -k` 清除缓存的认证信息，`sudo -l` 列出实际生效的规则。检查是否还有 `NOPASSWD` 条目。Debian 的 `sudo` 组成员通常需要输入密码，但其他匹配的规则可能覆盖该策略。

#### 加固 SSH 服务器 {#mo-os-users-and-security--harden-the-ssh-server}

自 V1.1.3 起，`/etc/ssh/sshd_config.d/00-mo62a.conf` 已设置 `PermitRootLogin no`、`PermitEmptyPasswords no` 和 `MaxAuthTries 3`。如需只允许密钥登录，请先按照[远程访问](#mo-os-remote-access--use-ssh-keys)配置密钥登录，确认所有需要远程访问的账号均可通过密钥登录，再将设置写入附加配置文件，无需编辑 `/etc/ssh/sshd_config`。

```bash
sudo tee /etc/ssh/sshd_config.d/50-local.conf <<'EOF'
PasswordAuthentication no
PermitRootLogin no
MaxAuthTries 3
EOF
sudo sshd -t && sudo systemctl reload ssh
sudo sshd -T | grep -E '^(passwordauthentication|permitrootlogin|maxauthtries) '
```

`sshd -t` 在更改生效前检查语法，`reload` 在保持现有会话的同时应用新设置，`sshd -T` 输出服务器当前使用的值。

!!! warning "警告"
    保持当前 SSH 会话打开，从第二个终端登录，确认密钥登录仍可用。如果登录失败，请在第一个会话中删除附加配置文件并重新加载。没有可用的密钥时，只能通过本地桌面或串口控制台重新登录。

[![Mo62A 终端写入禁用密码登录的 SSH 附加配置文件，测试配置、重新加载服务并显示生效的值](images/mo62a-manual-f01a455fd616bb23.png)](images/mo62a-manual-f01a455fd616bb23.png)

要恢复之前的设置，请删除 `/etc/ssh/sshd_config.d/50-local.conf`，再运行 `sudo sshd -t && sudo systemctl reload ssh`。确认设置已生效，并尝试重新登录。

#### 启用防火墙 {#mo-os-users-and-security--enable-a-firewall}

检查发现，板卡上的系统 nftables 服务未运行，Docker 则自行维护规则表。使用下面的专用 `inet mo_host_filter` 表过滤发往主机的流量。它保留其他表且不控制转发到容器端口的流量。请单独检查 Docker 发布的端口。

!!! warning "保留恢复途径"
    确保串口控制台或本地桌面可用，保持当前 SSH 会话打开，应用更改后再测试第二个 SSH 连接。若已有防火墙管理工具，合并使用本示例前须先审核合并后的策略。此处的放行规则无法覆盖其他基础链中的丢弃规则。

!!! note "Mo62A 内核和服务的行为"
    V1.1.0 内核缺少已安装的 `ufw` 前端所需的匹配模块，执行 `ufw enable` 可能导致板卡无法访问。另外，Debian 原装的 `nftables.service` 在停止时使用 `nft flush ruleset`，也会移除 Docker 规则。管理本示例时，请勿启动、重新加载或停止该服务，也不要执行全局 `flush ruleset`。

**1. 查看规则和服务。** 将 [mo-host-filter.nft](https://developer.inhand.com/docs/downloads/security/mo-host-filter.nft) 和 [mo-host-filter.service](https://developer.inhand.com/docs/downloads/security/mo-host-filter.service) 下载到板卡的工作目录。文件内容如下。

**`mo-host-filter.nft`**

```text
#!/usr/sbin/nft -f
# Replace only this table in one transaction; preserve Docker and other tables.
add table inet mo_host_filter
delete table inet mo_host_filter
table inet mo_host_filter {
  chain input {
    type filter hook input priority 0; policy drop;
    ct state established,related accept
    iifname "lo" accept
    ct state invalid drop
    ip protocol icmp accept
    meta l4proto ipv6-icmp accept
    udp sport 67 udp dport 68 accept
    udp sport 547 udp dport 546 accept
    tcp dport 22 accept
    udp dport 5353 accept
  }
}
```

该文件在一次原子事务中仅替换自己的表。它允许已建立连接的流量、回环流量、ICMP/ICMPv6、DHCP 客户端收到的应答、SSH 和 mDNS。每额外开放一项主机服务都应添加一条 `tcp dport` 或 `udp dport` 规则。通过 [SSH 隧道](#mo-os-remote-access--use-the-desktop-with-vnc) 使用 VNC 无需额外开放端口。

**`mo-host-filter.service`**

```ini
[Unit]
Description=Mo host input firewall (dedicated nftables table)
Documentation=https://developer.inhand.com/docs/mo-62a/mo-os/users-and-security/
Wants=network-pre.target
Before=network-pre.target

[Service]
Type=oneshot
RemainAfterExit=yes
ExecStartPre=/usr/sbin/nft -c -f /etc/mo-host-filter.nft
ExecStart=/usr/sbin/nft -f /etc/mo-host-filter.nft
ExecReload=/usr/sbin/nft -c -f /etc/mo-host-filter.nft
ExecReload=/usr/sbin/nft -f /etc/mo-host-filter.nft
ExecStop=/usr/sbin/nft delete table inet mo_host_filter

[Install]
WantedBy=multi-user.target
```

**2. 安装并检查文件。** 在下载目录中执行以下命令。

```bash
sudo install -m 0644 mo-host-filter.nft /etc/mo-host-filter.nft
sudo install -m 0644 mo-host-filter.service /etc/systemd/system/mo-host-filter.service
sudo systemctl daemon-reload
sudo nft -c -f /etc/mo-host-filter.nft && sudo systemctl enable --now mo-host-filter
sudo nft list chain inet mo_host_filter input
```

`nft -c` 只检查，不应用更改。服务在每次启动或重新加载前也会检查。请验证新的 SSH 登录和所有必要的网络服务。编辑 `/etc/mo-host-filter.nft` 后使用 `sudo systemctl reload mo-host-filter`。如需仅移除此防火墙，请使用 `sudo systemctl disable --now mo-host-filter`，其停止命令只删除 `inet mo_host_filter`。

!!! info "验证范围"
    2026-10-23，本示例在 Mo62A 开发板（Linux 6.12.35、nftables 1.1.3）的隔离网络命名空间内通过了 `systemd-analyze verify` 检查和 nftables 语法、应用、重复加载及删除表的检查。每次操作后无关的表均保留，主机规则集指纹也未变化。此次验证未在板卡上启用持久防火墙，也未测试重启、DHCP 续租或容器端口转发连通性。部署时请自行验证这些场景。

#### 保持系统更新 {#mo-os-users-and-security--keep-the-system-updated}

Debian 软件包的安全修复通过 APT 提供。请按[安装 Debian 软件包](#mo-os-using-mo-os--install-debian-packages)定期检查并安装更新，并关注[发行说明](#resource-download-release-notes)中有关 Mo OS 镜像更新的信息。更新镜像会替换内核、固件和 AI 运行时。

#### 故障排查 {#mo-os-users-and-security--troubleshooting}

| 现象 | 检查内容 |
| --- | --- |
| `sudo` 提示用户不在 sudoers 中 | 使用管理员账号执行 `sudo usermod -aG sudo USERNAME`，将用户加入 `sudo` 组，然后重新登录。 |
| 新组未生效 | 组成员变更在下次登录时生效。请注销后重新登录，或新建 SSH 会话。 |
| SSH 加固后密码被拒绝 | `PasswordAuthentication no` 已生效。请使用密钥登录，或从本地控制台或串口控制台移除 `/etc/ssh/sshd_config.d/50-local.conf` 并重新加载服务。 |
| 执行 `ufw enable` 后无法访问板卡 | 此内核不支持 `ufw`。请在本地桌面或串口控制台使用 `sudo ufw disable` 禁用 ufw，检查 `sudo nft list ruleset`，必要时恢复已知可用的主机策略。不要全局清空 Docker 或其他管理工具的规则表。 |
| `sshd -t` 报错 | 请先修复附加配置文件再重新加载。成功重新加载之前，运行中的服务器会继续使用原配置。 |
| `.local` 名称不再响应 | 防火墙阻止了 mDNS。请在 `input` 链中保留 `udp dport 5353 accept` 并重新加载 `mo-host-filter`。 |
| 服务被防火墙阻止 | 运行 `sudo nft list chain inet mo_host_filter input` 并为相应端口添加 `accept` 规则。对照 `ss -ltnu` 的输出查看正在监听的端口。 |

#### 相关页面 {#mo-os-users-and-security--related-pages}

- [远程访问](#mo-os-remote-access)介绍 SSH 密钥、文件传输和通过 VNC 访问桌面。
- [安全启动与 OP-TEE](#low-level-development-secure-boot)介绍如何保护启动链。
- [漏洞报告](https://developer.inhand.com/docs/security/vulnerability-reporting/)介绍如何报告 Mo OS 中的安全问题。

## 系统配置 — Mo 62A {#system-configuration}

启动与存储、设备树叠加、首次启动配置以及休眠与唤醒。

- [存储与启动](#system-configuration-storage-and-boot) — 介绍 Mo62A 如何从 microSD 卡启动，包括分区布局、首次启动扩容、extlinux.conf 中的启动项和板卡无法启动时的恢复方法。
- [设备树叠加](#system-configuration-device-tree-overlays) — 选择加载相应设备树叠加文件的启动项，启用 Mo62A 的 40 针排针上的 I²C、UART、SPI、PWM 或 I²S，或启用 CSI 摄像头。
- [sysconfig.txt 配置参考](#system-configuration-sysconfig-reference) — 介绍 Mo62A 首次启动时从 sysconfig.txt 应用的所有设置，包括账号和密码、主机名、SSH 密钥、区域设置、时区、Wi-Fi 和以太网静态地址。
- [休眠、唤醒与看门狗](#system-configuration-sleep-and-wake) — 让 Mo62A 进入空闲挂起状态并使用带电池备份的 RTC 定时唤醒，了解不提供深度睡眠的原因和 PMIC 看门狗在休眠前后的行为。

### 存储与启动 {#system-configuration-storage-and-boot}

Mo62A 从 microSD 卡启动。启动 ROM 从卡上启动引导程序链，U-Boot 从 `BOOT` 分区读取文本配置，Linux 内核从同一张卡挂载 Debian 根文件系统。本页介绍分区布局、首次启动时的变化和选择其他启动项的方法。

!!! info "测试所用软件"
    本页在 **Mo62A 镜像 V1.1.0**（构建于 2026-08-19）上测试，系统为 Debian 13（Trixie），内核为 Linux 6.12.35，使用 32 GB microSD 卡。示例中的容量随卡而异。

#### 启动顺序 {#system-configuration-storage-and-boot--boot-sequence}

1. AM62A SoC 的启动绑带引脚将启动 ROM 配置为从 microSD 卡（MMC1，4 位）启动，以太网作为备用启动方式。板上没有 eMMC 或闪存，因此必须插卡。
2. 启动 ROM 加载 `tiboot3.bin` 以启动 SPL 引导链，接着从 `BOOT` 分区依次加载 `tispl.bin` 和 `u-boot.img`。
3. U-Boot 读取 `extlinux/extlinux.conf`，加载所选默认启动项的内核 `Image`、基础设备树和叠加文件。当前随附的配置未要求显示交互式菜单，请勿假定调试 UART 上会出现倒计时或编号菜单。
4. 内核将第三个分区挂载为 `/`，systemd 启动 Mo OS。

启动进度通过 [调试 UART](#getting-started-first-boot--serial-console) 以 115200 波特率输出。内核启动前 HDMI 无显示。

#### 分区布局 {#system-configuration-storage-and-boot--partition-layout}

烧录工具创建三个 MBR 分区。

| 分区 | 设备 | 文件系统 | 大小 | 卷标 | 内容 |
| --- | --- | --- | --- | --- | --- |
| 1 | `/dev/mmcblk1p1` | FAT32 | 255 MiB | `BOOT` | 引导程序、内核、设备树、启动菜单、`sysconfig.txt` |
| 2 | `/dev/mmcblk1p2` | swap | 4 GiB | `swap` | 交换空间 |
| 3 | `/dev/mmcblk1p3` | ext4 | 剩余空间 | `rootfs` | Debian 根文件系统 |

`BOOT` 中包含 `tiboot3.bin`、`tispl.bin`、`u-boot.img`、内核 `Image`、`ti/` 中的设备树和启动菜单 `extlinux/extlinux.conf`。系统运行时该分区挂载到 `/boot/firmware`，因此可以直接在 Mo OS 中编辑菜单和设备树。下方的终端输出展示了测试卡的布局，`/` 已扩展到卡的末尾。

```bash
lsblk -o NAME,SIZE,FSTYPE,LABEL,MOUNTPOINT /dev/mmcblk1
df -h / /boot/firmware
swapon --show
```

[![Mo62A 终端使用 lsblk 列出 microSD 卡的三个分区，使用 df 显示可用空间，并列出已启用的交换分区](images/mo62a-manual-726935c66d54b4cb.png)](images/mo62a-manual-726935c66d54b4cb.png)

#### 首次启动时的变化 {#system-configuration-storage-and-boot--what-the-first-boot-changes}

自 V1.1.3 起，首次上电时会先配置账号（`mo62a-enroll.service`），然后才启动网络。此过程创建登录账号，通过 `sysconfig.txt` 或串口控制台设置密码，从 `sysconfig.txt` 中移除密码，创建 SSH 主机密钥并重启板卡。详见[首次启动](#getting-started-first-boot--2-power-on-and-wait)。

重启后，Mo OS 会运行一次 `mo-62a-firstboot-install.service`，完成以下任务。

1. 安装镜像中随附但不属于基础系统的软件包。
2. 将根分区扩展到卡的末尾，在线扩展 ext4 文件系统。因此，32 GB 卡上约有 25 GB 可用于 `/`。
3. 处理 `BOOT` 分区中的 `sysconfig.txt`，然后删除该文件。删除文件无法安全擦除闪存介质上的数据，请在完成设置后更改所有临时密码。

板卡运行时，`BOOT` 分区挂载到 `/boot/firmware`，仅 root 可读。

出现登录界面并不代表首次启动的每一步都已完成。请检查服务状态、日志和实际设置。日志位于 `/var/log/mo-62a-firstboot-install.log` 和 `/var/log/mo-62a-auto-config.log`。各项设置详见[sysconfig.txt 配置参考](#system-configuration-sysconfig-reference)。

#### 启动项 {#system-configuration-storage-and-boot--boot-entries}

`BOOT` 分区上的 `extlinux/extlinux.conf` 文件为每个启动项提供一个 `label`，并通过 `default` 行指定 U-Boot 自动加载的启动项。各启动项加载相同的内核和基础设备树，区别仅在于用来启用 40 针排针外设或 CSI 摄像头的设备树叠加文件。

通过 `bootcfg` 工具列出启动项和当前默认项。

```bash
bootcfg list
bootcfg show
```

如需设置其他默认启动项，运行 `sudo bootcfg switch LABEL`。工具会将 `extlinux.conf` 备份到 `extlinux.conf.bak`，并在请求确认后立即重启。

[![Mo62A 终端使用 bootcfg 列出启动项，随后将默认项切换到 microSD-uart5 并重启](images/mo62a-manual-bcfaef59c2ca4335.png)](images/mo62a-manual-bcfaef59c2ca4335.png)

[设备树叠加](#system-configuration-device-tree-overlays)列出了镜像随附的启动项及其使用的引脚。可在运行中的系统上使用 `bootcfg`，也可在能读取 `BOOT` 分区的计算机上使用文本编辑器修改 `default` 行。较早的镜像可能会显示交互式 U-Boot 菜单。当前配置并不保证显示该菜单。

!!! note "注意"
    只有 `microSD-default` 启动项包含 CSI 摄像头叠加文件。使用 `microSD-uart5` 或 `microSD-spi0` 等外设启动项时不会启用摄像头。

#### 备份和克隆存储卡 {#system-configuration-storage-and-boot--back-up-and-clone-the-card}

可以在计算机上将整张卡复制为镜像。请先关闭板卡，将存储卡插入读卡器，再使用烧录时所用的工具，或在 Linux 上运行以下命令。

```bash
sudo dd if=/dev/sdX of=mo62a-backup.img bs=4M status=progress conv=fsync
```

请将 `/dev/sdX` 替换为读卡器的设备名。在另一块 Mo62A 上使用克隆卡启动时，主机名、账号和 SSH 主机密钥均保持不变。需要全新的设备身份时，请重新烧录镜像并使用 `sysconfig.txt`。

#### 故障排查 {#system-configuration-storage-and-boot--troubleshooting}

| 现象 | 检查内容 |
| --- | --- |
| 上电后调试 UART 无输出 | 请先检查供电、UART 适配器电压、接线、串口和 115200 8N1 设置。仅凭没有输出无法判断引导程序是否故障。重新插卡直至卡扣到位，检查 `BOOT` 分区是否包含 `tiboot3.bin`、`tispl.bin` 和 `u-boot.img`。如有疑问请重新烧录。 |
| U-Boot 启动后内核未启动 | 检查 `extlinux/extlinux.conf`，确认 `default` 标签存在，且指定的 `Image` 和设备树文件均在 `BOOT` 中。如果修改导致菜单损坏，请恢复 `extlinux.conf.bak`。 |
| 找不到 40 针排针上的外设 | 运行 `bootcfg show` 检查默认启动项是否包含所需的叠加文件。详见[设备树叠加](#system-configuration-device-tree-overlays)。 |
| 未检测到摄像头 | 当前启动项并非 `microSD-default`。请使用 `sudo bootcfg switch microSD-default` 切换回来。 |
| `/` 小于卡的容量 | 存在一定差异是正常的。BOOT 和 swap 会占用空间，标称的 GB 与 GiB 也不同。通过 `lsblk` 和 `df -h` 比较卡容量与分区布局。如果根分区之后仍有未使用的空间，考虑使用扩容脚本前先检查 `/var/log/mo-62a-firstboot-install.log`，并提前备份重要数据。 |
| 系统报告文件系统只读 | 查看 `findmnt /` 和 `sudo journalctl -k -b` 中是否有 I/O 或 ext4 错误。进一步写入前请先备份可读取的数据，检查供电和存储卡，必要时在另一套系统中离线修复文件系统。请勿强制切换为可写，也不要假定重启可以修复损坏。 |

#### 相关页面 {#system-configuration-storage-and-boot--related-pages}

- [设备树叠加](#system-configuration-device-tree-overlays)介绍镜像随附的启动项和叠加文件。
- [sysconfig.txt 配置参考](#system-configuration-sysconfig-reference)介绍所有首次启动设置。
- [安装操作系统](#getting-started-install-os)介绍镜像烧录。

### 设备树叠加 {#system-configuration-device-tree-overlays}

40 针排针的引脚既可用作普通 GPIO，也可用作 I²C、UART 或 SPI 等总线。启动时，U-Boot 将 **设备树叠加文件** 应用于基础设备树，由此确定启用的功能。Mo OS 为每项功能提供一个叠加文件，为每个叠加文件提供一个启动项。要启用总线，只需切换启动项并重启，无需编译内核或运行 `dtc`。

!!! info "测试所用软件"
    本页在 **Mo62A 镜像 V1.1.0**（构建于 2026-08-19）上测试，系统为 Debian 13（Trixie），内核为 Linux 6.12.35。

#### 启动项与叠加文件 {#system-configuration-device-tree-overlays--boot-entries-and-overlays}

`BOOT` 分区上 `extlinux/extlinux.conf` 中的每个启动项都会加载基础设备树 `ti/k3-am62a7-mo-62a.dtb` 和 `fdtoverlays` 行中指定的叠加文件。叠加文件名为 `ti/k3-am62a7-mo-62a-NAME.dtbo`，表中只显示 `NAME` 部分。镜像随附的启动项如下表所示。

| 启动项 | 叠加文件 | Linux 设备 | 排针引脚 |
| --- | --- | --- | --- |
| `microSD-default` | `cam-imx219` | CSI 摄像头 | 未预留的信号引脚用作 GPIO，27/28 脚用于摄像头 I²C，电源和地引脚不可用作 GPIO |
| `microSD-i2c0` | `exp-i2c0` | `/dev/i2c-3`（V1.1.2 及更早版本为 `/dev/i2c-0`） | 3（SDA）、5（SCL）— WKUP_I2C0 |
| `microSD-uart5` | `exp-uart5` | `/dev/ttyS3` | 8（TXD）、10（RXD）— UART5 |
| `microSD-spi0` | `exp-spi0` | SPI0 总线 | 19（MOSI）、21（MISO）、23（CLK）、24（CS0）、26（CS1） |
| `microSD-ehrpwm0` | `exp-ehrpwm0` | 位于 `23000000.pwm` 的 EHRPWM0 | 33（EHRPWM0_A）、32（EHRPWM0_B） |
| `microSD-audio` | `exp-audio` | WM8960 声卡 | 3、5（I²C 控制），12、35、38、40（I²S） |

只有 `microSD-default` 加载摄像头叠加文件。外设启动项不会启用 CSI 摄像头。所有启动项均为摄像头 I²C 总线预留 27 和 28 脚，请勿将其用作 GPIO 输出。`BOOT/ti/` 中还提供了一个组合叠加文件 `k3-am62a7-mo-62a-exp-periph.dtbo`，可以同时启用上述所有总线，但没有独立启动项，详见[添加自定义启动项](#system-configuration-device-tree-overlays--add-your-own-entry)。

引脚编号、信号名称和 GPIO 线路编号见[硬件接口](#hardware-development-hardware-interfaces--expansion-header)。

#### 选择启动项 {#system-configuration-device-tree-overlays--select-an-entry}

在 Mo OS 中切换默认启动项并重启。

```bash
bootcfg list
sudo bootcfg switch microSD-uart5
```

`bootcfg switch` 请求确认后立即重启。重启后检查当前生效的启动项，确认运行中的设备树已启用对应外设节点。UART5 的节点为 `serial@2850000`，其 `status` 在默认启动项中为 `disabled`，在 `microSD-uart5` 中为 `okay`。

```bash
bootcfg show
tr -d '\0' < /proc/device-tree/bus@f0000/serial@2850000/status; echo
ls -l /dev/ttyS3
```

[![Mo62A 重启进入 microSD-uart5 后的终端，bootcfg show 显示启动项，UART5 设备树节点状态为 okay，/dev/ttyS3 存在](images/mo62a-manual-54b0f216df1a2d90.png)](images/mo62a-manual-54b0f216df1a2d90.png)

要恢复摄像头和全 GPIO 配置，请运行 `sudo bootcfg switch microSD-default`。

常规启动项选择请使用 `bootcfg`。旧版镜像可能会在 [调试 UART](#low-level-development-serial-console) 上显示带编号的 U-Boot 菜单，但当前随附的配置直接选择默认项，请勿依赖交互式菜单。

#### 添加自定义启动项 {#system-configuration-device-tree-overlays--add-your-own-entry}

启动配置使用文本文件。若需新增一个启动项，例如同时加载摄像头和 I²C 叠加文件的启动项，请复制 `/boot/firmware/extlinux/extlinux.conf` 中已有的配置块，指定新的 `label` 并用空格分隔列出各叠加文件。

```text
label microSD-cam-i2c0
  append console=ttyS2,115200n8 earlycon=ns16550a,mmio32,0x02800000 root=/dev/mmcblk1p3 rw rootfstype=ext4 rootwait loglevel=7
  kernel /Image
  fdt    /ti/k3-am62a7-mo-62a.dtb
  fdtoverlays /ti/k3-am62a7-mo-62a-cam-imx219.dtbo /ti/k3-am62a7-mo-62a-exp-i2c0.dtbo
```

然后用 `sudo bootcfg switch microSD-cam-i2c0` 选择该启动项。请保持 `append`、`kernel` 和 `fdt` 行与随附的启动项一致，仅组合使用不同引脚的叠加文件。占用同一组引脚的叠加文件（如 `exp-i2c0` 和 `exp-audio`）不能同时加载。

!!! warning "警告"
    `extlinux.conf` 中的输入错误可能导致板卡无法启动。请在文件中保留原始启动项，注意 `bootcfg switch` 会在 `extlinux.conf.bak` 中留下备份。若板卡无法启动，请在计算机上挂载 `BOOT` 分区并恢复文件。

#### 编译自定义叠加文件 {#system-configuration-device-tree-overlays--build-a-custom-overlay}

叠加文件源码（`.dtso`）与基础设备树位于 Mo62A 仓库的 `board-support/ti-linux-kernel-6.12.35+git-ti-rt/arch/arm64/boot/dts/ti/` 目录下。使用内核的 `make linux-dtbs` 目标编译，将生成的 `.dtbo` 复制到 `BOOT/ti/`，并在启动项中引用。已知的叠加文件问题见[从源码构建](#low-level-development-build-from-source)和[SDK README](https://github.com/inhandnet/Mo62A#47-known-dts-and-overlay-issues)。

#### 故障排查 {#system-configuration-device-tree-overlays--troubleshooting}

| 现象 | 检查内容 |
| --- | --- |
| 切换后找不到总线设备 | 运行 `bootcfg show` 确认启动项已生效。切换操作在随后的重启完成后才生效。 |
| 摄像头停止工作 | 当前启动项并非 `microSD-default`，后者是随附启动项中唯一包含摄像头叠加文件的启动项。请切换回来，或新增一个同时列出两个叠加文件的启动项。 |
| 编辑 `extlinux.conf` 后无法启动 | 关机后在计算机上挂载卡的 `BOOT` 分区，恢复已保存的配置。请勿假定此镜像会显示恢复菜单。 |
| I²C 总线编号与旧指南不同 | 从镜像 V1.1.3 起，各启动项均采用固定编号。`i2c-0` 到 `i2c-2` 是板载总线（27/28 脚上的摄像头总线为 `i2c-2`），`i2c-3` 是 3/5 脚上的 WKUP_I2C0，`i2c-4` 是 PMIC 看门狗总线。在 V1.1.2 及更早版本中，`exp-i2c0` 和 `exp-audio` 将 WKUP_I2C0 设为 `/dev/i2c-0`，板载总线编号均加一。 |

#### 相关页面 {#system-configuration-device-tree-overlays--related-pages}

- [存储与启动](#system-configuration-storage-and-boot)介绍 `BOOT` 分区和 `bootcfg`。
- [硬件接口](#hardware-development-hardware-interfaces)介绍排针引脚分配和 GPIO 线路编号。
- [GPIO 与外设](#application-development-gpio-and-peripherals)介绍如何在程序中使用各条总线。

### sysconfig.txt 配置参考 {#system-configuration-sysconfig-reference}

`sysconfig.txt` 是新烧录的卡上 `BOOT` 分区中的纯文本文件。首次启动时，Mo OS 先设置账号密码并从文件中移除密码，随后重启，应用其他设置并删除该文件。这是系统随附的首次启动预配置流程，之后请使用[用户与安全设置](#mo-os-users-and-security)和[网络](#mo-os-network)中介绍的常规 Mo OS 工具。

!!! info "测试所用软件"
    本页介绍 **Mo62A 镜像 V1.1.3** 随附的文件，已对照镜像源码并在搭载 V1.1.3 候选发布版的板卡上核实。V1.1.1 及更早版本的镜像提供公开的默认密码和 root 设置，V1.1.3 已移除这些内容。当前模板为 Mo62A 仓库中的 [`bin/sysconfig.txt`](https://github.com/inhandnet/Mo62A/blob/HEAD/bin/sysconfig.txt)。

#### 文件格式 {#system-configuration-sysconfig-reference--file-format}

- 每行一项设置，格式为 `key=value`。首个 `=` 后的所有内容均属于值，因此密码可以包含空格或符号。请勿添加引号。
- 以 `#` 开头的行会被忽略。移除 `#` 即可启用设置。
- 可在任意计算机上编辑文件。烧录后，`BOOT` 分区会显示为可移动驱动器。详见[预配置板卡](#getting-started-install-os--3-pre-configure-the-board)。
- 未知的键会被忽略。键或值前的空格会被移除，使用 Windows 换行符保存的文件也可接受。

#### Settings（设置） {#system-configuration-sysconfig-reference--settings}

##### 登录账号 {#system-configuration-sysconfig-reference--login-account}

| 键 | 默认值 | 含义 |
| --- | --- | --- |
| `user_name` | `debian`（启用） | 要创建的账号，最多 31 个字符，可使用小写字母、数字、`_` 和 `-`，必须以字母开头，不能为 `root`。该账号会加入 `sudo` 组，使用 `sudo` 时需要输入该账号的密码。 |
| `user_password` | 关闭 | 该账号的密码。没有默认值，请在此设置或在首次启动时通过串口控制台输入。密码至少 12 个字符，包含小写字母、大写字母、数字、其他字符中的至少三类。相同字符不得连续出现超过三次，不能使用常见字典词。设置后会从文件中移除密码。 |
| `user_realname` | 关闭 | 桌面显示的全名。默认为用户名。 |
| `user_shell` | 关闭（`bash`） | 登录 Shell，可选 `bash` 或 `zsh`。若指定的 Shell 不可用，则回退至 `bash`。 |
| `user_ssh_key` | 关闭 | 一整行 OpenSSH 公钥，安装到该账号的 `~/.ssh/authorized_keys` 中。不接受 URL，无效的公钥行不会被安装。 |

该账号还会加入 `audio`、`video`、`render`、`input`、`plugdev`、`netdev`、`bluetooth`、`dialout`、`gpio` 和 `i2c` 组。

##### root 账号 {#system-configuration-sysconfig-reference--root-account}

`root` 账号保持锁定，无法通过 SSH 登录。请在登录账号下使用 `sudo`。V1.1.3 不再支持 `root_password` 和 `root_ssh_key`。如果文件中包含这些设置，将被忽略并随 `user_password` 一起移除。

##### 主机名 {#system-configuration-sysconfig-reference--host-name}

| 键 | 默认值 | 含义 |
| --- | --- | --- |
| `hostname` | 关闭（`Mo62A`） | 板卡主机名，同时以 `HOSTNAME.local` 的形式在本地网络中通告。 |

##### 区域设置与时区 {#system-configuration-sysconfig-reference--locale-and-time-zone}

| 键 | 默认值 | 含义 |
| --- | --- | --- |
| `locale` | 关闭（`en_US.UTF-8`） | 系统区域设置，例如 `en_US.UTF-8` 或 `de_DE.UTF-8`。所选区域必须列在 `/etc/locale.gen` 中。 |
| `timezone` | 关闭（`Etc/UTC`） | 系统列表中的时区名称，例如 `Europe/Berlin` 或 `Asia/Shanghai`。 |

##### Wi-Fi {#system-configuration-sysconfig-reference--wi-fi}

| 键 | 默认值 | 含义 |
| --- | --- | --- |
| `wifi_ssid` | 关闭 | 首次启动时要加入的网络名称。 |
| `wifi_password` | 关闭 | 该网络的密码。设置 `wifi_ssid` 后必须提供此项，否则会跳过 Wi-Fi 配置。 |
| `wifi_country` | 关闭（`CN`） | 由两个字母组成的监管域代码，例如 `CN`、`US` 或 `DE`。 |

连接会保存为名为 `WiFi-SSID` 的 NetworkManager 配置，后续启动时自动重连。

##### 以太网静态地址 {#system-configuration-sysconfig-reference--static-ethernet-address}

| 键 | 默认值 | 含义 |
| --- | --- | --- |
| `static_ip` | 关闭（DHCP） | 有线网口的 IPv4 地址。设置此项后，网口从 DHCP 切换到静态地址。 |
| `static_mask` | 关闭 | 子网掩码，可以是 `24` 等前缀长度，也可以是 `255.255.255.0` 等点分形式。 |
| `static_gateway` | 关闭 | 默认网关。 |
| `static_dns` | 关闭 | DNS 服务器地址。 |

#### 示例 {#system-configuration-sysconfig-reference--example}

以下示例文件创建支持密钥登录的个人账号，设置板卡主机名和时区。

```ini
user_name=alice
user_password=REPLACE_WITH_YOUR_VALUE
user_realname=Alice Example
user_ssh_key=ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAA... alice@workstation
hostname=mo62a-lab
timezone=Europe/Berlin
```

#### 检查已应用的设置 {#system-configuration-sysconfig-reference--check-what-was-applied}

重启后，首次启动程序会写入 `/var/log/mo-62a-auto-config.log`。请查看是否有报错，并核对实际创建的账号、网络连接和系统设置。仅凭最后的文件移除消息无法证明所有请求的设置均已成功应用。下文节选自设置了 `user_name`、`hostname` 和 `user_ssh_key` 的 V1.1.3 候选发布版板卡的日志。

```text
[mo-62a-config] Starting (2026-12-11T02:32:31+00:00); config=/boot/firmware/sysconfig.txt
[mo-62a-config] Parsed 3 active setting(s)
[mo-62a-config] Setting hostname to mo62a-lab
usermod: no changes
[mo-62a-config] Adding debian to device groups: audio,video,render,input,plugdev,netdev,bluetooth,dialout,gpio,i2c
[mo-62a-config]   installed SSH key -> /home/debian/.ssh/authorized_keys
[mo-62a-config] Config applied and /boot/firmware/sysconfig.txt removed (2026-12-11T02:32:32+00:00)
```

节选中的主机名已替换为 `mo62a-lab`。密码行在账号配置阶段已移除，因此只统计了三项设置。删除 `sysconfig.txt` 无法从闪存介质上安全擦除该文件此前的内容。请使用临时密码进行设置，完成后更改密码，并避免保留包含凭据的副本。首次启动后，`ls /boot/firmware/sysconfig.txt` 会报告文件已不存在。要应用新的 `sysconfig.txt`，请重新烧录存储卡。后续启动不会重新读取这些设置。

#### 故障排查 {#system-configuration-sysconfig-reference--troubleshooting}

| 现象 | 检查内容 |
| --- | --- |
| 首次上电后网络上找不到板卡 | 由于缺少 `user_password` 或该值被拒绝，账号配置程序正在等待从串口控制台输入密码。请连接[串口控制台](#low-level-development-serial-console)并设置密码。 |
| 无法使用所选密码登录 | 确认该行未包含引号或尾随空格。输错五次密码后，密码登录会被锁定 10 分钟。管理员可通过 `sudo passwd USERNAME` 重置密码。 |
| Wi-Fi 未连接 | 设置 `wifi_ssid` 时必须提供 `wifi_password`。请检查 SSID 拼写和国家代码，再按[网络](#mo-os-network--wi-fi)中的说明手动连接。 |
| SSH 密钥未安装 | 设置值必须是一整行公钥，不接受 URL。之后可使用 `ssh-copy-id` 安装，详见[远程访问](#mo-os-remote-access--use-ssh-keys)。 |
| 文件仍留在卡上 | 首次启动流程未完成。请检查 `/var/log/mo-62a-firstboot-install.log`。 |

#### 相关页面 {#system-configuration-sysconfig-reference--related-pages}

- [安装操作系统](#getting-started-install-os)介绍如何烧录镜像和编辑文件。
- [存储与启动](#system-configuration-storage-and-boot)介绍首次启动时还会执行的操作。
- [用户与安全设置](#mo-os-users-and-security)介绍之后如何更改账号和密码。

### 休眠、唤醒与看门狗 {#system-configuration-sleep-and-wake}

Mo62A 可通过 **空闲挂起（suspend-to-idle）** 挂起到内存。系统冻结进程，挂起设备，处理器内核进入空闲状态，内存保留内容。板卡唤醒后可从暂停处继续运行，无需重新启动。板载带电池备份的 RTC 可定时唤醒板卡。系统不提供 AM62A 的深度睡眠（Deep Sleep）模式，原因见[为什么不提供深度睡眠](#system-configuration-sleep-and-wake--why-not-deep-sleep)。自 **V1.1.3** 起，镜像还启用了 PMIC 看门狗，系统无响应时会复位板卡。板卡休眠期间看门狗暂停工作。

!!! info "测试所用软件"
    2026 年 12 月在一块使用 V1.1.3 内核的 Mo62A 上测试了 19 轮 30 秒的空闲挂起，每轮都由外部 RTC 闹钟唤醒，均未在预定时间前唤醒。唤醒后，摄像头演示、VPAC 缩放流水线和 C7x 上的 AI 推理均能工作。

#### 休眠状态 {#system-configuration-sleep-and-wake--sleep-state}

`/sys/power/state` 列出内核提供的状态，`/sys/power/mem_sleep` 列出 `mem` 所使用的具体模式。在 Mo62A 上，`mem` 和 `freeze` 均选择空闲挂起。

```bash
cat /sys/power/state      # freeze mem
cat /sys/power/mem_sleep  # [s2idle]
```

空闲挂起时，进程冻结，设备挂起，SoC 保持供电，处理器内核空闲。此状态下板卡功耗约为 1.79 W，无负载空闲时约为 3.6 W。测量条件和读数见[功耗与散热](#hardware-development-power-and-thermal--low-power-states)。

#### 定时休眠 {#system-configuration-sleep-and-wake--sleep-for-a-set-time}

`rtc0` 是带电池备份的 PCF85263 RTC。`rtcwake` 设置其闹钟并挂起板卡，板卡恢复后命令返回。

```bash
sudo rtcwake -d rtc0 -m mem -s 60
```

`-s 60` 将闹钟设为命令启动后 60 秒触发。冻结进程和挂起设备需要占用部分时间，板卡实际休眠时间略少于 60 秒。测试中，`rtcwake` 在预定时间后 1–2 秒返回。

板卡恢复后，确认是否由 RTC 闹钟唤醒。

```bash
cat /sys/power/pm_wakeup_irq
grep pcf85363 /proc/interrupts
```

第一条命令输出结束上次休眠的中断号。如果与第二条命令输出中第一列的编号一致，则为 RTC 闹钟唤醒。RTC 驱动名为 `pcf85363`，该驱动也支持 PCF85263。`cat /sys/power/suspend_stats/success` 记录已完成的挂起与恢复周期数。

##### 防止其他设备唤醒板卡 {#system-configuration-sleep-and-wake--keep-other-devices-from-waking-the-board}

USB 键盘、鼠标和 USB 控制器默认均可唤醒板卡，按键或移动鼠标可能导致提前唤醒。如需仅依靠 RTC 闹钟唤醒，请在休眠前列出已启用的唤醒源，并禁用其中的 USB 唤醒源。

```bash
for f in $(find /sys/devices -path '*/power/wakeup'); do
  [ "$(cat "$f")" = enabled ] && echo "${f%/power/wakeup}"
done
for f in /sys/bus/usb/devices/*/power/wakeup /sys/devices/platform/bus@f0000/f9*0000.dwc3-usb/power/wakeup; do
  echo disabled | sudo tee "$f" >/dev/null
done
```

此设置在下次启动时失效。本页所有测试均通过此方法禁用了 USB 唤醒源，未测试通过 USB 设备唤醒板卡。

#### 唤醒后的变化 {#system-configuration-sleep-and-wake--what-changes-after-wake-up}

- 设备依次恢复（`/sys/power/pm_async` 为 `0`），因此恢复顺序固定。从唤醒到 `PM: suspend exit` 约需 1.2–1.3 秒。
- 以太网链路会自行恢复。测试中，协商速率为 1 Gb/s 时，链路在 `PM: suspend exit` 后 2–7 秒恢复。如果只协商到 100 Mb/s，则需 12–20 秒。测试台上开机时也有协商到较低速率的情况。部分周期中，链路恢复后还会断开再重连，之后才保持稳定。网络应用应在首次失败后重试。
- USB 设备会复位，并可能重新枚举，设备名可能因此改变。
- 休眠前会停止 C7x DSP 和 MCU R5F，恢复时重新启动其固件。通过 RPMsg 与其通信的应用必须重新连接。唤醒后，摄像头演示、VPAC 缩放流水线和 C7x 上的 AI 推理均能正常工作。
- HDMI 输出恢复到之前的模式。

#### microSD 卡速度 {#system-configuration-sleep-and-wake--microsd-card-speed}

自 V1.1.3 起，存放根文件系统的 microSD 卡运行在 3.3 V 高速模式（50 MHz）。该设置在候选发布版测试深度睡眠时引入。在 1.8 V UHS 模式下，深度睡眠后重新初始化存储卡时可能导致板卡卡死。V1.1.3 保留了此设置，尚未测试 UHS 模式与空闲挂起的组合。UHS-I 卡可在此模式下以较低的传输速率工作。测试卡的顺序读取速度（512 MiB，直接 I/O）为 21.8–23.7 MB/s，写入速度（256 MiB，已刷盘）为 18.3–18.7 MB/s。

#### PMIC 看门狗 {#system-configuration-sleep-and-wake--pmic-watchdog}

TPS65931211 PMIC 的看门狗使用独立 I²C 总线（`/dev/i2c-4`）。systemd 向 `/dev/watchdog-pmic` 喂狗时，`tps6594_qa_wdt` 驱动应答 PMIC。如果 systemd 连续 60 秒无响应，PMIC 将复位板卡。

```bash
systemctl show -p RuntimeWatchdogUSec -p WatchdogDevice
w=/sys/class/watchdog/$(basename "$(readlink -f /dev/watchdog-pmic)")
cat $w/identity $w/state $w/timeout $w/bootstatus
```

- **休眠期间**，驱动在系统挂起前将看门狗恢复到保持状态，用户空间恢复后再启动看门狗。如果系统在这两者之间卡死，看门狗无法检测到。
- **看门狗复位后**，下次启动时会报告此次复位。`dmesg | grep tps6594-qa-wdt` 显示 `previous reset was caused by the PMIC watchdog`，`bootstatus` 的值为 `32`（卡复位）。在 V1.1.3 候选发布版测试中，板卡在最后一次喂狗后 62.6 秒复位。
- 如需**关闭看门狗**，请添加 systemd 附加配置文件并重新执行 systemd，此时 `state` 的读数为 `inactive`。若要重新启用看门狗，请删除该文件并再次运行 `daemon-reexec`。

```bash
sudo mkdir -p /etc/systemd/system.conf.d
printf '[Manager]\nRuntimeWatchdogSec=0\n' | sudo tee /etc/systemd/system.conf.d/90-watchdog-off.conf
sudo systemctl daemon-reexec
```

未测试 60 秒以外的超时值。

#### 为什么不提供深度睡眠 {#system-configuration-sleep-and-wake--why-not-deep-sleep}

AM62A 的深度睡眠模式关闭含 Cortex-A53 内核的主电源域，内存保持自刷新。使用 V1.1.3 候选发布版时，板卡深度睡眠功耗约为 0.28 W。已发布的 Mo62A 镜像未提供此模式，因为从深度睡眠恢复后摄像头和 AI 流水线会停止工作，具体原因如下。

- Mo62A 的设备管理器 R5F（DM R5F）运行 TI 的 Edge AI 固件。除管理 SoC 的电源和资源外，该固件还运行视觉预处理加速器（VPAC）的驱动。摄像头演示和 `tiovxmultiscaler` 等 TIOVX GStreamer 元件会用到 VPAC。
- 候选发布版经历一次深度睡眠后，设备管理器在执行首个 VPAC 作业后停止响应。对它的请求超时，连接 PMIC、RTC 和 EEPROM 的 I²C 总线以及音频控制器均无法正常工作，直至板卡断电。主电源域保持供电的空闲挂起模式通过了同样的测试。
- TI 文档说明了这一限制。[DM R5F 的 MCU+ SDK 指南](https://software-dl.ti.com/mcu-plus-sdk/esd/AM62AX/11_01_00_16/exports/docs/api_guide_am62ax/DEVELOP_AND_DEBUG_DMR5.html) 指出，当 DM R5F 还运行通用应用时，不支持深度睡眠，因为其使用的外设上下文会丢失。在[E2E 讨论帖 1466101](https://e2e.ti.com/support/processors-group/processors/f/processors-forum/1466101/processor-sdk-am62a-deep-sleep-error-on-linux-sdk-10-01-00-05)中，TI 工程师答复称 Edge AI Linux 镜像不支持低功耗模式，原因是设备管理器固件和 Linux 无法挂起和恢复 C7x 或 VPAC。

因此，V1.1.3 内核不使用 PSCI 系统挂起调用（内核选项 `CONFIG_ARM_PSCI_NO_SYSTEM_SUSPEND`），`mem` 选择空闲挂起模式。

#### 限制 {#system-configuration-sleep-and-wake--limitations}

- 只测试了外部 RTC 唤醒。
- 只测试了 30 秒的休眠，尚未测试更长时间。
- 未提供 AM62A 的 Deep Sleep、I/O Only Plus DDR 和 Partial I/O 模式。
- MCU R5F 默认运行 [MCU 控制台](#real-time-cores-mcu-console) 固件。启动时与 DM R5F 和 C7x 同步的固件（如 TI 回显示例）会在板卡开机后的第五次启动时停止响应。加载此类固件时，经过四轮挂起与恢复后，空闲挂起请求将被拒绝。详见[已知问题](#real-time-cores-examples--the-ti-echo-example-hangs-after-repeated-reloads)。
- TI 的 Processor SDK 文档指出，其实时 Linux 内核不支持低功耗模式。Mo62A 镜像使用启用了挂起功能的实时内核，已通过上述测试，未接受 TI 的测试。

#### 相关页面 {#system-configuration-sleep-and-wake--related-pages}

- [功耗与散热](#hardware-development-power-and-thermal)介绍额定供电参数和实测功耗。
- [存储与启动](#system-configuration-storage-and-boot)介绍 microSD 卡布局和启动项。
- [设备树叠加](#system-configuration-device-tree-overlays)介绍自 V1.1.3 起固定的 I²C 总线编号。
- [实时核](#real-time-cores)介绍 MCU R5F 固件。

## 应用部署 — Mo 62A {#application-deployment}

本节介绍如何在 Mo 62A 上部署应用，包括运行 Docker 容器、安装合作伙伴应用，以及查看板卡上已完成的测试。

### 发布包、源码和实测结果 {#application-deployment--release-package-source-code-and-measured-results}

[Mo 62A V1.1.3 发布版](https://github.com/inhandnet/Mo62A/releases/tag/V1.1.3)提供两份清单，区分随版本交付的内容、可获取的源码和实际测量的项目。

实测检查在 V1.1.3-rc6 镜像以及 rc6 根文件系统与本地编译的相同补丁内核的组合上执行。

| 范围 | 状态 |
| --- | --- |
| 发布包（`release.json`） | 随 V1.1.3 发布版交付 |
| 源码（mo-examples V1.0.2） | 提供 8 个示例的源码，V1.1.3 检查未覆盖全部示例 |
| 实测检查（`validation.json`） | 共 33 项检查，28 项通过，5 项跳过。已跳过 image-flash（将镜像写入 microSD 卡并从中启动），image-static 已通过 |

!!! note "注意"
    提供源码并不代表通过测试。`validation.json` 中的实测结果包含 MCU 控制台固件启动和停止检查。

有关这些结果对应的软件测试流程，请参阅[Mo62A 软件兼容性](#application-deployment-works-with-mo62a)页面。

- [容器](#application-deployment-containers) — 在 Mo62A 上运行 Docker 容器和 Docker Compose 服务，了解预装的 Docker Engine、首个容器的运行、随板卡启动的 Web 服务、硬件访问和故障排查。
- [合作伙伴应用](#application-deployment-partner-applications) — Mo62A 上可直接使用的应用，包括逐步验证过的容器版 Node-RED，以及其他生态应用的状态。
- [Mo62A 软件兼容性](#application-deployment-works-with-mo62a) — 用于 Mo62A 开发的已测软件流程和待评估的集成选项。

### 容器 {#application-deployment-containers}

Mo OS 集成 Docker Engine 和 Docker Compose，打包为容器的应用无需额外安装即可在 Mo62A 上运行。本页介绍预装版本，演示运行首个容器、部署随板卡重启的 Web 服务，并说明容器如何访问板卡硬件。

!!! info "测试所用软件"
    本页在 **Mo62A 镜像 V1.1.0**（构建于 2026-08-19）上测试，使用 Debian 13 提供的 Docker Engine 26.1.5 和 Docker Compose 2.26.1。板卡需要接入互联网才能从镜像仓库拉取镜像。

#### 预装内容 {#application-deployment-containers--what-is-included}

| 组件 | 软件包 | 说明 |
| --- | --- | --- |
| Docker Engine 26.1 | `docker.io` | `docker` 服务已启用，随系统启动。 |
| Docker Compose 2.26 | `docker-compose` | 使用方式为 `docker compose`。 |
| Buildx | `docker-buildx` | 通过 `docker buildx` 在板卡上构建镜像。 |
| containerd | `containerd` | Docker 使用的容器运行时。 |

Mo62A 是 Arm 64 位（`arm64`，也称 `aarch64`）系统，请拉取提供 `arm64` 版本的镜像。Docker Hub 上大多数官方镜像都提供该版本。仅为 `amd64` 构建的镜像无法运行。

存储驱动为 microSD 卡上的 `overlay2`，已启用使用 systemd 驱动的 cgroup v2。镜像层和容器数据占用根文件系统的可用空间，可使用 `df -h /` 检查。

#### 运行首个容器 {#application-deployment-containers--run-your-first-container}

执行 Docker 命令需要 root 权限或 `docker` 组成员身份。示例使用 `sudo`。

```bash
docker --version && docker compose version
sudo docker run --rm hello-world
```

首次运行时，`docker run` 拉取镜像、启动容器并打印输出，指定 `--rm` 后会在容器退出时删除容器。输出消息确认客户端、守护进程和镜像仓库连接均正常，并已选择 `arm64` 版本。

[![Mo62A 终端显示 Docker 和 Compose 版本以及 docker run hello-world 的输出](images/mo62a-manual-0373e4a9c27eae1b.png)](images/mo62a-manual-0373e4a9c27eae1b.png)

要让用户无需 `sudo` 即可运行 Docker，请将账号加入 `docker` 组，然后重新登录。

```bash
sudo usermod -aG docker USERNAME
```

由于容器可以挂载主机上的任意路径，加入 `docker` 组就相当于在板卡上拥有 root 权限。请按[用户与安全设置](#mo-os-users-and-security--add-users-and-grant-permissions)中的说明，仅对可信账号授予此权限。

#### 使用 Docker Compose 运行服务 {#application-deployment-containers--run-a-service-with-docker-compose}

Compose 在 `compose.yaml` 文件中描述一项或多项服务，并使其持续运行。以下示例通过 nginx 在 8080 端口提供静态页面，并在板卡重启时重新启动容器。

```bash
mkdir -p ~/web/html && cd ~/web
printf '<h1>Served from Mo62A</h1>\n' > html/index.html
cat > compose.yaml <<'EOF'
services:
  web:
    image: nginx:alpine
    ports:
      - "8080:80"
    volumes:
      - ./html:/usr/share/nginx/html:ro
    restart: unless-stopped
EOF
sudo docker compose up -d
sudo docker compose ps
curl -s http://localhost:8080
```

[![Mo62A 终端为 nginx 创建 compose.yaml，通过 docker compose up 启动服务，列出服务并使用 curl 获取页面](images/mo62a-manual-c5af7804cf5646c1.png)](images/mo62a-manual-c5af7804cf5646c1.png)

`ports` 将容器内的 80 端口发布到板卡的 8080 端口，`volumes` 使容器能访问 `html` 目录，`restart: unless-stopped` 使 Docker 在开机时重新启动服务，直至手动将其停止。在同一网络的另一台计算机上打开 `http://BOARD_HOSTNAME.local:8080/`。

[![计算机终端通过 curl 获取 Mo62A 上的容器提供的 nginx 页面](images/mo62a-manual-315d2350d9522ad4.png)](images/mo62a-manual-315d2350d9522ad4.png)

以下常用 Compose 命令请在 `compose.yaml` 所在目录中运行。

```bash
sudo docker compose logs -f        # follow the service logs
sudo docker compose pull && sudo docker compose up -d   # update to a newer image
sudo docker compose down           # stop and remove the containers
```

整个网络都可以访问已发布的端口。Docker 自行管理这些端口的包过滤规则，因此板卡上的[nftables 规则](#mo-os-users-and-security--enable-a-firewall)不会阻止访问已发布的容器端口。

#### 将数据保存在容器外 {#application-deployment-containers--keep-data-outside-the-container}

重新创建容器时，写在容器内部的所有内容都会丢失。请像 nginx 示例一样将应用数据存入绑定挂载的目录，也可以存入命名卷。

```bash
sudo docker volume create app_data
sudo docker run -d --name app -v app_data:/data IMAGE
```

命名卷位于 microSD 卡的 `/var/lib/docker/volumes/` 下。请将其纳入备份，也可改为绑定挂载 `/home` 下的目录，以普通文件形式访问数据。

#### 允许容器访问硬件 {#application-deployment-containers--give-a-container-access-to-hardware}

默认情况下，容器看不到板卡上的设备。使用 `--device` 传入容器所需的设备文件。如果镜像不以 root 身份运行，还要将容器用户加入对应的组。

```bash
sudo docker run --rm -it --device /dev/ttyS3 --group-add dialout debian:trixie-slim bash
```

同样的方法适用于 `/dev/i2c-*`、`/dev/spidev*`、`/dev/gpiochip*` 和 USB 摄像头（`/dev/video*`）。实际有哪些设备取决于所选的[启动项](#system-configuration-device-tree-overlays)。请避免使用 `--privileged`，该选项会暴露所有设备并关闭大多数隔离机制。

驱动 C7x 加速器的 TI Edge AI 运行时需要 `/dev/dma_heap`、`/dev/rpmsg*`、`/dev/mem` 以及 Mo OS 镜像中的 TI 库，测试镜像以 root 身份运行 AI 演示。本页未涵盖在容器内运行加速推理。请按[AI 开发](#application-development-ai)中的说明在主机上运行 AI 工作负载，使用容器运行相关应用逻辑。

#### 在板卡上构建镜像 {#application-deployment-containers--build-an-image-on-the-board}

Docker Buildx 可直接在 Mo62A 上构建 `arm64` 镜像，无需交叉编译。

```bash
sudo docker buildx build -t myapp:latest .
```

构建过程会与应用争用 CPU、内存和 microSD 吞吐量。对于较大的项目，请在计算机上用 `docker buildx build --platform linux/arm64` 构建，再通过 `docker save` 和 `docker load` 复制镜像，或将其推送到镜像仓库。

#### 故障排查 {#application-deployment-containers--troubleshooting}

| 现象 | 检查内容 |
| --- | --- |
| 访问 Docker 套接字时权限被拒绝 | 消息以 `connect to the Docker daemon socket` 结尾。请使用 `sudo`，或将用户加入 `docker` 组后重新登录。 |
| 守护进程未运行 | 出现 `Cannot connect to the Docker daemon`。使用 `systemctl status docker --no-pager` 检查服务，并通过 `sudo systemctl start docker` 启动服务。 |
| 拉取镜像超时 | 板卡无法访问镜像仓库。请用 `curl -I https://registry-1.docker.io/v2/` 检查互联网连接和 DNS。如使用代理，在 `docker.service` 的附加配置文件中设置代理。 |
| 没有 `arm64` 版本的镜像 | 出现 `no matching manifest for linux/arm64`，说明镜像没有 Arm 64 位版本。请选择多架构镜像或自行构建。 |
| 已发布的端口无法访问 | 通过 `sudo docker compose ps` 检查端口映射，并确认板卡上没有其他服务占用该端口（`ss -ltn`）。 |
| 容器无法打开设备 | 通过 `--device` 传入设备，用 `ls -l /dev/DEVICE` 查看设备的所属组，确认当前启动项中存在该设备。 |
| 根文件系统已满 | 通过 `sudo docker system prune` 移除未使用的镜像和容器，用绑定挂载的方式保存大容量数据，方便自行管理。 |

#### 相关页面 {#application-deployment-containers--related-pages}

- [合作伙伴应用](#application-deployment-partner-applications)介绍可在容器中运行的现成应用。
- [用户与安全设置](#mo-os-users-and-security)介绍 `docker` 组和防火墙。
- [存储与启动](#system-configuration-storage-and-boot)介绍 microSD 卡可用空间。

### 合作伙伴应用 {#application-deployment-partner-applications}

本页汇集 Mo 生态应用的部署指南。只有在使用指定镜像的 Mo62A 上实际运行过相应应用后，才会添加指南。合作伙伴及集成状态概览见[Mo62A 软件兼容性](#application-deployment-works-with-mo62a)。

!!! info "测试所用软件"
    Node-RED 在 **Mo62A 镜像 V1.1.0**（构建于 2026-08-19）上使用 `nodered/node-red` 容器镜像和 Docker Engine 26.1 进行测试。下表中其他应用尚未在 Mo62A 上验证。

#### 状态 {#application-deployment-partner-applications--status}

| 应用 | 用途 | 在 Mo62A 上的状态 |
| --- | --- | --- |
| [Node-RED](#application-deployment-partner-applications--node-red) | 基于流程的自动化和仪表板 | 已在容器中测试，指南见下文 |
| Frigate | 支持目标检测的网络录像机 | 尚未验证，Frigate 不支持在 C7x 上加速检测 |
| Mender | 空中更新（OTA） | 尚未验证 |
| Viam | 机器人平台 | 尚未验证 |

#### Node-RED {#application-deployment-partner-applications--node-red}

Node-RED 在 Mo62A 的容器中运行良好。以下步骤将流程存入命名卷，使其在升级容器后仍可保留，在 1880 端口发布编辑器，并让容器随板卡重启。Mo OS 已预装 Docker，基础用法见[容器](#application-deployment-containers)。

**1. 创建卷并启动容器。**

```bash
sudo docker volume create node_red_data
sudo docker run -d --name nodered --restart unless-stopped \
  -p 1880:1880 -v node_red_data:/data nodered/node-red
sudo docker ps
```

首次启动会下载约 680 MB。`docker ps` 显示容器处于 `health: starting` 状态，数秒后变为 `healthy`。

[![Mo62A 终端创建 node_red_data 卷，启动 Node-RED 容器并使用 docker ps 列出该容器](images/mo62a-manual-69ad58e078f94cec.png)](images/mo62a-manual-69ad58e078f94cec.png)

**2. 打开编辑器。** 在同一网络的计算机上打开 `http://BOARD_HOSTNAME.local:1880/`。编辑器载入一个空流程。使用命名卷满足了 Node-RED 首次使用时有关流程存储的警告所提出的要求。

[![在计算机浏览器中打开 Mo62A 提供的 Node-RED 编辑器，显示空白的 Flow 1 和节点面板](images/mo62a-manual-374b39d4dd435020.png)](images/mo62a-manual-374b39d4dd435020.png)

**3. 保护编辑器。** 编辑器默认无需登录，整个网络均可访问 1880 端口。在让 Node-RED 持续运行前，请在卷内的 `settings.js` 中启用管理员登录，或使用 `-p 127.0.0.1:1880:1880` 将端口限制为仅板卡本机可访问，再通过 [SSH 隧道](#mo-os-remote-access--use-the-desktop-with-vnc) 访问。详见[Node-RED 安全文档](https://nodered.org/docs/user-guide/runtime/securing-node-red)。

**4. 维护容器。**

```bash
sudo docker logs -f nodered                 # follow the runtime log
sudo docker stop nodered && sudo docker start nodered
sudo docker pull nodered/node-red && sudo docker rm -f nodered   # then run step 1 again to upgrade
```

执行这些命令时，流程会保留在 `node_red_data` 卷内。如需从节点访问串口或 GPIO，请按[允许容器访问硬件](#application-deployment-containers--give-a-container-access-to-hardware)将设备传入容器。

#### 相关页面 {#application-deployment-partner-applications--related-pages}

- [容器](#application-deployment-containers)介绍 Mo62A 上的 Docker 和 Docker Compose。
- [Mo62A 软件兼容性](#application-deployment-works-with-mo62a)介绍生态合作伙伴和集成状态。

### Mo62A 软件兼容性 {#application-deployment-works-with-mo62a}

Mo OS 使用 Arm64 版 Debian。软件可用性、内核特性和加速器支持仍需针对实际板卡和镜像进行检查。以下条目区分已有记录的测试与未来可能的集成。列入本页不代表已获得合作伙伴认证或其他项目的官方支持。

#### 有文档记录的 Mo62A 使用流程 {#application-deployment-works-with-mo62a--documented-mo62a-paths}

| 软件 | 已检查的内容 | 指南 |
| --- | --- | --- |
| Docker / Compose | 指南中介绍的命令及依赖内核的限制 | [容器](#application-deployment-containers) |
| Node-RED | 在文档指定的镜像上安装并运行本地流程 | [合作伙伴应用](#application-deployment-partner-applications) |
| TI TIDL / ONNX Runtime | 选定模型的编译与 Python/C++ 推理流程，兼容性因模型而异 | [AI 开发](#application-development-ai) |
| TI MCU+ SDK / FreeRTOS | MCU R5F 回显和控制台示例，重复加载限制见文档 | [实时核](#real-time-cores) |

#### 待评估的集成选项 {#application-deployment-works-with-mo62a--integration-candidates}

Armbian 镜像、Ultralytics 模型工作流、Frigate、Torizon、Zephyr、ROS 2 / micro-ROS、Edge Impulse、Viam 和 Mender 均有待单独评估。这些指南尚不能证明其板卡支持、NPU 集成、实时性或生产就绪程度。特别是，容器成功启动不足以证明检测器使用了 TIDL。

如有具体的集成需求，请[联系映翰通](https://developer.inhand.com/contact/)，提供板卡、镜像、上游版本和所需行为等信息。

## 应用开发 — Mo 62A {#application-development}

根据所需接口选择入门教程，包括 GPIO/UART/PWM 回环、IMX219 采集和已安装的 AI 运行时。各教程均说明了测试范围和仍待验证的内容。

- [GPIO 与外设](#application-development-gpio-and-peripherals)介绍物理引脚映射、回环测试与启动配置恢复。
- [摄像头与视频](#application-development-camera-and-video)介绍识别摄像头和重复采集 JPEG 帧。
- [AI 开发](#application-development-ai)介绍随附模型、推理 API、编译检查和性能。
- [合作伙伴 SDK](#application-development-partner-sdks)介绍已安装的开发环境和第三方组件的验证范围。

- [GPIO 与外设](#application-development-gpio-and-peripherals) — 在 Mo62A 的 40 针排针上使用 libgpiod、UART5 和 PWM，复现回环测试并识别 I²C 和 SPI 接口。
- [摄像头与视频](#application-development-camera-and-video) — 在 Mo62A 上开发摄像头流水线，检查 V4L2 和媒体拓扑，通过 ISP 处理 Bayer 数据，在不运行推理的情况下重复采集 JPEG 帧。
- [AI 开发](#application-development-ai) — 9 项
- [合作伙伴 SDK](#application-development-partner-sdks) — 区分已在板卡上验证的 TI API 和有待集成评估的第三方 SDK。

### GPIO 与外设 {#application-development-gpio-and-peripherals}

40 针排针引出 GPIO 和复用的外设信号。本页先进行 GPIO 回环测试，随后保持接线不变，分别选择 UART5 和 PWM 的启动项进行测试。每项测试都检查输入引脚收到的信号，仅配置命令执行成功不能算作测试通过。

!!! info "测试所用软件"
    回环测试使用 Mo62A 镜像 V1.1.0、Linux 6.12.35、libgpiod 命令行工具 2.2.1、Python gpiod 2.2.0 和 pyserial 3.5。已验证 GPIO、115200 波特率的 UART5 和 50 Hz、25% 占空比的 EHRPWM0_A。本页未测试外部 I²C 设备或 SPI 传输。

#### 连接回环跳线 {#application-development-gpio-and-peripherals--connect-the-loopbacks}

连接排针前先关机并断开电源。请使用[硬件接口](#hardware-development-hardware-interfaces--expansion-header)中的物理引脚编号，勿使用 BCM 风格的 HAT 编号或 Linux GPIO 偏移量。连接以下三对引脚后再上电。

| 物理引脚 | 测试 | 启动项 |
| --- | --- | --- |
| 7 ↔ 11 | 通过另一个 GPIO 输入回读 GPIO 输出 | `microSD-default` |
| 8 ↔ 10 | 先测试 GPIO，切换模式后连接 UART5 TX 和 RX | 先 `microSD-default`，后 `microSD-uart5` |
| 33 ↔ 35 | 先测试 GPIO，切换模式后将 EHRPWM0_A 接到 GPIO 输入 | 先 `microSD-default`，后 `microSD-ehrpwm0` |

!!! warning "警告"
    排针信号使用 3.3 V 逻辑电平。请勿接入 5 V 信号或电源引脚，也不要将两个主动驱动的输出端相连。27 和 28 脚为摄像头 I²C 总线预留。此处的回环连接同一板卡上的引脚，连接外部外设时还需共地。

装有这些跳线时只能使用上述三个启动项。尤其要注意，音频叠加文件会将 35 脚用于 I²S。下列测试每次只运行一项，完成后释放所占用的资源。

#### GPIO 编号与命令行 {#application-development-gpio-and-peripherals--gpio-numbering-and-command-line}

检查启动项和 GPIO 控制器。

```bash
bootcfg show
sudo gpiodetect
gpioset --version
```

如果当前启动项并非 `microSD-default`，请运行 `sudo bootcfg switch microSD-default`。该命令请求确认后会重启板卡，重新连接后再继续。

测试镜像按下表枚举排针所用的控制器。如果使用其他镜像，请通过 `gpiodetect` 确认控制器名称。芯片索引与物理引脚编号含义不同。

| 物理引脚编号 | 控制器与线路偏移量 | 本测试中的功能 |
| --- | --- | --- |
| 7 | `gpiochip1`，线路 39 | GPIO0_39 |
| 11 | `gpiochip2`，线路 23 | GPIO1_23 |
| 8 | `gpiochip2`，线路 25 | GPIO1_25 或 UART5 TX |
| 10 | `gpiochip2`，线路 24 | GPIO1_24 或 UART5 RX |
| 33 | `gpiochip2`，线路 13 | GPIO1_13 或 EHRPWM0_A |
| 35 | `gpiochip1`，线路 91 | GPIO0_91 |

`gpiochip1` 对应 `600000.gpio`，`gpiochip2` 对应 `601000.gpio`。MCU 域控制器为 `gpiochip0`（`4201000.gpio`）。

手动检查 7 和 11 脚时，在一个终端中使 7 脚持续保持高电平。

```bash
sudo gpioset -c gpiochip1 39=1
```

保持该命令运行，在第二个终端中读取 11 脚。

```bash
sudo gpioget --numeric -c gpiochip2 23
```

预期值为 `1`。按 **Ctrl+C** 停止 `gpioset`，用 `39=0` 再次运行并重新读取 11 脚，此时预期值为 `0`。停止输出命令后，明确将 7 脚改回输入模式。

```bash
sudo gpioget --numeric -c gpiochip1 39
```

在 libgpiod 2.x 中，`gpioset` 通常持续运行以占用输出线路。`--hold-period` 表示最短保持时间，到时并不会自动退出。占用线路的进程退出后，输出值不再有保证。

#### GPIO 的 Python 回环测试 {#application-development-gpio-and-peripherals--gpio-python-loopback}

下载 [mo-docs-gpio-loopback.py](https://developer.inhand.com/docs/downloads/peripherals/mo-docs-gpio-loopback.py) 并复制到板卡，接好三根跳线后运行。

```bash
sudo python3 mo-docs-gpio-loopback.py
```

脚本使用 libgpiod 2.x 的 `request_lines`、`set_value` 和 `get_value` API。它先将六个引脚全部申请为输入，然后从每对中的一个引脚输出 `01011010`，比较收到的各比特，再反转方向。切换方向前，两个引脚都会恢复为输入，避免双方同时主动驱动对方。`finally` 代码块在释放请求前将六个引脚全部恢复为输入。

下方终端输出显示六个方向的检查全部通过。提示符已缩短，测试时将下载的脚本放在 `/tmp` 中。

[![Mo62A GPIO 回环测试，三对物理引脚双向测试均通过，六条线路均已恢复为输入](images/mo62a-manual-36a00f94523f3eb1.png)](images/mo62a-manual-36a00f94523f3eb1.png)

#### UART5 发送与接收 {#application-development-gpio-and-peripherals--uart5-transmit-and-receive}

保持 8 ↔ 10 跳线连接，启用 UART5 并重启。

```bash
sudo bootcfg switch microSD-uart5
```

重新连接后，同时检查运行中的设备树节点和设备文件。

```bash
bootcfg show
tr -d '\0' < /proc/device-tree/bus@f0000/serial@2850000/status; echo
ls -l /dev/ttyS3
```

节点状态必须是 `okay`。默认 GPIO 配置中也可能存在 `/dev/ttyS3`，仅凭设备文件存在无法确认 UART5 已启用。

下载 [mo-docs-uart-loopback.py](https://developer.inhand.com/docs/downloads/peripherals/mo-docs-uart-loopback.py) 并运行以下命令。

```bash
sudo python3 mo-docs-uart-loopback.py
```

脚本以 115200 波特率、8 个数据位、无校验、1 个停止位打开 `/dev/ttyS3`，禁用软件和硬件流控。脚本检查一段 22 字节的文本消息和第二段包含从 0 到 255 全部字节值的数据。读写超时均为两秒，任何不匹配均判为测试失败，退出时关闭端口。

[![重启后 Mo62A 的 UART5 节点已启用，115200 波特率下收到的文本和全部 256 个字节值均完全匹配](images/mo62a-manual-256eda4320582064.png)](images/mo62a-manual-256eda4320582064.png)

连接外部 UART 设备时，将板卡 TX 接设备 RX、板卡 RX 接设备 TX，并连接双方的地线。排针上提供 3.3 V UART 接口，不能直接接 RS-232。UART5 与[调试控制台](#getting-started-first-boot--serial-console)相互独立。

#### 通过 GPIO 输入验证 PWM 输出 {#application-development-gpio-and-peripherals--pwm-verify-the-output-with-a-gpio-input}

保持 33 ↔ 35 连接并选择 PWM 启动项。

```bash
sudo bootcfg switch microSD-ehrpwm0
```

重新连接后，定位控制器。

```bash
bootcfg show
for chip in /sys/class/pwm/pwmchip*; do
  readlink -f "$chip"
done
```

EHRPWM0 是位于 `23000000.pwm` 的控制器，通道 0 驱动物理引脚 33。请勿仅凭名称 `pwmchip0` 选择控制器，因为还存在位于 `23010000.pwm` 的风扇控制器，且启用 EHRPWM0 后枚举顺序会变化。

下载 [mo-docs-pwm-loopback.py](https://developer.inhand.com/docs/downloads/peripherals/mo-docs-pwm-loopback.py) 并运行以下命令。

```bash
sudo python3 mo-docs-pwm-loopback.py
```

脚本根据硬件地址定位 EHRPWM0，导出通道 0，设置周期为 20,000,000 ns、高电平时间为 5,000,000 ns，即频率 50 Hz、占空比 25%。35 脚的 GPIO0_91 记录上升沿和下降沿。相邻上升沿间隔的中位数为周期，上升沿到下降沿间隔的中位数为高电平时间。测试要求至少取得十个完整周期。

下方终端输出显示记录到 60 个边沿，实测频率为 50.00 Hz，占空比为 25.00%。此方法通过跳线检查数字信号的边沿时序，未使用示波器测量电压电平或信号质量。

[![通过 Mo62A 的 GPIO 引脚 35 测得 EHRPWM0 通道 0 的频率为 50 Hz、占空比为 25%，随后清理资源](images/mo62a-manual-30a41eb319509f9a.png)](images/mo62a-manual-30a41eb319509f9a.png)

脚本拒绝接管已导出的 PWM 通道。退出时会禁用并取消导出自身的通道，同时释放 GPIO 输入。

#### I²C 与 SPI {#application-development-gpio-and-peripherals--ic-and-spi}

这些总线需要各自的叠加文件及合适的外部接线。上述测试未连接外部 I²C 设备，也未连接 SPI 回环跳线。

| 接口 | 排针引脚 | 识别方法 |
| --- | --- | --- |
| WKUP_I2C0 | 3（SDA）、5（SCL） | 选择 `microSD-i2c0`，使用 `i2cdetect -l` 列出适配器并检查对应的控制器，再选择总线编号 |
| SPI0 | 19（MOSI）、21（MISO）、23（时钟）、24（CS0）、26（CS1） | 选择 `microSD-spi0`，查看 `/sys/bus/spi/devices/` 和 `/dev/spidev*` |

本页使用的三根跳线无法构成 SPI 回环。SPI 回环需要将 MOSI 的 19 脚接到 MISO 的 21 脚。Linux SPI 控制器还需要合适的子设备和驱动绑定，才能提供用户空间的 `spidev` 节点。

使用 I²C 传输前，请检查外设的电压、上拉、地址和寄存器协议。`i2cdetect -l` 可列出适配器，且不探测设备地址。全面扫描地址或向未知寄存器写入数据都可能产生副作用，不能当作无风险的连通性测试。总线编号可能随所选的叠加文件变化。

随附启动项及引脚归属的变化见[设备树叠加](#system-configuration-device-tree-overlays)。

#### 恢复默认配置 {#application-development-gpio-and-peripherals--restore-the-default-configuration}

测试后执行以下命令。

```bash
sudo bootcfg switch microSD-default
```

重新连接并检查 `bootcfg show`。此操作将 8/10 和 32/33 脚恢复为 GPIO，并恢复摄像头叠加文件。拆除跳线或连接其他外设前，请先关机并断开电源。

#### 故障排查 {#application-development-gpio-and-peripherals--troubleshooting}

| 现象 | 检查内容 |
| --- | --- |
| GPIO 报告线路忙 | 其他进程或外设驱动正在占用该线路。请停止之前的测试并检查 `gpioinfo`，在申请引脚前选择正确的启动项。 |
| GPIO 读数始终为 0 或 1 | 检查物理引脚编号、配对的输入引脚以及控制器和偏移量的映射。确保输出命令仍在运行。请勿将 BCM 编号当作线路偏移量。 |
| Python gpiod 示例在导入模块或创建请求时失败 | 这些示例使用 libgpiod 2.x。请检查 `python3 -c 'import gpiod; print(gpiod.__version__)'`，旧版 1.x 的 API 与之不同。 |
| UART 收不到数据 | 确认 `serial@2850000/status` 为 `okay`，8 和 10 脚已连接，且没有终端程序打开该端口。 |
| PWM 测试时输入端未检测到边沿 | 确认 EHRPWM0 控制器地址、通道 0 和 33 ↔ 35 跳线。35 脚必须设为 GPIO 输入，不能用作 I²S 信号。 |
| 外设测试后找不到摄像头 | 随附的外设启动项不加载摄像头叠加文件。请恢复 `microSD-default`。 |

#### 相关页面 {#application-development-gpio-and-peripherals--related-pages}

- [硬件接口](#hardware-development-hardware-interfaces)介绍连接器方向和完整的引脚映射。
- [设备树叠加](#system-configuration-device-tree-overlays)介绍如何在启动时选择引脚功能。
- [摄像头与视频](#application-development-camera-and-video)介绍 CSI 摄像头初始化和采集。

### 摄像头与视频 {#application-development-camera-and-video}

本页是独立于神经网络的摄像头采集和视频处理应用开发参考。示例流水线使用 TI ISP 处理 Bayer 帧，保存为 1920 × 1080 JPEG 文件，且不占用 HDMI。添加推理、编码或网络传输之前，可用它验证应用的输入。

首次准备硬件时请按[连接 IMX219 摄像头](#getting-started-first-npu-demo--1-connect-the-imx219-camera)和[初始化并检查摄像头](#getting-started-first-npu-demo--2-initialize-and-check-the-camera)操作。硬件设置步骤统一在这两处说明，本页从摄像头已连接且已初始化的状态开始。访问采集设备前，请停止正在运行的预览或 NPU 演示。更换排线前请断开电源。

!!! info "已测试的流程"
    本流程在使用 Linux 6.12.35 的 V1.1.0 开发环境中测试。当前软件栈清单列出 GStreamer 1.26.2 和 TI 插件 0.7.0，详见[实测版本对照表](#resource-download-version-map)，其中还说明了开发补丁的适用范围。V4L2 mmap 采集流程（`io-mode=2`）多次正常到达流末尾，每次生成两个有效的 JPEG 文件。这项帧采集测试未评估持续帧率，也不代表所有摄像头或编解码器均通过认证。

#### 检查采集接口与格式 {#application-development-camera-and-video--inspect-capture-interfaces-and-formats}

本流水线请使用已启用摄像头的 `microSD-default` 启动项。部分外设测试启动项不包含摄像头叠加文件，启动项选择方法见[设备树叠加](#system-configuration-device-tree-overlays)。更改前请先检查配置，若配置已符合要求，无需为了采集测试而重启。

应用需要采集节点、传感器控制节点和媒体控制器拓扑。设置流程会创建别名，将检测到的配置记录到 `/etc/csi-camera/csi-camera.conf`。在测试板上，采集别名解析为 `/dev/video2`。数字编号的节点可能变化，应用配置中请使用别名。

| 节点 | 用途 |
| --- | --- |
| `/dev/video-imx219-cam0` | CSI 图像采集 |
| `/dev/v4l-imx219-subdev0` | IMX219 传感器控制 |
| `/dev/media0` | 测试镜像上的媒体控制器拓扑 |

检查实际设备和所需插件。

```bash
sudo v4l2-ctl --list-devices
sudo media-ctl -d /dev/media0 --print-topology
sudo gst-inspect-1.0 tiovxisp
sudo gst-inspect-1.0 jpegenc
```

CSI 节点提供 Bayer 数据，尚不能直接显示为 RGB 图像。转换或编码前，流水线必须应用该传感器的 ISP 调校参数。编解码设备和 CSI 设备可能同时出现在 `v4l2-ctl` 中，请勿将编解码器节点选作摄像头源。

[![Mo62A 上实际检测到的 V4L2 设备与 GStreamer 编解码插件，枚举成功无法证明编码成功](images/mo62a-manual-9e4da7972fadd740.png)](images/mo62a-manual-9e4da7972fadd740.png)

!!! note "注意"
    编解码器检测截图来自此前进行过编解码器开发的测试系统。截图仅显示该系统枚举到的内容，不能代表原版镜像的支持范围。找到编码器插件仍不足以证明编码、格式协商或完整的流媒体应用能正常工作。

#### 采集 JPEG 帧 {#application-development-camera-and-video--capture-jpeg-frames}

下载 [capture-jpeg-mmap.sh](https://developer.inhand.com/docs/downloads/camera/capture-jpeg-mmap.sh) 并复制到板卡。选择一个尚不存在的输出目录。

```bash
sudo bash capture-jpeg-mmap.sh /tmp/camera-capture-01
```

脚本初始化摄像头，处理 30 帧并保留最后两个文件。如果输出目录已存在，脚本将拒绝复用。核心流水线如下。

```bash
gst-launch-1.0 \
  v4l2src device=/dev/video-imx219-cam0 io-mode=2 num-buffers=30 ! \
  'video/x-bayer,format=rggb,width=1920,height=1080,framerate=30/1' ! \
  tiovxisp sensor-name=SENSOR_SONY_IMX219_RPI \
    dcc-isp-file=/opt/imaging/imx219/linear/dcc_viss.bin \
    sink_0::dcc-2a-file=/opt/imaging/imx219/linear/dcc_2a.bin \
    format-msb=7 ! \
  'video/x-raw,format=NV12,width=1920,height=1080' ! \
  videoconvert ! jpegenc quality=90 ! \
  multifilesink location=/tmp/camera-capture-01/frame-%02d.jpg max-files=2
```

如需直接运行，请先按链接完成摄像头初始化，新建输出目录，并像下载的脚本一样以 root 权限运行 GStreamer。辅助脚本会在内部重复初始化，确保每次采集都使用预期的传感器配置。该脚本不会启动 AI 演示。

| 阶段 | 执行的操作 |
| --- | --- |
| `v4l2src` | 使用 mmap 采集 1920 × 1080 RGGB Bayer 帧 |
| `tiovxisp` | 通过 TI ISP 应用 IMX219 的 DCC 文件并输出 NV12 |
| `videoconvert` | 转换为 JPEG 编码器支持的像素格式 |
| `jpegenc` | 在 CPU 上进行 JPEG 编码，未使用 E5010 硬件编码器 |
| `multifilesink` | 写入带编号的文件并保留最新的两个 |

预期看到 `Got EOS`、流水线清理信息，以及 `file` 的输出，其中将 `frame-28.jpg` 和 `frame-29.jpg` 识别为 1920 × 1080 JPEG 图像。下方采集过程包含流水线设置和处理，其时长不能作为单独的 ISP 或编码性能基准。

[![基于 mmap 的 IMX219 重复采集以 EOS 结束，生成两个有效的 1920 × 1080 JPEG 文件](images/mo62a-manual-d76de2e735e58082.png)](images/mo62a-manual-d76de2e735e58082.png)

在桌面打开文件，或使用自己的 SSH 账号和主机名将文件复制到计算机。除了检查文件有效性，还要检查取景、焦点和曝光。`/tmp` 是临时存储，请将需要保留的图像复制到其他位置。分享前请检查图像中是否有隐私信息。

重复测试时请使用新目录，例如 `/tmp/camera-capture-02`。先停止当前采集，再开始下一次。

#### 缓冲区模式与显示设备占用 {#application-development-camera-and-video--buffer-modes-and-display-ownership}

本示例特意选择 V4L2 mmap（`io-mode=2`）。请勿仅因其他示例使用了 DMA 缓冲区导入就改用该模式，数据生产端、ISP 和下游元件须对缓冲区分配和布局达成一致。早期使用 `io-mode=5` 的 JPEG 实验在重复启动时卡住，而上述 mmap 流程可多次完成。这一现象不足以认定驱动是根因，也无法据此判断所有 DMA 缓冲区流水线都会失败。

保存文件的流水线不会占用桌面。将文件输出端替换为 `kmssink` 会涉及显示设备占用和权限要求，不能只修改输出文件名。预装的 `imx219-preview.sh` 辅助程序使用这条独立流程并停止 LightDM，但本页未重新验证 HDMI 预览。请使用已验证的 JPEG 输出排查采集问题，显示配置见[显示与音频](#mo-os-display-and-audio)。

#### 视频编解码与流媒体 {#application-development-camera-and-video--video-codecs-and-streaming}

摄像头采集、ISP 处理、编码、解码和网络传输是独立的阶段。本页只在软件 JPEG 编码场景下验证了前三个阶段。

| 任务 | 验证依据与范围 |
| --- | --- |
| 从摄像头采集到 JPEG 文件 | 本页已验证重复 mmap 采集、TI ISP 处理和 CPU JPEG 编码 |
| 视频文件推理 | 已测场景见[运行第一个 NPU 演示](#getting-started-first-npu-demo)，文件解码是独立的流程 |
| H.264 / H.265 编码 | 开发环境中枚举到了插件，本页未测试端到端编码 |
| RTSP 发布 | 本页未提供经过验证的 RTSP 服务器搭建步骤 |
| USB 摄像头或其他 CSI 传感器 | 本 IMX219 流程未测试这些设备，需另行检查传感器格式、驱动和 ISP 调校参数 |

将 `jpegenc` 替换为硬件编解码元件后，需重新验证流水线。在添加传输或推理之前，检查支持的格式、缓冲区模式、分辨率和实际输出。

#### 故障排查 {#application-development-camera-and-video--troubleshooting}

| 现象 | 检查内容 |
| --- | --- |
| 缺少采集别名 | 按链接完成[摄像头初始化](#getting-started-first-npu-demo--2-initialize-and-check-the-camera)，确认使用启用摄像头的启动项，并检查媒体拓扑。 |
| 摄像头忙 | 停止占用摄像头的应用。`sudo fuser /dev/video-imx219-cam0` 可查出占用者，请勿终止无关的视频应用。 |
| 普通用户遇到权限被拒绝或缺少插件的问题 | 使用 `sudo` 运行随附的流程。判定缺少插件前，请对比 root 身份下的插件检测结果。 |
| 缺少 DCC 文件 | 检查 `/opt/imaging/imx219/linear/` 下的两个文件并初始化摄像头。请勿使用其他传感器的调校文件。 |
| 流水线停留在 PLAYING 状态且未生成文件 | 检查设备占用情况并使用已测试的 `io-mode=2` 流程。重试前先停止卡住的进程，如果问题重复出现，请保留日志。 |
| 文件有效但图像偏暗 | 检查照明和传感器曝光、增益设置。仅文件有效不足以说明图像质量。 |
| 预览后桌面消失 | 先退出预览，然后检查 `systemctl status lightdm`。确认预览已释放显示设备后再重启该服务。 |

#### 相关页面 {#application-development-camera-and-video--related-pages}

- [设备树叠加](#system-configuration-device-tree-overlays)介绍摄像头和外设启动项。
- [运行第一个 NPU 演示](#getting-started-first-npu-demo)集中介绍连接和初始化步骤，以及现成的推理应用。
- [推理 API](#application-development-ai-inference-apis)介绍如何将预处理后的输入送入 AI 应用。
- [显示与音频](#mo-os-display-and-audio)介绍显示配置与显示设备占用。

### Mo 62A AI 开发 {#application-development-ai}

本章介绍 Mo62A 从模型到应用的完整流程。先安装指定版本的 x86 工具链，下载新的 TI YOLOX-tiny-lite 模型，完成校准和编译，比对主机与开发板输出，再运行仓库区域占用检测应用，生成 JSON/CSV 事件和结果视频。

[三部分分步教程从这里开始](#application-development-ai-toolchain)。教程提供可下载的源码、已获许可的输入素材、实际编译和板端运行截图，以及多次处理完整视频的结果。该模型不在受测镜像的演示模型清单中。使用已有的行人类别无需替换激活函数或重新训练，新增类别则需要单独训练和验证。

#### 与 Mo 62A V1.1.3 的兼容性 {#application-development-ai--compatibility-with-mo-62a-v113}

mo-models V1.0.3 的 11 个预编译模型均有在 Mo OS V1.1.3 的 rc6 镜像上使用 C7x 推理的记录。教程所用模型单独列出，不计入该总数。此处未认定其他模型兼容。V1.1.3 随附内容与验证情况见[应用部署](#application-deployment)章节首页。

本示例仅演示离线应用，未经安全认证，也不属于客户案例。本章区分 TI 的 AM62A 文档、针对特定版本的 E2E 指导以及 Mo62A 本地测试结果。概念图不代表实测轨迹。TVM、大语言模型及任意自定义模型的导出流程均尚未验证。

| 目标 | 后续阅读 |
| --- | --- |
| 核对开发板与主机版本 | [AI 软件栈实测版本对照表](#resource-download-version-map) |
| 了解 CPU、ISP 和 C7x 的分工 | [AI 概述](#application-development-ai-overview) |
| 运行已验证的模型 | 先 [预编译模型](#application-development-ai-model-hub)，后 [推理 API](#application-development-ai-inference-apis) |
| 准备匹配的主机环境 | [搭建工具链](#application-development-ai-toolchain) |
| 选择兼容的模型和权重 | [模型准备](#application-development-ai-compile-your-own-model--keep-architecture-and-weights-matched) |
| 评估新的计算图 | [编译自己的模型](#application-development-ai-compile-your-own-model) 和 [已知问题](#application-development-ai-known-issues) |
| 将检测结果转换为业务事件 | [YOLO 仓库应用](#application-development-ai-tutorial-yolo) |
| 测量应用性能 | [性能与基准测试](#application-development-ai-benchmarks) |
| 探索 CPU 上的语言模型 | [在 CPU 上运行大语言模型](#application-development-ai-llms-on-cpu)，目前尚未验证 |

- [AI 概述](#application-development-ai-overview) — 介绍 AM62A 异构推理、CPU 回退、TI 运行时路径和版本兼容性，并说明 Mo62A 已验证的范围。
- [预编译模型](#application-development-ai-model-hub) — 列出 Mo62A 随附的模型包，区分安装情况和可复现的推理测量结果。
- [推理 API](#application-development-ai-inference-apis) — 使用随附模型已验证的 Python 和 C/C++ 接口，了解运行时兼容性、输入检查及视频管道的适用范围。
- [搭建工具链](#application-development-ai-toolchain) — 在隔离环境中安装 x86 版 TI 编译器，使模型、运行时和 C7x 固件保持经过兼容性测试的版本组合。
- [编译自己的模型](#application-development-ai-compile-your-own-model) — 下载新的 TI YOLOX-tiny-lite 模型，准备校准数据，在 x86 上编译并验证完整的 AM62A 部署包。
- [YOLO 部署与量化](#application-development-ai-tutorial-yolo) — 使用新编译的 YOLOX-tiny-lite 模型构建 Mo62A 仓库区域占用检测应用，包括配置、事件及输出记录。
- [已知问题与错误参考](#application-development-ai-known-issues) — 按版本列出 AM62A 算子测试依据、本地尚未解决的故障和诊断检查，避免将结果推广到整个芯片平台。
- [性能与基准测试](#application-development-ai-benchmarks) — 复现 Mo62A 推理调用的测量结果，并将其与视频吞吐量、CPU 负载和精度区分开。
- [在 CPU 上运行大语言模型](#application-development-ai-llms-on-cpu) — Mo62A 上 CPU 语言模型实验的当前验证状态与内存检查。

#### AI 概述 {#application-development-ai-overview}

Mo62A 利用 AM62A 的 C7x DSP 及其矩阵乘法加速器（MMA，即 TI 的深度学习加速器），通过 TIDL 加速神经网络推理。标称的 2 TOPS 表示硬件峰值能力，不能等同于应用吞吐量。Arm Cortex-A53 内核仍会运行应用代码，并可通过兼容的 CPU 运行时执行部分网络计算，不能假定它们始终空闲。详见[TI 关于 AM62A 峰值性能的说明](https://e2e.ti.com/support/processors-group/processors/f/processors-forum/1338450/am62a7-how-mma-2-tops-peak-performance-is-computed)。

!!! info "依据与版本范围"
    本地结果来自安装 TIDL `11_02_17_00` 和 TI ONNX Runtime 1.23.0 的 Mo62A V1.1.0 开发环境，与未经修改的 TI EVM 镜像不同。`mo-version` 报告的 `2026-08-19` 是镜像构建字段，并非 GitHub 发布日期。图示用于说明软件关系，不能作为调用轨迹或所有路径均已在 Mo62A 上测试的证据。

##### 先了解三点 {#application-development-ai-overview--three-things-to-know-first}

1. 使用 TIDL 加速时，应在匹配的 x86 主机上编译模型，再将计算图、编译产物和应用元数据一起部署。普通 C/C++ 应用仍可在板端构建。
2. 请使用兼容的主机和目标板版本组合。SDK、TIDL 和运行时的版本号无需完全一致，但单独更换某个组件可能破坏兼容性。
3. CPU 回退是运行时的一项能力，无法解决所有问题。不受支持的算子或自定义算子仍需在选用的 CPU 运行时中有相应实现。

##### 软件栈 {#application-development-ai-overview--the-software-stack}

[![AM62A 软件栈概念图，区分应用代码、OSRT 的 CPU 回退、TI 加速卸载、原生 TIDL-RT 及 VPAC 视觉处理。该图不代表实测调用轨迹](images/mo62a-manual-40393fa414905a16.png)](images/mo62a-manual-40393fa414905a16.png)

| 路径 | 功能 | 验证范围 |
| --- | --- | --- |
| ONNX Runtime + TI 执行提供程序 | 将支持的子图交给 TIDL，其余受支持的算子可由 CPU 执行提供程序处理 | 已测试随附的 YOLOX 模型和使用新编译的 8210 模型构建的仓库应用 |
| TFLite + TI 委托 | 采用不同的模型与运行时集成方式 | 板端 Python 模块版本为 2.12.1，已安装该模块不能证明所有 TFLite 模型均可运行 |
| TVM 运行时 | TI 支持的另一种部署方式 | 板端模块版本为 0.18.0，未声明在 Mo62A 上完成新的 TVM 部署 |
| 原生 TIDL-RT | 无需 OSRT 前端即可运行兼容且完全卸载的编译产物 | 无 OSRT 的 CPU 回退功能，开发板未安装 `tidlruntime` Python 软件包 |
| TIOVX 与视觉插件 | 连接受支持的处理节点和硬件服务 | 缓冲区复用及 CPU 工作量取决于具体应用 |

上述区别依据[指定版本的 TI 运行时概述](https://github.com/TexasInstruments/edgeai-tidl-tools/blob/11_02_17_00/README.md)和[TIDL-RT 指南](https://github.com/TexasInstruments/edgeai-tidl-tools/blob/11_02_17_00/docs/tidlrt.md)。SDK 11.01 指南还介绍了较早的 Neo-AI DLR 集成方式。已安装 DLR 1.13 模块不能证明 TVM 0.18.0 管道已通过验证。

VPAC 提供 ISP 和缩放等视觉处理功能，但不能保证整个 GStreamer 应用都采用零拷贝或不占用 CPU。TI 的[AM62A 数据流](https://software-dl.ti.com/processor-sdk-linux/esd/AM62AX/11_01_07_05/exports/docs/edgeai/edgeai_dataflows.html)区分了 OpTIFlow 和使用 `appsink`、OSRT 及 OpenCV 后处理的 Python/C++ 应用。

##### 初始化与重复推理 {#application-development-ai-overview--initialization-and-repeated-inference}

[![会话初始化和重复推理的概念对比，标出了 CPU 回退条件和计时范围](images/mo62a-manual-b46c18e1fdae67a1.png)](images/mo62a-manual-b46c18e1fdae67a1.png)

初始化时加载模型和编译产物并准备资源。后续各次调用提供输入、执行选定的运行时路径并返回输出。初始化和首次调用可能比预热后更耗时，但耗时并不固定，故障也可能出现在不同环节。以上说明依据[TI 推理指南](https://github.com/TexasInstruments/edgeai-tidl-tools/blob/11_02_17_00/docs/model_inference.md)，并非逐函数跟踪结果。

[基准测试页](#application-development-ai-benchmarks)测量了两个随附模型的同步 `session.run` 调用。计时不含采集、输入准备、显示和会话创建。该结果不能视为纯 C7x 硬件耗时或端到端视频帧率。

##### 子图划分 {#application-development-ai-overview--subgraph-partitioning}

[![TIDL 子图与受支持的 CPU 算子之间的划分示意。子图较少不能单独证明结果正确或端到端速度更快](images/mo62a-manual-b9fcac0eab8ab254.png)](images/mo62a-manual-b9fcac0eab8ab254.png)

卸载情况取决于具体的计算图、形状、属性和精度。除算子名称外，还应检查编译日志及分区可视化结果。[TI 编译指南](https://github.com/TexasInstruments/edgeai-tidl-tools/blob/11_02_17_00/docs/model_compilation.md)介绍了生成的网络与输入输出二进制文件及运行时可视化功能。

基准测试中，两个随附的 YOLOX 模型均报告了以下信息。

```text
Final number of subgraphs created are : 1, - Offloaded Nodes - 329, Total Nodes - 329
```

这只能确认上述运行中的子图划分情况。预处理、应用后处理和数据搬运仍可能使用 CPU。多个子图也可能是合理的划分。请结合 CPU 执行部分、张量传输和应用的其他环节一起测量性能。

单独编译的[YOLOX-tiny-lite 8210 分步教程](#application-development-ai-compile-your-own-model)显示 326/326 个节点位于同一个 TIDL 子图中，并对主机和目标板的原始输出进行核对。其[仓库应用](#application-development-ai-tutorial-yolo)在 CPU 侧增加区域规则和事件记录。不同计算图的节点数不能直接作为可相互比较的性能指标。

##### 版本应相互兼容，无需版本号完全一致 {#application-development-ai-overview--compatible-versions-not-identical-version-strings}

[![通过各自的清单检查主机工具、编译产物及目标端组件的兼容性，无需版本号完全一致](images/mo62a-manual-fe801eebbb696866.png)](images/mo62a-manual-fe801eebbb696866.png)

TI 将 `11_02_17_00` 归为 AM62A SDK 11.01.07.05 的向后兼容补丁，并配套更新了目标端固件和库。这不代表未经更新的旧固件能加载所有较新的编译产物。请参考[指定版本的兼容性表](https://github.com/TexasInstruments/edgeai-tidl-tools/blob/11_02_17_00/docs/sdk_version_compatibility_table.md)和镜像集成记录，并进行回归测试。

不兼容的变更可能需要重新编译。TI 在[这条 AM62A E2E 答复](https://e2e.ti.com/support/processors-group/processors/f/processors-forum/1407278/sk-am62a-lp-model-maker-sdk-9-2-and-10-compatible)中明确要求 SDK 从 9.2 升级到 10.0 时重新编译，但不能据此认定每个补丁都会使之前的全部产物失效。

##### 开发板实装清单 {#application-development-ai-overview--actual-board-inventory}

[![Mo62A 实装软件清单，显示 TI 运行时和可用的执行提供程序。此处仅检查安装情况，未验证所有运行时路径](images/mo62a-manual-64e38ad6a2aeee43.png)](images/mo62a-manual-64e38ad6a2aeee43.png)

当前开发板使用 Python 3.13.5，x86 工具链使用 Python 3.10。板端 TFLite 模块为 2.12.1，TI 参考配置列出的是 2.12.0。全部运行时与插件版本、六项固件或库的哈希比对以及只读检查见[完整实测版本对照表](#resource-download-version-map)。请分别看待安装记录、概念图和成功推理的实测数据。此处记录的是开发环境，不能代替未经修改的发布镜像清单。

##### 后续步骤 {#application-development-ai-overview--where-to-go-next}

- [预编译模型](#application-development-ai-model-hub)介绍软件清单与验证范围。
- [推理 API](#application-development-ai-inference-apis)介绍 Python、C/C++ 和视频集成。
- [搭建工具链](#application-development-ai-toolchain)介绍如何搭建固定版本的主机环境。
- [已知问题](#application-development-ai-known-issues)提供算子测试依据和诊断方法。

#### 预编译模型 {#application-development-ai-model-hub}

Mo62A 预装了基于 TI 模型库条目编译的模型包。可以从这些模型包开始使用[演示启动器](#getting-started-first-npu-demo)和[推理 API](#application-development-ai-inference-apis)，请先核对各应用的任务类型及运行时支持情况。

!!! info "测试所用软件"
    清单来自使用 TIDL `11_02_17_00` 的 V1.1.0 开发环境。安装、推理成功、精度和视频集成需要分别检查。此处仅为提供可下载原始计时记录的两个模型列出经核查的延迟数据。

##### 模型目录仓库 {#application-development-ai-model-hub--model-catalog-repository}

这些模型包的机器可读目录保存在 [mo-models](https://github.com/inhandnet/mo-models) 仓库中，并以[按版本发布的发行包](https://github.com/inhandnet/mo-models/releases)的形式发布。其中的 `models.json` 逐项记录任务、运行时、输入尺寸、TI 模型库源文件及其 SHA-256、作为上游参考的 TI 预编译 AM62A 产物、编译所针对的 Mo OS 镜像和 TIDL 版本，以及是否有原始延迟记录。仓库沿用 TI 模型库的做法，仅保存 `.link` 文件（每个文件一个 URL），不保存模型二进制文件。下列模型包由映翰通使用 TIDL `11_02_17_00` 编译。在模型服务器就绪前，映翰通托管的下载项标记为 `pending-hosting`。

##### 镜像中的模型 {#application-development-ai-model-hub--models-in-the-image}

模型包可通过 `/opt/model_zoo/` 获取。`edgeai-demo list` 按任务对其分组。这里仅提供清单，未认定本次核查重新测试了每个模型。

| 任务 | 输入分辨率 | 核查依据 | 模型目录 |
| --- | --- | --- | --- |
| 分类 | 224×224 | 清单 | `ONR-CL-6360-regNetx-200mf` |
| 分类 | 224×224 | 清单 | `TFL-CL-0000-mobileNetV1-mlperf` |
| 目标检测 | 416×416 | 原始计时记录和 Python 冒烟测试 | `ONR-OD-8200-yolox-nano-lite-mmdet-coco-416x416` |
| 目标检测 | 512×512 | 清单 | `ONR-OD-8020-ssd-lite-mobv2-mmdet-coco-512x512` |
| 目标检测 | 640×640 | 原始计时记录和视频演示 | `ONR-OD-8220-yolox-s-lite-mmdet-coco-640x640` |
| 人脸检测 | 640×640 | 清单 | `ONR-OD-8420-yolox-s-lite-mmdet-widerface-640x640` |
| 目标检测 | 320×320 | 清单 | `TFL-OD-2020-ssdLite-mobDet-DSP-coco-320x320` |
| 人体姿态估计 | 640×640 | 清单 | `ONR-KD-7060-human-pose-yolox-s-640x640` |
| 语义分割 | 384×384 | 清单 | `ONR-SS-8690-fpnlite-aspp-regnetx400mf-ade20k32-384x384` |
| 语义分割 | 512×512 | 清单 | `ONR-SS-8610-deeplabv3lite-mobv2-ade20k32-512x512` |
| 语义分割 | 768×432 | 清单 | `ONR-SS-7618-deeplabv3lite-mobv2-qat-robokit-768x432` |

名称标识运行时和任务类别以及模型 ID。请检查实际张量元数据和 `param.yaml`，名称不足以确定数据类型、预处理方式或类别映射。ONNX 计时测试未覆盖 TFLite 模型。

[![在 Mo62A 上以只读方式查看的实际模型目录清单和随附 nano 模型包内容](images/mo62a-manual-098cb2900e7d92fd.png)](images/mo62a-manual-098cb2900e7d92fd.png)

##### 可核查的计时结果 {#application-development-ai-model-hub--auditable-timing-results}

[基准测试页](#application-development-ai-benchmarks)提供脚本，以及每个模型预热五次后采集的 100 个样本（同一批原始记录也保存在 [mo-models](https://github.com/inhandnet/mo-models) 的 `benchmarks/results/` 中）。nano 平均耗时 10.900 ms，small 平均耗时 40.402 ms。两个模型均报告已卸载 329/329 个节点。这些数据为使用空白输入的同步推理调用耗时，不能用于判断精度或端到端视频帧率。

[![两个模型的基准测试实测截图，与可下载的原始计时记录相对应](images/mo62a-manual-37b04fe5648a0ad2.png)](images/mo62a-manual-37b04fe5648a0ad2.png)

##### 运行模型 {#application-development-ai-model-hub--run-a-model}

通过演示启动器按名称或编号选择模型，启动器会为其构建摄像头或视频管道。

```bash
edgeai-demo list
sudo edgeai-demo run ONR-OD-8200-yolox-nano-lite-mmdet-coco-416x416 --backend cpp --camera csi
```

在自己的程序中将模型目录传给 [Python 或 C/C++ API](#application-development-ai-inference-apis)。每个目录包含以下内容。

| 文件 | 内容 |
| --- | --- |
| `param.yaml` | 演示应用使用的任务类型、输入分辨率、预处理（均值、缩放、布局）和后处理参数 |
| `model/` | ONNX 或 TFLite 网络，检测模型还包含 `.prototxt` 元数据文件 |
| `artifacts/` | 编译后的网络与输入输出二进制文件，以及运行时专用的分区元数据 |
| `config.yaml` | 所附的配置记录（如有），复用前请核实来源和实际生效的选项 |
| `dataset.yaml` | 应用使用的类别与标签映射（如需要） |

##### 未包含的模型 {#application-development-ai-model-hub--models-that-are-not-included}

`/opt/model_zoo/unsupported_models.txt`记录了具体排除项，涉及形状问题、延迟较高和本地导入器失败。这些记录不能证明整个架构存在相同限制。ONNX 分割模型也未必能以相同精度替换 TFLite 模型。详见[已知问题](#application-development-ai-known-issues)。

##### 添加更多模型 {#application-development-ai-model-hub--add-more-models}

完整的实测示例见[搭建工具链](#application-development-ai-toolchain)、[编译自己的模型](#application-development-ai-compile-your-own-model)和[仓库应用](#application-development-ai-tutorial-yolo)。示例下载了未列入上文清单的 TI YOLOX-tiny-lite 8210，并使用单独的校准视频生成新编译产物。该独立项目使用明确指定的代码、配置和 `bundle.json`，不能直接当作带有 `param.yaml` 的 `edgeai-demo` 条目使用。

[TI AM62A 模型指南](https://software-dl.ti.com/processor-sdk-linux/esd/AM62AX/11_01_07_05/exports/docs/edgeai/inference_models.html)提供了指向[TI 模型库](https://github.com/TexasInstruments/edgeai-tensorlab/tree/main/edgeai-modelzoo)的链接。请选择与目标端软件栈和运行时兼容的 AM62A 模型包，保留许可证和元数据，然后验证应用。仅匹配一个版本号不足以保证兼容性。请使用新目录并保留已验证的基准版本，详见[编译自己的模型](#application-development-ai-compile-your-own-model)。

##### 相关页面 {#application-development-ai-model-hub--related-pages}

- [运行第一个 NPU 演示](#getting-started-first-npu-demo)展示启动器的使用方式。
- [推理 API](#application-development-ai-inference-apis)介绍如何从代码加载模型目录。
- [版本对照表](#resource-download-version-map)列出开发板实测软件栈及主机与目标板的差异，不代表所有镜像的组件清单。
- [mo-models](https://github.com/inhandnet/mo-models)提供模型目录、编译脚本、基准测试记录和兼容性基准（`compat/compat.json`）。

#### 推理 API {#application-development-ai-inference-apis}

本节介绍 Python ONNX Runtime、镜像自带的 C/C++ SDK 和基于 GStreamer 的应用。采用相同的模型目录约定并不代表所有运行时都能互换。计算图、编译产物、运行时和应用元数据必须匹配。TI 在[指定版本的运行时概述](https://github.com/TexasInstruments/edgeai-tidl-tools/blob/11_02_17_00/README.md)中说明了这些限制。

!!! info "测试所用软件"
    本地实测来自安装了 TIDL `11_02_17_00`、TI ONNX Runtime 1.23.0 和板载 Edge AI SDK 的 V1.1.0 开发环境。示例使用随附的 YOLOX-nano 模型。当前开发板安装 Python 3.13.5 和 NumPy 2.2.4，与 x86 编译环境不同。完整目标板核查记录见[版本对照表](#resource-download-version-map)。镜像的 `2026-08-19` 构建字段不代表 GitHub 发布日期。

##### 模型目录结构 {#application-development-ai-inference-apis--model-directory-layout}

随附的应用包采用以下约定，与[TI 的 AM62A 部署指南](https://software-dl.ti.com/processor-sdk-linux/esd/AM62AX/11_01_07_05/exports/docs/edgeai/inference_models.html#dnn-directory-structure)一致。

```text
MODEL_DIR/
├── param.yaml          # task type, pre- and post-processing parameters
├── dataset.yaml        # class/label mapping where required
├── model/              # the ONNX or TFLite network
│   └── NAME.onnx
└── artifacts/          # TIDL compilation output for this TIDL version
    ├── allowedNode.txt
    └── ...
```

各运行时的专用文件可能不同。请核实目标 SoC 和文档列出的兼容软件组合。仅凭相似的目录名无法确认兼容性，详见[搭建工具链](#application-development-ai-toolchain)。

##### 设备访问 {#application-development-ai-inference-apis--device-access}

本地 DMA 堆设备节点仅允许 root 访问，因此以下冒烟测试使用 `sudo`。该权限配置限于此安装环境，不能据此认定所有 TIDL 部署都必须以 root 身份运行。部署为服务时，请确认所需设备并授予受控访问权限。切勿允许所有用户写入，也不能仅凭数值 `-16` 就认定故障由权限引起。

##### Python 中使用带 TIDL 执行提供程序的 ONNX Runtime {#application-development-ai-inference-apis--python-onnx-runtime-with-the-tidl-execution-provider}

下载 [infer-yolox-nano.py](https://developer.inhand.com/docs/downloads/ai/infer-yolox-nano.py)。该程序检查 TI 执行提供程序、预期的静态输入、输出形状，并检查三次调用的输出是否均为有限值。核心会话配置如下。

```python
import numpy as np
import onnxruntime as ort

model_dir = "/opt/model_zoo/ONR-OD-8200-yolox-nano-lite-mmdet-coco-416x416"
options = ort.SessionOptions()
options.graph_optimization_level = ort.GraphOptimizationLevel.ORT_DISABLE_ALL
options.add_session_config_entry("session.disable_input_validation", "1")
options.add_session_config_entry("session.disable_output_validation", "1")

session = ort.InferenceSession(
    f"{model_dir}/model/yolox_nano_lite_416x416_20220214_model.onnx",
    sess_options=options,
    providers=["TIDLExecutionProvider", "CPUExecutionProvider"],
    provider_options=[{"artifacts_folder": f"{model_dir}/artifacts"}, {}],
)

inp = session.get_inputs()[0]
assert inp.shape == [1, 3, 416, 416] and inp.type == "tensor(uint8)"
print(inp.name, inp.shape, inp.type)

frame = np.zeros([1, 3, 416, 416], dtype=np.uint8)   # NCHW, RGB, 0-255
dets, labels = session.run(None, {inp.name: frame})
print(dets.shape, labels.shape)              # (200, 5) (200,)
```

输入输出选项依据[TI 1.23 封装代码](https://github.com/TexasInstruments/edgeai-tidl-tools/blob/11_02_17_00/runtimes/tidl_wrapper/python/onnxrt/onnxrt_wrapper.py)设置，其中考虑了 TIDL 张量的变化。仍需核对自己的输入和输出。计算图优化选项须与编译产物保持一致。

用 `sudo python3 infer-yolox-nano.py` 运行完整的下载示例。该随附模型报告在一个子图中卸载了 329/329 个节点。以下三次已完成的空白输入调用只作为冒烟测试，不能用于评价检测精度或性能。

[![Mo62A 上实际运行可下载的 Python 冒烟测试，全部节点已卸载，三次调用均得到有限值，运行后系统状态正常](images/mo62a-manual-3eaa90bd3374fda2.png)](images/mo62a-manual-3eaa90bd3374fda2.png)

注意事项

- 此模型使用 NCHW 布局的 `uint8` 输入。请读取各模型的 `param.yaml` 和张量元数据，不能从名称中的“lite”推断数据类型、归一化方式或通道顺序。
- 请保留 `CPUExecutionProvider` 以执行受支持的 CPU 算子。对于缺少实现的自定义算子，它无法执行。
- 请分别测量创建会话、首次调用和预热后的耗时。原始计时数据见[基准测试](#application-development-ai-benchmarks)。

模块已安装不能证明推理路径已经验证。请勿用通用 ONNX Runtime wheel 包替换镜像中的 TI 运行时。

如需使用实际图像或视频输入，参见[新模型分步教程](#application-development-ai-compile-your-own-model)和[区域占用检测应用](#application-development-ai-tutorial-yolo)。本节的空白输入冒烟测试使用随附的 nano 计算图，输入为 uint8。教程中的 8210 计算图使用 float32、RGB、0–255 的输入。可下载的 `model.py` 实现了预处理、输出解码和模型包检查，`logic.py` 和 `run_video.py` 用于添加应用事件。请勿将一个模型的张量约定直接用于另一个模型。

##### 板载 Edge AI SDK 的 C/C++ 接口 {#application-development-ai-inference-apis--cc-the-on-board-edge-ai-sdk}

镜像已安装 C/C++ SDK，可直接在开发板上编译推理程序，无需交叉编译。

| 物品 | 位置 |
| --- | --- |
| 头文件 | `/usr/include/edgeai/` |
| 静态库 | `/usr/lib/edgeai/` |
| CMake 软件包 | `/usr/lib/cmake/EdgeAI/EdgeAIConfig.cmake` |
| TI 运行时库 | `/opt/ti/edgeai/lib/` |
| 示例和指南 | `/usr/share/edgeai-cpp-examples/`（源码维护在 [mo-examples](https://github.com/inhandnet/mo-examples/tree/master/products/mo62a/ai/edgeai-cpp) 中） |

该镜像专用的 `find_package(EdgeAI)` 配置提供 `EdgeAI::edgeai`。应用的其他依赖需自行处理。随附的 `hello_inference` 示例加载模型目录、执行推理并输出张量。

已安装 SDK 中的注释和较早的源码指南仍提到 ONNX Runtime 1.15，这些说明已过时。当前 C/C++ 库的 `OrtGetApiBase` 报告版本为 1.23.0，与 Python 运行时一致。选择依赖时，请以实测的 [版本对照表](#resource-download-version-map)、实际解析到的库和模型测试结果为依据，避免沿用旧注释。

```bash
cpp_demo_dir=$(mktemp -d /tmp/mo62a-hello-inference.XXXXXX)
cp -a /usr/share/edgeai-cpp-examples/hello_inference/. "$cpp_demo_dir/"
cmake -S "$cpp_demo_dir" -B "$cpp_demo_dir/build"
cmake --build "$cpp_demo_dir/build" --parallel 2
sudo "$cpp_demo_dir/build/hello_inference" \
  -m /opt/model_zoo/ONR-OD-8200-yolox-nano-lite-mmdet-coco-416x416
```

核查时在新建的临时目录中重新构建了该示例并成功复跑。329/329 个节点已卸载，`dets` 含 1000 个 `float32` 元素，`labels` 含 200 个 `int64` 元素。此结果只验证了空白输入示例，未验证检测精度或所有可能的应用。

[![Mo62A 上实际重新构建的 C++ 示例、解析到的 ONNX/YAML 库、全部节点卸载结果和两个输出张量](images/mo62a-manual-299e004034967fdb.png)](images/mo62a-manual-299e004034967fdb.png)

配置时 CMake 警告 `/opt/ti/edgeai/lib` 可能遮蔽系统的 `libyaml-cpp.so.0.8`。`ldd` 显示可执行文件解析到该 TI 目录下的 YAML 和 ONNX 库，本次运行通过。警告尚未确认消除，更改 SDK 或应用依赖时请核实实际加载的库。

最简链接方式如下。

```cmake
cmake_minimum_required(VERSION 3.16)
project(my_infer CXX)
set(CMAKE_CXX_STANDARD 17)
find_package(EdgeAI REQUIRED)
add_executable(my_infer main.cpp)
target_link_libraries(my_infer PRIVATE EdgeAI::edgeai)
```

使用的 API 为 TI 的 `edgeai-dl-inferer`（`#include <ti_dl_inferer.h>`）。从模型目录创建 `DLInferer`，填充输入缓冲区，调用 `run()` 并读取输出。同目录下的 `app_edgeai` 是完整的摄像头到 HDMI 应用，`DEV_GUIDE.md` 提供 SDK 的详细说明。

##### GStreamer 管道 {#application-development-ai-inference-apis--gstreamer-pipelines}

启动器和 `edgeai-gst-apps` 根据 YAML 中的输入、模型和输出设置构建视频应用。已测试的 Python/C++ 路径结合了 GStreamer、推理和应用侧处理，不能保证所有环节都是零拷贝或速度最快。[TI 示例应用指南](https://software-dl.ti.com/processor-sdk-linux/esd/AM62AX/11_01_07_05/exports/docs/edgeai/sample_apps.html)介绍了这些路径与 OpTIFlow 的区别。[运行第一个 NPU 演示](#getting-started-first-npu-demo)记录实际的 Mo62A 管道和开发环境变更。

##### 故障排查 {#application-development-ai-inference-apis--troubleshooting}

| 现象 | 检查内容 |
| --- | --- |
| `Create state function failed -1` | 查看之前的目标端诊断信息，检查版本、模型完整性、算子、内存和共享资源状态。 |
| 权限错误 | 检查提示中指定的设备和进程身份，不能仅凭数字代码确定权限故障。 |
| `Unexpected input data type` | 请匹配 `get_inputs()` 报告的类型。许多模型使用 `uint8` 而非 `float32`。 |
| 卸载节点数少于节点总数 | 检查 CPU 算子及运行时支持情况，再验证结果正确性和耗时。 |
| 初始化或首次调用较慢 | 单独测量初始化耗时。出现停滞时应排查原因，不要直接认定所有延迟都正常。 |
| 并发管道冲突 | 检查资源归属、媒体能力（caps）及队列，正常停止其他测试以隔离问题。 |

##### 相关页面 {#application-development-ai-inference-apis--related-pages}

- [预编译模型](#application-development-ai-model-hub)介绍 `/opt/model_zoo` 的内容。
- [搭建工具链](#application-development-ai-toolchain)介绍如何在电脑上编译模型。
- [已知问题与错误参考](#application-development-ai-known-issues).
- [mo-examples](https://github.com/inhandnet/mo-examples)提供 C/C++ 示例、Python 冒烟测试和区域演示应用脚本的版本化源码。

#### 搭建工具链 {#application-development-ai-toolchain}

这是仓库区域占用检测示例的第 1 步。先在本节安装 x86 工具，然后[编译新的模型包](#application-development-ai-compile-your-own-model)，最后[部署业务应用](#application-development-ai-tutorial-yolo)。使用模型已有的 `person` 类别无需 GPU、替换激活函数或重新训练。

TI 官方仓库为 [TexasInstruments/edgeai-tidl-tools](https://github.com/TexasInstruments/edgeai-tidl-tools)，注意 `tools` 使用复数形式。[AM62A 模型指南](https://software-dl.ti.com/processor-sdk-linux/esd/AM62AX/11_01_07_05/exports/docs/edgeai/inference_models.html#import-custom-models)指出模型编译在 x86 主机上完成。开发板运行编译结果，在 Mo62A 上编译普通 C/C++ 应用是另一项任务。

##### 选择兼容的版本组合 {#application-development-ai-toolchain--select-a-compatible-combination}

!!! warning "一套经过测试的兼容版本组合"
    请将 x86 编译器、计算图、编译产物、目标端运行时与执行提供程序库以及 C7x 固件视为一套部署组件。单独更新某个组件可能导致加载或推理失败。仅匹配 ONNX Runtime 的版本号不足以保证兼容，因为通用 PyPI wheel 包不包含 TI 的执行提供程序。

    版本匹配意味着采用经过测试的组合，各组件的版本号无需完全相同。请勿将开发板的 Python 或 NumPy 替换为主机版本。

| 组件 | 固定的基准版本 | 位置 |
| --- | --- | --- |
| TI 来源 | `11_02_17_00`，提交 `d2be7203e5680298d7f54bcbd38e299d1bc22bfd` | x86 主机 |
| AM62A 编译器 | `REL.TIDL.11.02.17.00`，提交 `6f5289fd1c17cf03ff21caa842c9706a06e11fcc` | x86 主机 |
| 主机 Python 与运行时 | Python 3.10，TI ONNX Runtime 1.23.0 | 隔离的虚拟环境 |
| 主机数据处理库 | NumPy 1.23.0、ONNX 1.14.0、OpenCV 4.10.0.84 wheel 包 | 隔离的虚拟环境 |
| 目标板 | V1.1.0 开发环境，Python 3.13.5、TI ONNX Runtime 1.23.0、NumPy 2.2.4、OpenCV 4.10.0 | Mo62A |
| 目标端固件与库 | 所选 C7x 固件及五个运行时库与 TI 的 `11_02_17_00` 归档文件一致 | Mo62A |

[实测版本对照表](#resource-download-version-map)记录组件清单和二进制比对结果，不能用作未经修改的发布镜像清单。该开发板也安装了 TFLite 2.12.1、TVM 0.18.0 和 DLR 1.13.0。本 ONNX 示例未使用这些模块，仅凭安装情况不能认定这些路径已经验证。

[TI 兼容性表](https://github.com/TexasInstruments/edgeai-tidl-tools/blob/11_02_17_00/docs/sdk_version_compatibility_table.md)将此补丁与 AM62A SDK 11.01.07.05 及配套的目标端更新关联起来。TI 的目标端更新程序会替换库和固件，请勿在 Mo OS 上盲目运行。请保留经过测试的集成配置。

##### 准备隔离的 x86 环境 {#application-development-ai-toolchain--prepare-an-isolated-x86-environment}

下文使用的固定版本（TI 仓库标签、编译器版本、主机 Python 和目标端固件目录）以 `toolchain/versions.json` 的形式保存在 [mo-tools](https://github.com/inhandnet/mo-tools) 仓库中，与 `toolchain/host-setup/` 下的主机设置脚本一起维护。本节提供的下载文件与仓库中的文件一致。

TI 的 CPU 版 Docker 配置使用 Ubuntu 22.04 和 Python 3.10。本教程在 x86 Ubuntu 24.04.4 上使用单独安装的 Python 3.10.20 完成实测。该结果不能证明 TI 支持所有操作系统组合。参考环境见[TI Docker 使用说明](https://github.com/TexasInstruments/edgeai-tidl-tools/blob/11_02_17_00/scripts/docker/README.md)。

请准备带 `venv` 的 Python 3.10，以及 Git、curl、tar、C++ 运行时和 TI 要求的主机库（`libyaml-cpp` 和 GLib）。在 Ubuntu 22.04 上，管理员可用以下命令安装依赖。

```bash
sudo apt-get update
sudo apt-get install git curl tar libyaml-cpp-dev libglib2.0-dev python3.10-venv
```

Ubuntu 24.04 默认的 Python 版本并非 3.10。请勿替换系统解释器，也不要假定上述命令能在该系统上安装 3.10。请单独安装或使用参考容器。如果受管理的 Python 缺少 `ensurepip`，现有 pip 必须支持 `--python`，才能只为新虚拟环境完成初始化。

将[完整源码与输入素材压缩包](https://developer.inhand.com/docs/downloads/ai/mo62a-zone-demo.tar.gz)和[对应校验值](https://developer.inhand.com/docs/downloads/ai/mo62a-zone-demo.tar.gz.sha256)下载到 x86 主机的同一目录。压缩包包含脚本、两段已处理的 CC BY 4.0 视频、配置、测试及署名信息，不含 TI 工具或模型权重。

```bash
sha256sum -c mo62a-zone-demo.tar.gz.sha256
tar -xzf mo62a-zone-demo.tar.gz
cd zone-demo
bash setup_host.sh ./host
source ./activate_host.sh ./host
python -m pip check
```

请使用新目录。安装程序不会替换已有的 `host`。它会克隆官方源码并核对提交，创建虚拟环境，安装固定版本的 TI wheel 包和依赖，再下载并校验 AM62A 工具压缩包。安装过程不使用 sudo，不修改全局 pip，也不访问开发板。运行下载的代码前请先检查 [setup_host.sh](https://developer.inhand.com/docs/downloads/ai/zone-demo/setup_host.sh) 和 [requirements-host.txt](https://developer.inhand.com/docs/downloads/ai/zone-demo/requirements-host.txt)。

[![新建 x86 环境的实际检查结果，包括 TI 源码、编译器版本、Python、执行提供程序和依赖检查](images/mo62a-manual-fa2342bc21d43c5d.png)](images/mo62a-manual-fa2342bc21d43c5d.png)

激活环境时会输出运行时 `1.23.0`，并要求存在 `TIDLCompilationProvider`。预期列表还包含 `TIDLExecutionProvider` 和 `CPUExecutionProvider`。列出执行提供程序只能确认安装情况，无法证明任意计算图都能编译或执行。

##### 重新激活并验证环境 {#application-development-ai-toolchain--reactivate-and-verify-the-environment}

每次新开 x86 shell 时，请进入解压后的 `zone-demo` 目录。

```bash
source ./activate_host.sh ./host
git -C host/edgeai-tidl-tools rev-parse HEAD
cat host/tidl_tools/version.txt
python --version
python -c "import onnxruntime as o; print(o.__file__); print(o.__version__); print(o.get_available_providers())"
```

编译器必须报告 `BRANCH=REL.TIDL.11.02.17.00` 和上文列出的二进制版本提交。激活环境时会设置 `SOC=AM62A`、`TIDL_TOOLS_PATH` 和工具库搜索路径。请勿在此环境中安装通用版 `onnxruntime`，也不要把主机端依赖装到开发板上。

浮点参考计算可以在同一 TI 环境中使用 `--backend cpu`，因为应用会显式选择 `CPUExecutionProvider`。其他模型的训练或导出软件包应安装在单独的环境中。

##### 跟踪上游版本并保持部署基准不变 {#application-development-ai-toolchain--track-upstream-without-changing-the-deployment-baseline}

以下命令检查官方上游状态，不会切换已检出的源码或安装软件包。

```bash
git -C host/edgeai-tidl-tools remote get-url origin
git -C host/edgeai-tidl-tools fetch origin
git -C host/edgeai-tidl-tools ls-remote --tags origin
git -C host/edgeai-tidl-tools describe --tags --exact-match HEAD
```

origin 应为 `https://github.com/TexasInstruments/edgeai-tidl-tools.git`。本教程应保持标签不变。请勿在已正常工作的环境中例行执行 `git pull` 和安装脚本。评估新版本时，请单独核对其 AM62A 兼容性表和所需的目标端更新，并进行回归测试。

##### 编译产物 {#application-development-ai-toolchain--what-compilation-produces}

[![工作流程示意，先在匹配的 x86 环境中校准与编译，再传输完整模型包并在目标板上验证](images/mo62a-manual-78a80c6c7dff5b38.png)](images/mo62a-manual-78a80c6c7dff5b38.png)

原始计算图、匹配的检测元数据、网络与输入输出二进制文件、运行时元数据、校验值和设置应保存在一起。不能仅凭退出状态或产物目录判断成功。请先查看诊断信息并比较主机输出，再按照[编译自己的模型](#application-development-ai-compile-your-own-model)验证开发板。

##### 校准与精度 {#application-development-ai-toolchain--calibration-and-precision}

示例使用单独视频中的 32 帧和三轮校准，以 8 位为基础量化精度，TI 选定的部分输出采用 16 位。因此模型使用混合精度，并非全 8 位。原始架构和激活函数保持不变。仅凭 32 帧校准或完全卸载都无法确定生产环境的精度。

参见[量化指南](https://github.com/TexasInstruments/edgeai-tidl-tools/blob/11_02_17_00/docs/quantization.md)、[编译选项](https://github.com/TexasInstruments/edgeai-tidl-tools/blob/11_02_17_00/docs/model_compilation.md)和[AM62A 算子测试依据](#application-development-ai-known-issues)。请勿将张量名或检测头元数据复制到其他计算图。

##### 应用构建与升级 {#application-development-ai-toolchain--application-builds-and-upgrades}

板载 SDK 可围绕已编译的模型构建 C/C++ 应用，详见[推理 API](#application-development-ai-inference-apis)。若要更新 AI 软件栈，请按以下步骤操作。

1. 保存已验证的模型、镜像和配置。记录编译器标识、导入的运行时、实际解析到的库以及 C7x 固件哈希值。
2. 核查 AM62A 兼容性并配套集成目标端变更。仅替换一个库或 wheel 包无法完成整套更新。
3. 新建独立的主机环境，并在需要时重新编译。切勿将新计算图与旧产物目录混用。
4. 采用新组合前，验证原有基准、CPU 参考结果、主机仿真、目标端输出、任务精度和应用持续运行的表现。

版本不匹配只是故障原因之一，不能仅凭报错就下结论。输入错误、计算图不受支持和编译产物不完整都需单独检查。TI 的[SDK 9.2 升级到 10.0 的 E2E 案例](https://e2e.ti.com/support/processors-group/processors/f/processors-forum/1407278/sk-am62a-lp-model-maker-sdk-9-2-and-10-compatible)记录了一种必须重新编译的情况，不能将其推广到所有补丁。

#### 编译自己的模型 {#application-development-ai-compile-your-own-model}

本教程编译 TI 的预训练 YOLOX-tiny-lite 8210。受测镜像的演示清单中没有该模型，且本节不复用 8200/8220 的预编译产物。请下载原始 ONNX 模型，在 x86 上校准并编译，比对输出，然后将新建的模型包传到 Mo62A。完整视频应用和业务事件见[YOLO 部署与量化](#application-development-ai-tutorial-yolo)。

请先完成[搭建工具链](#application-development-ai-toolchain)。下文除标为板端的命令外，所有命令均在解压后的 `zone-demo` 目录中执行。请让[主机编译器、运行时库和 C7x 固件](#application-development-ai-toolchain--select-a-compatible-combination)保持文档指定的兼容版本组合。

##### 保持架构与权重匹配 {#application-development-ai-compile-your-own-model--keep-architecture-and-weights-matched}

本模型采用 TI 已训练的 Lite 变体，不能通过重命名标准 Ultralytics 导出文件来替代。演示使用已有的 COCO `person` 类别，无需训练。新增业务类别可能需要训练，请在导出 ONNX 和执行 TIDL 编译前训练匹配的架构与权重。替换激活函数并非无损转换，也不能替代训练。

使用其他网络时，请记录来源和许可、训练权重、导出工具及版本、ONNX opset、输入输出约定和 CPU 参考结果。请勿复用本示例的检测元数据或选定的混合精度张量名。算子测试依据和验证范围见[已知问题](#application-development-ai-known-issues)。

##### 1. 下载指定模型 {#application-development-ai-compile-your-own-model--1-download-the-exact-model}

在 x86 主机上执行以下命令。

```bash
source ./activate_host.sh ./host
python -B fetch_model.py --bundle work/bundle
python -B verify_inputs.py
```

`fetch_model.py` 根据[固定版本的模型库源条目](https://github.com/TexasInstruments/edgeai-modelzoo/tree/99f1bd6e434bdde9d26c3b0678ce368e69050ea3/models/vision/detection/coco/edgeai-mmdet)从 TI 下载服务器取得模型及匹配的 `.prototxt`。文件名为 `yolox_tiny_lite_416x416_20220217_model.onnx`。下载路径中的模型库版本 `11_02_00` 与编译器版本含义不同。本节使用版本为 `11_02_17_00` 的工具编译这一特定源模型。

| 物品 | 具体约定 |
| --- | --- |
| 源模型 | TI 模型库修订版本 `99f1bd6e434bdde9d26c3b0678ce368e69050ea3`，模型 ID 为 8210 |
| ONNX | IR 7，opset 11，原始计算图含 418 个节点 |
| 输入 | `input`，float32，NCHW `[1,3,416,416]` |
| 预处理 | RGB 值域 0–255，按宽高比缩放，置于 416 × 416 画布的左上角，用 114 填充其余部分，不除以 255 |
| 输出 | `dets[N,5]` 包含 x1、y1、x2、y2、分数，`labels[N]` 为从零开始的 COCO 类别索引 |
| 检测元数据 | 匹配的 `.prototxt`、`meta_arch_type=6`，行人类别索引为 0 |

下载的 ONNX 文件 SHA256 为 `c9d2a3fdb21bed079a74029441d83235ddd910c82f1e7b9de5a2a5998bc3eeca`，元数据 SHA256 为 `bd8d5558af8c982da135579cd84851f9d95382aab6f089df7a49edacb846f142`。脚本会核对两者，如已有文件的校验值不匹配，脚本会拒绝覆盖。[来源清单](https://developer.inhand.com/docs/downloads/ai/zone-demo/sources.json)记录模型与输入的来源。模型和工具的许可与文档许可相互独立。

##### 2. 分别准备校准与评估输入 {#application-development-ai-compile-your-own-model--2-prepare-separate-calibration-and-evaluation-inputs}

压缩包包含两段处理过的仓库视频，作者为 domdomegg，采用 CC BY 4.0 许可。两段视频来自同一地点和同一天，虽然输入相互分开，但无法构成覆盖广泛的独立精度数据集。请一并保留 [SOURCE.txt](https://developer.inhand.com/docs/downloads/ai/zone-demo/SOURCE.txt)。示例不表示第三方背书，也不指向真实的限制区域。

```bash
python -B prepare_inputs.py --video inputs/calibration.mp4 \
  --count 32 --output work/calibration
python -B prepare_inputs.py --video inputs/evaluation.mp4 \
  --count 8 --output work/evaluation
python -B run_images.py --bundle work/bundle --images work/evaluation \
  --backend cpu --output work/cpu-images
```

选帧工具保存无损 PNG 和 `inputs.json`，记录源文件哈希、帧索引、时间戳和逐帧哈希。CPU 参考步骤通过 `CPUExecutionProvider` 运行原始浮点计算图，将原始 NPZ 张量和解码后的检测框保存到 `results.json`。

解释结果前请先阅读数据约定。应用使用实际缩放比例还原坐标，对于已经完成后处理的输出，不会再次执行 sigmoid 或改用其他 NMS。在分数 ≥0.4 时，CPU 输出在选定的八帧中仅检测到两名行人，尽管画面中还能看到更多较小或被遮挡的人。这是重要的局限，不能作为仓库无人的依据。

##### 3. 在 x86 上量化并编译 {#application-development-ai-compile-your-own-model--3-quantize-and-compile-on-x86}

`compile_model.py` 和 `model.py` 在 [mo-models](https://github.com/inhandnet/mo-models/tree/master/products/mo62a/compile/zone-demo) 中维护，应用侧脚本位于 [mo-examples](https://github.com/inhandnet/mo-examples/tree/master/products/mo62a/ai/zone-demo)。本节下载的教程包也包含相同的文件。

每次变更计算图、校准集或编译器配置时，都应新建模型包。脚本会拒绝覆盖已有的编译产物目录。

```bash
set -o pipefail
python -B -u compile_model.py --bundle work/bundle \
  --calibration work/calibration --iterations 3 2>&1 | tee work/compile.log
python -B inspect_bundle.py --bundle work/bundle
```

在受测主机上，编译需要数分钟。请保留完整日志。使用的配置如下。

| 设置 | 取值与理由 |
| --- | --- |
| 目标板 | AM62A，工具版本 `11_02_17_00` |
| 校准 | 32 帧实际图像，三轮迭代，量化缩放类型为 4 |
| 基础精度 | 8 位 |
| 选用 16 位的输出 | `1033,711,712,713,727,728,743,744,745`，沿用 TI 对该模型的确切配置，仅删除重复的 `728` |
| 检测 | 匹配的元架构 6 元数据，编译器分数下限为 0.3，top-k 为 200 |
| 计算图优化 | 编译与执行时均禁用 ONNX Runtime 优化 |

模型使用混合精度，并非全 8 位网络。架构和权重均未改变。输出选择依据[TI 对该源模型的确切配置](https://github.com/TexasInstruments/edgeai-modelzoo/blob/99f1bd6e434bdde9d26c3b0678ce368e69050ea3/models/vision/detection/coco/edgeai-mmdet/yolox_tiny_lite_416x416_20220217_model_config.yaml)，并非靠猜测确定的变通方案。请勿将这些输出名直接用于其他模型。公布的参考精度不能视为 Mo62A 实测结果或本段视频的精度。

[![实际编译日志检查，显示 32 帧校准数据、三轮迭代、编译完成状态和保留的编译器警告](images/mo62a-manual-b42c09b7ce20db10.png)](images/mo62a-manual-b42c09b7ce20db10.png)

实测编译已完成，但产生了两条 `Requested output data convert layer is not added ... not optimal` 警告。记录中保留了这些警告，未确认优化问题已修复。固定版本的 TI 封装代码还报告运行时输入输出校验已关闭。应用自行检查输入形状和类型、模型包哈希、输出形状、数值是否有限、标签和分数。请勿移除这些检查。

仅凭产物目录或成功提示无法通过验收。请检查错误与警告，然后比对主机和板端输出。若编译失败，请立即停止并保留日志，切勿部署不完整的产物。

##### 4. 检查模型包和主机输出 {#application-development-ai-compile-your-own-model--4-inspect-the-bundle-and-host-outputs}

模型包包含 `model/`、`artifacts/` 和 `bundle.json`。清单记录编译器版本、精度选择、完整校准清单以及每个可部署模型和产物文件的哈希值。请勿只移动 `.bin` 文件，也不要将其与其他 ONNX 计算图混用。

```bash
python -B inspect_bundle.py --bundle work/bundle
python -B run_images.py --bundle work/bundle --images work/evaluation \
  --backend tidl --output work/host-images
python -B compare_detections.py --cpu work/cpu-images/results.json \
  --quantized work/host-images/results.json --output work/agreement.json
```

主机 TIDL 运行的是仿真，速度可能远低于板端，不能代表 Mo62A 的性能。变换后提交给执行提供程序的计算图报告 326/326 个节点位于一个 TIDL 子图中，这与原始 ONNX 计算图的 418 个节点是不同的计数。

[![实际模型包校验值和校准记录检查，以及 CPU 与量化模型的检测一致性对比](images/mo62a-manual-d7bd94d730036caa.png)](images/mo62a-manual-d7bd94d730036caa.png)

在八个固定帧上，CPU 与量化模型检测的行人数一致。分数 ≥0.4 时，两组匹配框的 IoU 约为 0.943 和 0.967。两种输出均有六帧未检测到目标。这些数据只反映结果一致性，无法给出真实标注、召回率或 mAP，也不能忽略可见的漏检或证明生产精度。

##### 5. 传输到 Mo62A 并验证 {#application-development-ai-compile-your-own-model--5-transfer-and-verify-on-mo62a}

先停止其他推理应用，并确认[已验证的模型](#application-development-ai-inference-apis)仍能正常运行。本教程无需更新开发板软件。在开发板上新建一个归当前用户所有的目录。

```bash
mkdir "$HOME/mo62a-zone-demo"
```

如果该目录已存在，请停止操作，为后续所有命令改用新的项目名。不要将新产物合入旧部署目录。在主机上替换为自己的 SSH 用户名和可访问的开发板地址。

```bash
scp -r work/bundle work/evaluation work/host-images \
  model.py logic.py run_images.py run_video.py inspect_bundle.py zone.json SOURCE.txt \
  YOUR_USERNAME@BOARD_IP_ADDRESS:mo62a-zone-demo/
scp inputs/evaluation.mp4 YOUR_USERNAME@BOARD_IP_ADDRESS:mo62a-zone-demo/
```

在开发板的 shell 中执行以下命令。

```bash
cd "$HOME/mo62a-zone-demo"
python3 -B inspect_bundle.py --bundle bundle
python3 -c "import onnxruntime as o; print(o.__version__); print(o.get_available_providers())"
sudo python3 -B run_images.py --bundle bundle --images evaluation \
  --backend tidl --compare host-images --output results-images
```

`--compare` 要求每个已传输帧的两个原始输出张量与主机 TIDL 输出完全一致。推理前会校验输入和模型包的哈希值。目标板测试必须运行完成，不能只创建会话。

[![查看保存的 Mo62A 测试结果，显示 八个目标端样本与主机 TIDL 输出的比对情况](images/mo62a-manual-43c358e44711b224.png)](images/mo62a-manual-43c358e44711b224.png)

若首次推理停滞或失败，请停止实验，保留日志并核实原先的基准。未制定恢复方案前，请勿反复复位远端处理器、替换软件包或重启。之后继续阅读[完整视频应用](#application-development-ai-tutorial-yolo)，了解事件、输出媒体和重复运行的验收方法。

##### 将本流程应用于自己的项目 {#application-development-ai-compile-your-own-model--adapt-the-recipe-to-your-own-project}

对于新类别，先训练和导出模型，再根据原框架的参考结果验证浮点计算图。对于已有类别，摄像头位置、输入分辨率和有代表性的校准数据有时比调整业务阈值更重要。请勿假设为其他 TI SoC 编译的模型也适用于 AM62A。

投入生产前，请使用独立标注且具有代表性的数据测量量化前后的任务精度，并测试丢帧、遮挡、光照变化、空场景和长时间运行。本示例不具备经过认证的安全功能、身份跟踪或自动设备控制功能。

TI 参考资料包括[AM62A 模型指南](https://software-dl.ti.com/processor-sdk-linux/esd/AM62AX/11_01_07_05/exports/docs/edgeai/inference_models.html)、[指定标签的编译选项](https://github.com/TexasInstruments/edgeai-tidl-tools/blob/11_02_17_00/docs/model_compilation.md)、[检测元数据](https://github.com/TexasInstruments/edgeai-tidl-tools/blob/11_02_17_00/docs/od_meta_arch.md)和[E2E 编译诊断示例](https://e2e.ti.com/support/processors-group/processors/f/processors-forum/1423887/sk-am62a-lp-issue-with-the-network-compilation-with-edgeai-tensorlab-tidl_e_dataflow_info_null-network-compiler-returned-with-error)。论坛案例说明的是具体故障，不能证明本节计算图或任意自定义导出文件都有效。

#### YOLO 部署与量化 {#application-development-ai-tutorial-yolo}

构建一个便于检查的小型业务应用。检测 COCO 已有的 `person` 类别，逐一判断检测结果是否位于可配置的图像区域内，并写入经过去抖的占用事件，供仪表盘展示或操作员在队列中复核。可下载的项目包含源码、配置、两段已获许可的输入视频和测试。

这是“[x86 工具链](#application-development-ai-toolchain) → [新模型编译与目标端比对](#application-development-ai-compile-your-own-model) → 板端应用”连续教程的最后阶段。使用的是新编译的 TI YOLOX-tiny-lite 8210，未使用镜像随附的 8200/8220 模型。对于这一已有类别，无需替换激活函数或重新训练，[架构与训练权重保持匹配](#application-development-ai-compile-your-own-model--keep-architecture-and-weights-matched)。

!!! warning "仅用于演示，不能作为安全系统"
    仓库视频是第三方开放许可素材，不代表 Mo62A 客户部署案例或第三方背书。标出的区域仅作示意，不代表真实限制区域。画面中可以看到漏检，尤其是较小或被遮挡的行人。区域清空事件和空检测列表均不能证明区域安全或无人。请勿将本示例连接到机械设备或安全联锁装置。

##### 1. 完成模型验收步骤 {#application-development-ai-tutorial-yolo--1-finish-the-model-acceptance-steps}

继续前，请完成上一节的 CPU 检查、32 帧三轮校准、主机 TIDL 检查和八帧目标端比对。模型采用 8 位基础量化，部分输出为 16 位，并非全 8 位。

全部八张图像的两个原始输出张量均通过目标端比对。执行提供程序报告一个子图，已卸载 326/326 个节点。这个结果只描述推理计算图。本应用的解码、缩放与填充、坐标还原、区域规则、绘图和视频写入仍使用 CPU。

在开发板上，传输后的项目包含以下内容。

```text
mo62a-zone-demo/
  bundle/               # original model, fresh artifacts, bundle.json
  evaluation/           # eight exact PNG inputs and their manifest
  host-images/          # x86 TIDL reference outputs
  evaluation.mp4        # new warehouse input, not the first-NPU-demo video
  model.py  logic.py  run_images.py  run_video.py
  inspect_bundle.py  zone.json  SOURCE.txt
```

使用[版本对照表](#resource-download-version-map)中已有的 V1.1.0 开发软件栈。[兼容版本组合](#application-development-ai-toolchain--select-a-compatible-combination)涵盖主机工具、目标端库和 C7x 固件。请勿在开发板上安装 x86 依赖，也不要用通用 wheel 包替换板端 TI ONNX Runtime。测试前请停止其他推理应用。

##### 2. 检查输入并配置区域 {#application-development-ai-tutorial-yolo--2-check-the-input-and-configure-the-region}

在板端 shell 中执行以下命令。

```bash
cd "$HOME/mo62a-zone-demo"
python3 -B inspect_bundle.py --bundle bundle
printf '%s  %s\n' \
  fba367bfad48335444a236123afde022c28dd7ed4dce9d9b1422179d295d49c5 \
  evaluation.mp4 | sha256sum -c -
cat zone.json
```

随附配置如下。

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

坐标按图像尺寸归一化，`[0,0]` 为左上角，`[1,1]` 为右下角。顶点须沿严格凸多边形的边界依次排列。应用通过每个人员检测框底边的中点判断目标是否在区域内，落在边界上也计入。这是图像空间的近似判断，不能代表经过标定的地面位置。

区域内连续 0.5 秒检测到人员时，发出 `zone_occupied`。进入占用状态后，连续 0.5 秒未检测到区域内有人员时，发出 `zone_cleared`。这些时长按源视频时间戳计算，不使用较慢的实际处理时钟。程序不识别或跟踪个人，同一段区域占用时间可涉及多人。

编译器的检测分数下限为 0.3，因此应用接受 0.3 到 1.0 之间的阈值，含两个端点。调低 JSON 中的阈值也无法找回编译后处理阶段已丢弃的检测框。提高阈值可能减少误检，但会增加漏检。更换输入后，请重新绘制区域，并验证检测和事件行为。

##### 3. 在 Mo62A 上运行完整视频 {#application-development-ai-tutorial-yolo--3-run-the-full-video-on-mo62a}

示例以无显示器方式运行，无需 HDMI、实时摄像头、IMX219 初始化或显示服务器。每次运行都请使用新输出目录。

```bash
set -o pipefail
sudo python3 -B -u run_video.py \
  --bundle bundle --video evaluation.mp4 --config zone.json \
  --backend tidl \
  --credit 'Video: domdomegg / Wikimedia Commons / CC BY 4.0 | Illustrative ROI; no endorsement' \
  --output results-video-1 2>&1 | tee run-video-1.log
```

请将 `SOURCE.txt` 与输入素材及任何再分发的结果一并保留。程序会检查模型和编译产物的完整性，写入逐帧记录，保存事件发生时的实际画面，并打印最终摘要。运行成功须报告 `completed: true` 且处理完全部 611 帧，仅创建会话不能算作成功。一次只运行一个推理实例。

下方视频来自应用在 Mo62A 上的实际输出。页面使用带封面的视频元素，没有在录像上再叠加一张静态图。MP4 由板端输出的 MJPEG 视频转码而来，未改变检测结果或事件时间。

[![Mo62A 上运行 YOLOX-tiny-lite 的仓库区域占用检测实际输出，以源视频速度播放](images/mo62a-manual-24dcf730d40a0962.jpg)](https://developer.inhand.com/docs/img/application-development/ai/mo62a-zone-result.mp4)

[下载结果视频](https://developer.inhand.com/docs/img/application-development/ai/mo62a-zone-result.mp4)

播放时保留源视频时间轴，因此帧率为 30 fps。实际处理速度约为 7.8 fps，未达到实时 30 fps。画面中显示的推理调用毫秒数仅是全部耗时的一部分。

事件动画短预览（源视频第 6–10 秒，帧率降至 8 fps）

[![占用和清空事件前后板端实际输出的缩短版动画，并非实时摄像头画面](images/mo62a-manual-0c752a04297196d9.gif)](https://developer.inhand.com/docs/img/application-development/ai/mo62a-zone-preview.gif)

##### 4. 读取业务输出 {#application-development-ai-tutorial-yolo--4-read-the-business-outputs}

| 输出 | 用途 |
| --- | --- |
| `events.jsonl` | 每次占用或清空状态变化生成一个 JSON 对象，供其他应用读取 |
| `events.csv` | 以表格形式查看相同的状态变化 |
| `frames.jsonl` | 每个已处理帧的时间戳、检测到的人员、是否位于区域内及区域状态 |
| `summary.json` | 完成或失败状态、版本、输入哈希、设置、计时和最终状态 |
| `annotated.avi` | 板端渲染的 MJPEG 视频，无需硬件编码器 |
| `first-frame.jpg`, `event-0001.jpg`, `event-0002.jpg` | 本次运行实际的首帧和事件帧记录 |

在开发板上读取结果。

```bash
python3 -m json.tool results-video-1/summary.json
cat results-video-1/events.jsonl
cat results-video-1/events.csv
```

重复测试中，从源视频时间 6.867 s 开始检测到目标，7.367 s 发出 `zone_occupied`，8.667 s 发出 `zone_cleared`。记录的 `occupancy_duration_s` 为 1.3 s，表示清空去抖开始前最后确认的占用时长，不能理解为两次事件发出时刻的间隔，也不能衡量人员在真实区域内的实际停留时间。

[![核查 Mo62A 实际处理完整视频的完成状态、处理速度及两次占用状态变化事件](images/mo62a-manual-593e89d4f6e00305.png)](images/mo62a-manual-593e89d4f6e00305.png)

下图是实际的清空事件帧。清空状态取决于检测器和配置的规则，不能证明没有人在场。

[![Mo62A 发出清空事件时的实际输出，图中仍显示示意区域，无法证明现场安全](images/mo62a-manual-5fe8b8ee82e2803f.jpg)](images/mo62a-manual-5fe8b8ee82e2803f.jpg)

用于仪表盘时，可读取事件记录并附上对应的现场图像帧供人工复核。集成前，请自行增加送达确认、重复事件处理、数据保留与访问控制以及健康状态监测。示例有意不设置外部报警接收端、云端凭据或机器控制输出。

文件结束、解码失败或应用故障均须作为单独的离线或故障状态处理。这些情况不会生成模拟的清空事件。请检查 `completed`、进程退出状态和 `last_zone_state`，不能因 JSON 没有新增行就判定区域无人。启动失败时，程序可能在生成摘要前退出，因此缺少摘要同样应计为失败。

##### 5. 取回并检查结果 {#application-development-ai-tutorial-yolo--5-retrieve-and-inspect-the-result}

在主机上执行以下命令。

```bash
scp -r YOUR_USERNAME@BOARD_IP_ADDRESS:mo62a-zone-demo/results-video-1 .
scp YOUR_USERNAME@BOARD_IP_ADDRESS:mo62a-zone-demo/SOURCE.txt .
```

使用兼容的播放器打开 `annotated.avi`。如需在浏览器中播放，请在主机上转码并保持源帧率不变。

```bash
ffmpeg -n -i results-video-1/annotated.avi \
  -c:v libx264 -crf 22 -pix_fmt yuv420p -movflags +faststart \
  -an results-video-1.mp4
```

请检查两个事件帧以及完整视频序列，包括漏检情况。结合原始输入和时间戳，区分检测器行为与业务规则错误。视频中出现检测框并不能证明结果准确。

##### 6. 重复运行并解读测量数据 {#application-development-ai-tutorial-yolo--6-repeat-and-understand-the-measurements}

本示例连续完整运行了三次，每次处理 611 帧，事件时间戳和检测结果均一致。测试前后均核查了原先安装的 YOLOX 基准模型，运行期间无需更新固件或软件包，也无需重启。此次短期重复性测试不能代替多日耐久性验证。

实测结果和可下载的记录见[性能与基准测试](#application-development-ai-benchmarks--newly-compiled-warehouse-application)。计时范围包括 OpenCV 解码、预处理、同步推理、区域规则、绘图和 MJPEG/文件输出，不含会话创建。没有测量功耗，也没有用标注数据评估精度。请勿仅用推理延迟换算应用帧率。

自行部署时请注意以下事项。

1. 采用合适且固定的摄像头视角以及独立标注的代表性数据。示例视频中的摄像头略有移动，因此固定的图像区域仅供示意。
2. 在遮挡、小目标、空场景和光照变化等条件下测量漏检、误检以及事件的精确率和召回率。
3. 对比浮点与量化输出后，继续评估完整模型的任务指标。仅有数值一致性还不够。
4. 测试断流、重启与恢复、存储限制、并发负载和持续运行。使用实时摄像头时，请采用实际采集时间戳，并单独测试解码与显示管道。
5. 对于模型无法识别的新类别，请训练并导出匹配的模型。本示例不检测缺陷、不识别工人身份，也无法判断个人防护装备是否合规。

##### 来源、许可与 TI 指导 {#application-development-ai-tutorial-yolo--sources-licenses-and-ti-guidance}

两段视频均由 domdomegg 创作，采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 许可。

- [Loading docks 1](https://commons.wikimedia.org/wiki/File:Amazon_warehouse_BHX4_loading_docks_1.webm)，修订号 929950166，用于评估和演示。从 x=0、y=300 处裁剪为 1280 × 720。
- [Loading docks 2](https://commons.wikimedia.org/wiki/File:Amazon_warehouse_BHX4_loading_docks_2.webm)，修订号 929950182，用于校准。从 x=100、y=250 处裁剪为 1280 × 720。

两段视频均转为恒定 30 fps 的 H.264，并移除音频。结果视频增加了模型检测标记、示意区域、时间戳和署名信息。预览已缩短并调整尺寸。完整 URL、原始文件与衍生文件的哈希以及修改说明见 [SOURCE.txt](https://developer.inhand.com/docs/downloads/ai/zone-demo/SOURCE.txt) 和 [sources.json](https://developer.inhand.com/docs/downloads/ai/zone-demo/sources.json)。分享时请保留署名。版权许可不会自动授予商标权、隐私权或肖像等人格权益。本示例不表示双方存在关联、客户部署关系或背书。

[AM62A 模型指南](https://software-dl.ti.com/processor-sdk-linux/esd/AM62AX/11_01_07_05/exports/docs/edgeai/inference_models.html)介绍主机端导入和模型元数据。TI 的[YOLO 的 E2E 讨论](https://e2e.ti.com/support/processors-group/processors/f/processors-forum/1443278/sk-am62a-lp-how-to-run-yolov8-v11-in-this-board)讨论了特定版本对架构和训练的要求，不能据此认定任意导出文件都受支持。本节结论仅限于指定模型和 Mo62A 的实测结果。

#### 已知问题与错误参考 {#application-development-ai-known-issues}

请区分 TI 对受支持算子的限制、具体测试套件的结果以及本地观察到的故障，三者不能互相替代。

!!! info "版本范围"
    源码核查采用 `edgeai-tidl-tools` 的 `11_02_17_00` 标签和 AM62A SDK 11.01.07.05 指南。本地实验使用安装 TI ONNX Runtime 1.23.0 的 V1.1.0 开发环境。[版本对照表](#resource-download-version-map)区分了开发板实际软件包和 TI 参考配置，例如 TFLite 2.12.1 与 2.12.0 的差异。较早 SDK 版本的论坛答复仅供参考，不能作为当前 Mo62A 实测结果的证明。

##### 仔细阅读算子报告 {#application-development-ai-known-issues--read-the-operator-reports-carefully}

此标签的[8 位报告](https://github.com/TexasInstruments/edgeai-tidl-tools/blob/11_02_17_00/test/reports/Operator_Test_Report_AM62A_8bits.xlsx)和[16 位报告](https://github.com/TexasInstruments/edgeai-tidl-tools/blob/11_02_17_00/test/reports/Operator_Test_Report_AM62A_16bits.xlsx)在 `Versions` 工作表中标明了 AM62A、SDK 11.01.07.05 和 TIDL 工具/固件 `REL.TIDL.11.02.17.00`。以下为部分 `Summary` 结果。

| 算子用例 | 8 位目标端通过数 / 总数 | 16 位目标端通过数 / 总数 |
| --- | --- | --- |
| Relu、HardSwish（各自） | 22 / 22 | 22 / 22 |
| Sigmoid | 0 / 22 | 22 / 22 |
| LeakyRelu | 0 / 32 | 32 / 32 |
| Acos、Asin、Asinh、Exp、Log、Mish（各自） | 0 / 22 | 22 / 22 |
| Tan | 0 / 22 | 8 / 22 |

这些数字为测试用例统计，不能据此对整个算子作永久性的支持判断。

- `Tan` 未通过全部 16 位用例。
- 8 位 `Sigmoid` 在主机上也只有 0/22 个用例通过，不能称作“电脑端正确，仅板端失败”。
- 仅凭 `TargetPass` 无法证明启用了加速。例如 16 位 `ConvTranspose` 在目标端通过了 2116 个用例，但 TIDL 卸载数为零。

先打开 `Versions`，再逐个查看算子工作表，对比 `TIDL Offload`、`Host Inference` 和 `Target Inference`。每个用例都有输入形状、数据类型和属性记录。单看 `Failed` 无法区分计算图创建失败和输出精度不达标，因为[测试框架](https://github.com/TexasInstruments/edgeai-tidl-tools/blob/11_02_17_00/test/tidl_unit/README.md#evaluation-metrics)还会将数值输出与参考输出比较。判断原因前请先保留对应的运行日志。

请使用所选版本的报告，避免引用其他标签的结果。新标签可能暂时没有报告。例如，[`11_02_21_00` 报告说明文件](https://github.com/TexasInstruments/edgeai-tidl-tools/blob/11_02_21_00/test/reports/README.md)明确写明报告尚不可用。这不能证明之前失败的用例已修复，也不会改变本节采用的固定基准。

同一标签的[算子表](https://github.com/TexasInstruments/edgeai-tidl-tools/blob/11_02_17_00/docs/operators.md)列出 Sigmoid 和 LeakyRelu 的支持条件，并明确排除 AM62A 上的 16 位反卷积。若支持条目与测试结果看似冲突，请检查计算图属性、精度、卸载情况和结果准确性。

##### 关于 16 位和 YOLO 的结论 {#application-development-ai-known-issues--16-bit-and-yolo-conclusions}

AM62A 的推理精度并不限于 8 位。TI 在[这条 E2E 答复](https://e2e.ti.com/support/processors-group/processors/f/processors-forum/1407278/sk-am62a-lp-model-maker-sdk-9-2-and-10-compatible)中确认量化精度最高可达 16 位。这不能保证所有 16 位计算图都可用，也不构成对 Mo62A 新开展的 16 位验证。

请勿根据一份算子报告推断所有 YOLOv8/YOLO11 计算图都会失败。TI 的[AM62A YOLO 讨论](https://e2e.ti.com/support/processors-group/processors/f/processors-forum/1443278/sk-am62a-lp-how-to-run-yolov8-v11-in-this-board)介绍了特定版本配置、架构变更、重新训练及检测头元数据，不能作为任意导出文件都兼容的证明。[本地 YOLO 教程](#application-development-ai-tutorial-yolo)验证了一个新编译的 TI YOLOX-tiny-lite 8210 模型和一个仓库演示应用，未验证任意上游导出文件。

###### 验证完整模型 {#application-development-ai-known-issues--validate-the-whole-model}

算子测试不能代替完整检测器的验证。请检查实际导出的计算图、编译器融合情况、输入形状、精度、目标端执行情况和任务准确性。选择 16 位输出还可能改变相邻层的精度，请检查编译后的计算图和实测资源用量。

更换激活函数并非无损转换。优先选择架构与训练权重匹配的模型。更改架构时，需要先调整训练框架并评估精度，再导出和编译。编辑生成的 TIDL 二进制文件无法替代训练流程。

##### 编译器限制与本地观察结果 {#application-development-ai-known-issues--compiler-constraints-and-local-observations}

| 依据 | 可得出的结论 | 无法据此认定的事项 |
| --- | --- | --- |
| TI 关于卷积填充大于输入宽度的说明 | AM62A 对此配置有限制 | 所有含卷积的计算图都无法运行 |
| 本地自定义 ResNet18 实验 | 虽生成了产物，仍有诊断报错，板端运行未完成 | 已确认根因或 ResNet 存在永久限制 |
| 本地排除模型清单 | 镜像排除了特定模型条目 | 整个架构系列都不受支持 |
| 主机端成功提示 | 某个阶段报告成功 | 目标板输出正确、精度达标或运行稳定 |
| 新的 YOLOX-tiny-lite 8210 编译部署流程 | 32 帧校准，主机与目标板原始输出一致，三次完整运行视频 | 基于标注数据的精度、任意模型支持情况或长期运行能力 |

改写计算图可能改变数值结果。请将优化后的计算图与其专用产物一起保留并重新验证输出。请勿将一个计算图与另一个计算图编译出的产物混用。

[![主机实际实验中诊断错误和产物名称同时出现，不能据此认定部署成功](images/mo62a-manual-cebab4c6a4f42321.png)](images/mo62a-manual-cebab4c6a4f42321.png)

自定义实验失败后，必须停止其实验进程并重启，才能成功重新运行随附模型。根因仍未解决，TI 尚未确认这是缺陷。

单独的[成功的 8210 编译记录](#application-development-ai-compile-your-own-model)中保留了两条 `Requested output data convert layer is not added ... not optimal` 警告。尽管有这些诊断信息，主机与目标板的输出比对和重复视频运行均通过。此处未认定优化问题已经解决。无论这次的成功结果还是之前的失败，都不能推广到所有模型。

##### 检查模型排除记录 {#application-development-ai-known-issues--inspect-the-excluded-model-record}

```bash
cat /opt/model_zoo/unsupported_models.txt
```

已安装的文件列出被排除的具体 TFLite/TVM 条目、一个高延迟分割模型及一次导入器失败。部分排除原因与性能相关，并非无法执行。这是镜像维护记录，不能视为 TI 通用兼容性清单。

##### 结合上下文诊断错误 {#application-development-ai-known-issues--diagnose-errors-in-context}

请保留编译器与应用日志、模型和产物校验值、版本清单及目标端日志。如果安装了远端日志工具，可用它查看固件消息。

```bash
sudo /opt/vision_apps/vx_app_arm_remote_log.out
```

按 Ctrl+C 停止查看。模型、网络层和运行时诊断方法见[TI 调试指南](https://github.com/TexasInstruments/edgeai-tidl-tools/blob/11_02_17_00/docs/debugging.md)。

| 现象 | 检查方向，原因可能不唯一 |
| --- | --- |
| `Create state function failed`, `algInit failed` | 此前的目标端错误、兼容版本、模型完整性、算子限制、运行时内存和并发用户 |
| `algAlloc failed` | 检查分配诊断信息与资源使用情况，不能直接断定是算子不受支持 |
| 符号缺失或 `Could not load function` | 核实已加载的库路径和 ABI 兼容性，保留准确的符号名和错误信息 |
| `user_data_object` 类型错误 | 预期的对象类型及集成的 TIOVX/TIDL 库 |
| Permission denied（权限被拒绝） | 核对指定设备或文件和服务身份，使用适当的访问控制，切勿将设备设为所有用户可写 |
| 数值返回码，例如 `-16` | 核对 API 及随附日志。该返回码无法唯一指向“非 root 用户” |
| 张量类型或形状与预期不符 | 检查实际张量、元数据和 TI 封装代码的输入输出要求 |
| 检测元数据或 prototext 错误 | 检查路径、格式、计算图与检测头的对应关系以及编译器选项 |
| 帧率下降或管道停滞 | 检查媒体能力（caps）、排队情况、资源共享及日志。不能直接归因于某个缩放器或信号问题 |

TI 的[AM62A 数据流](https://software-dl.ti.com/processor-sdk-linux/esd/AM62AX/11_01_07_05/exports/docs/edgeai/edgeai_dataflows.html)包含多个缩放器元素。不能一概认定两个缩放器元素一定会冲突。

##### 运行时设置与恢复 {#application-development-ai-known-issues--runtime-settings-and-recovery}

固定版本的[ONNX 封装代码](https://github.com/TexasInstruments/edgeai-tidl-tools/blob/11_02_17_00/runtimes/tidl_wrapper/python/onnxrt/onnxrt_wrapper.py)为 ONNX Runtime 1.23.0 设置了 TI 专用的输入输出校验选项。请遵循[Python 示例](#application-development-ai-inference-apis)，包括显式检查张量。这些选项不能用于解决无关错误。

确保计算图优化设置与编译产物一致。CPU 回退需要相应的 CPU 实现。卸载比例较低本身不代表推理失败。

请正常停止应用以释放资源。若实验停滞，请保留诊断信息，停止该实验并检查已验证的模型。请勿把复位远端处理器或替换固件当作常规修复手段，其他应用可能也在使用这些共享资源。

TI 在另一个[AM62A SDK 9.2 的 E2E 案例](https://e2e.ti.com/support/processors-group/processors/f/processors-forum/1451931/processor-sdk-am62a-using-the-am62a-chip-development-board-for-ai-model-development-i-encountered-a-runtime-issue-and-seek-assistance)中说明，退出不完整可能导致远端资源仍被占用，建议在信号处理代码中显式清理资源。按 Ctrl+C 并不能保证所有程序都完成清理。这个较早的案例提示应检查资源状态，但无法确定本地 ResNet18 实验失败的原因。

#### 性能与基准测试 {#application-development-ai-benchmarks}

请针对应用中希望改进的环节进行测量。模型调用延迟、视频管道实际完成的帧率和精度得分分别回答不同的问题，三者不能相互替代。

##### 测量范围 {#application-development-ai-benchmarks--measurement-scope}

| 指标 | 包含内容 | 无法据此确定 |
| --- | --- | --- |
| 推理调用延迟 | 同步 `session.run` 调用前后的实际经过时间，包括运行时开销和受支持的 CPU 回退 | 摄像头或视频帧率、预处理耗时、模型精度 |
| 应用吞吐量 | 从输入解码到完成应用处理的帧数 | 仅由 NPU 硬件执行的耗时 |
| 系统 CPU 忙碌率 | 测量时间段内全部四个 CPU 内核的活动情况 | 功耗或单一进程的资源占用 |
| 精度 | 依据标注验证数据计算的任务指标 | 延迟或持续吞吐量 |

以下数据来自一套运行 Linux 6.12.35、TI ONNX Runtime 1.23.0 和 TIDL 11_02_17_00 的 V1.1.0 开发环境。这些是观察结果，不能视为有保证的性能限值。[版本对照表](#resource-download-version-map)记录的是后续只读检查得到的软件栈清单，不能代替未经修改的镜像清单，也不能将初次计时未记录的软件包版本追溯补入原始数据。

##### 复现推理调用计时 {#application-development-ai-benchmarks--reproduce-inference-call-timing}

将 [benchmark-inference.py](https://developer.inhand.com/docs/downloads/ai/benchmark-inference.py) 下载到开发板。持续维护的脚本和原始结果记录位于 [mo-models](https://github.com/inhandnet/mo-models/tree/master/products/mo62a/benchmarks) 仓库。请先停止其他推理应用，再运行以下命令。

```bash
sudo python3 benchmark-inference.py \
  /opt/model_zoo/ONR-OD-8200-yolox-nano-lite-mmdet-coco-416x416 \
  --warmup 5 --runs 100 --output nano.json
```

改用 `ONR-OD-8220-yolox-s-lite-mmdet-coco-640x640` 和新的输出路径（例如 `small.json`）重复执行。脚本会拒绝覆盖已有结果。

脚本会在禁用计算图优化的情况下创建 TIDL 会话，分配形状正确的全零输入，完成预热，再用单调时钟测量 100 次同步调用。计时不含会话创建和输入分配。脚本会检查输出值是否有限，然后保存每个样本、模型校验值、运行时版本、CPU 频率和温度读数。

空白输入只用于计时，不能作为有代表性的校准数据，也无法证明检测精度。请检查运行时的卸载报告。两次测试均报告在一个 TIDL 子图中卸载了 329/329 个节点。仅请求使用执行提供程序不能保证任意网络都能完全卸载。

| 模型 | 输入 | 平均值 | 中位数 | p95 |
| --- | --- | --- | --- | --- |
| YOLOX-nano-lite (8200) | 416 × 416 | 10.900 ms | 10.902 ms | 10.980 ms |
| YOLOX-S-Lite (8220) | 640 × 640 | 40.402 ms | 40.406 ms | 40.530 ms |

[![在 Mo62A 上对 YOLOX-nano-lite 和 YOLOX-S-Lite 各预热五次后，实测 100 次推理调用](images/mo62a-manual-37b04fe5648a0ad2.png)](images/mo62a-manual-37b04fe5648a0ad2.png)

计时起止两端的 CPU 频率均为 1.4 GHz。各次运行采样的温区读数约为 52–57 °C。起止两端的频率样本无法证明整个计时区间内频率从未变化。较早一次 nano 测试平均为 10.523 ms。重复测量会有差异，请勿将最后一位小数视为产品规格。

可下载完整结果 [nano 的 JSON 记录](https://developer.inhand.com/docs/downloads/ai/benchmark-nano.json) 和 [small 的 JSON 记录](https://developer.inhand.com/docs/downloads/ai/benchmark-small.json)。计时循环内没有截屏，两个命令均结束后才截取终端画面。

##### 视频应用对比 {#application-development-ai-benchmarks--video-application-comparison}

[第一个 NPU 演示](#getting-started-first-npu-demo--cc-and-python-same-model-same-video)使用相同的道路视频、8220 模型和配置，另行比较了 C/C++ 与 Python 后端。每次运行先舍弃 600 个完成帧，再测量 600 帧。两个后端各运行三次，交替进行。

| 后端 | 实际完成帧率 | 系统 CPU 忙碌率 | 平均推理调用耗时 |
| --- | --- | --- | --- |
| C/C++ | 21.70 fps | 31.42% | 41.46 ms |
| Python | 17.86 fps | 31.25% | 41.51 ms |

这些测量使用了对应教程中所述的开发板硬件解码修复，不能代表未经修改的镜像，也不能据此对两种语言作普遍的性能排名。两个后端都使用 TIDL，但运行时调用前后的预处理、后处理和调度不同。

[![Mo62A 上 YOLOX-S-Lite 道路视频应用的实际 HDMI 输出，此截图另行采集，未在计时期间截取](images/mo62a-manual-769d4f8b1cdbb0e6.png)](images/mo62a-manual-769d4f8b1cdbb0e6.png)

[六次运行的对比数据](https://developer.inhand.com/docs/downloads/npu-demo/backend-comparison.json)记录输入校验值、配置、CPU 统计和温度。该实验记录的温度约为 76–85 °C，请与上文耗时更短、温度更低的计时测试区分开。此次未测量功耗。

##### 新编译的仓库应用 {#application-development-ai-benchmarks--newly-compiled-warehouse-application}

[仓库应用教程](#application-development-ai-tutorial-yolo)使用新校准的 YOLOX-tiny-lite 8210 模型包，并非上文两个随附模型。连续三次离线运行处理同一段 611 帧、1280 × 720 的视频，均在一个 TIDL 子图中卸载 326/326 个节点。未舍弃预热样本，包含首次调用。这些测试只检查短期重复性，未测试耐久性，也未以标注数据评估精度。

| 运行序号 | 耗时 | 处理帧率 | 平均调用耗时 | 调用耗时第 95 百分位数 |
| --- | --- | --- | --- | --- |
| 1 | 77.620 s | 7.872 fps | 17.616 ms | 17.987 ms |
| 2 | 78.119 s | 7.821 fps | 17.608 ms | 17.998 ms |
| 3 | 77.451 s | 7.889 fps | 17.622 ms | 18.022 ms |

计时涵盖输入校验值计算、OpenCV 软件解码、预处理、推理、区域规则、渲染和 MJPEG/文件输出，不含创建会话。计时循环期间未截图，也未传输大型文件。源视频和输出视频的时间轴均为 30 fps，这与实测处理帧率不同。17.6 ms 的调用耗时还包含加速器硬件以外的开销。

三次运行逐帧检测结果和状态均一致，事件均在源视频时间 7.367 s 和 8.667 s 发生。测试前后原有 8200 基准均通过，系统未重启，远端处理器持续运行。两次检查时的温度读数约为 54–55 °C，未进行连续温度监测。未采集功耗数据。模型明显漏检了较小或被遮挡的行人。输出一致性不能作为召回率或 mAP 的结果。

可下载[三次运行摘要、主机和目标端检查及一致性记录](https://developer.inhand.com/docs/downloads/ai/zone-demo-evidence.json)、[首次运行的全部 611 帧记录](https://developer.inhand.com/docs/downloads/ai/zone-demo-frames.jsonl)和[事件 CSV 文件](https://developer.inhand.com/docs/downloads/ai/zone-demo-events.csv)。结果视频及完整的源码和输入素材许可说明见教程页。

##### 确保对比公平 {#application-development-ai-benchmarks--make-a-fair-comparison}

保持开发板、镜像、模型文件内容、编译产物、输入、分辨率和阈值不变。记录预热方式、运行时长、后台应用、散热条件、时钟策略和准确的计时范围。交替安排测试顺序，既报告各次结果，也给出汇总。计时期间避免截屏或传输截图。

请勿将 `1000 / latency_ms` 换算为端到端视频帧率，因为它未计入管道的其余环节。请勿将全零输入的计时结果与公开的精度基准进行对比，也不要根据 CPU 利用率推断能效。

评测精度时，请使用能代表目标部署场景的标注数据，在量化前后保持预处理、类别映射和后处理一致再比较。测量功耗时，请明确电气测量范围，使用合适的仪表，并记录计入测量的外设。

##### 与 TI 资料交叉核对 {#application-development-ai-benchmarks--ti-cross-check}

[AM62A 性能指南](https://software-dl.ti.com/processor-sdk-linux/esd/AM62AX/11_01_07_05/exports/docs/edgeai/measure_perf.html)介绍了 SDK 性能工具。TI 的[AM62A E2E 答复](https://e2e.ti.com/support/processors-group/processors/f/processors-forum/1293166/processor-sdk-am62a-measuring-ai-hardware-performance)区分了内核及资源利用率与 AI 性能。这些参考资料用于解释测量范围，上文的 Mo62A 数据来自本地实测。

可下载的计时脚本与原始 JSON 测量记录一并保留，脚本未改动。单独的[Python 冒烟测试](#application-development-ai-inference-apis)采用新版封装代码中显式指定的输入输出校验设置。请勿默认将两个脚本视为同一套基准测试配置。

#### 在 CPU 上运行大语言模型 {#application-development-ai-llms-on-cpu}

本节尚未验证任何语言模型或 llama.cpp 版本。没有实测的 tokens/s 结果，也未推荐模型下载或认定 C7x 能够加速大语言模型。

##### 测试镜像包含的内容 {#application-development-ai-llms-on-cpu--what-the-test-image-contains}

下列清单显示已有的 TI 视觉运行时，在测试板的命令搜索路径中未找到 `llama-cli`。这只是对当前安装环境的观察，不能证明 Mo62A 无法构建 llama.cpp。

[![Mo62A 实际清单，显示 PATH 中未发现 llama-cli，以及截图时系统的可用内存和交换空间](images/mo62a-manual-442e4b3aed7bb780.png)](images/mo62a-manual-442e4b3aed7bb780.png)

无需安装软件即可检查自己的系统。

```bash
command -v llama-cli
free -h
uname -m
```

`free` 显示 Linux 可见的内存，与开发板实装的 DRAM 容量不同。固件预留内存和当前运行的应用都会影响可用空间。截图中的总量 1.3 GiB、可用 826 MiB 仅代表当时的状态，不能视为有保证的内存预算。对于推理性能，交换空间无法等同于 RAM。

##### 规划实验 {#application-development-ai-llms-on-cpu--plan-an-experiment}

上游[llama.cpp 构建指南](https://github.com/ggml-org/llama.cpp/blob/master/docs/build.md)介绍了 CPU 版本的构建方式，可用作起点。该安装流程尚未在 Mo62A 上验证。

选择模型前，请将权重、上下文与 KV 缓存、运行时缓冲区以及操作系统其他部分计入内存需求。记录准确的模型修订版本、量化方式、许可证和内存需求。仅凭下载压缩包的大小无法判断运行时内存需求。

| 检查项 | 记录内容 |
| --- | --- |
| 运行时 | 准确的源码提交和构建选项 |
| 模型 | 来源、修订版本、校验值、许可证和量化方式 |
| 内存 | 加载前可用内存、峰值用量和交换活动 |
| 负载 | 提示词、上下文大小、批大小及线程设置、生成词元数量上限 |
| 计时 | 分别记录模型加载、提示词处理和词元生成耗时 |
| 稳定性 | 重复运行、温度、频率及内存不足事件 |

首次实验请在本地进行，并限制输入和输出长度。基本冒烟测试期间，切勿将未经身份验证的模型服务器开放到网络。结束后请确认系统运行正常。

##### 加速器适用范围 {#application-development-ai-llms-on-cpu--accelerator-boundary}

本章的视觉示例使用 TIDL 及模型编译产物，无法据此认定 llama.cpp、GGUF 文件或任意 Transformer 计算图可使用 C7x 加速器。CPU 推理和 TIDL 模型部署采用不同的集成路径。

经查阅，[AM62A 边缘 AI 概述](https://software-dl.ti.com/processor-sdk-linux/esd/AM62AX/11_01_07_05/exports/docs/edgeai/sdk_overview.html)和[指定版本的 TIDL 运行时文档](https://github.com/TexasInstruments/edgeai-tidl-tools/blob/11_02_17_00/docs/model_inference.md)介绍的是视觉与模型集成，未提供经过 Mo62A 验证的 llama.cpp 流程。在[一则涉及 AM62A 在内多个芯片系列的 E2E 路线图提问](https://e2e.ti.com/support/processors-group/processors/f/processors-forum/1638589/am68a-inquiry-generative-ai-and-llm-vlm-support-roadmap-for-am6xa-and-tda4-5-series)中，TI 建议提问者联系现场支持团队，没有发布部署流程。本次核查未找到明确说明 Mo62A 可用流程的对应答复。目前依据不足，无法据此断定 CPU 无法运行大语言模型推理。

了解已验证的 AI 功能，可先阅读[预编译模型](#application-development-ai-model-hub)和[推理 API](#application-development-ai-inference-apis)。若日后要把大语言模型结果加入基准测试表，需先提供上文列出的完整配置和原始测量数据。

### 合作伙伴 SDK {#application-development-partner-sdks}

某款 SDK 提供 Linux 或 Arm 版本，不能证明它支持本开发板、镜像或加速器。本节分别介绍已验证的板端开发路径和仍需在本板上验证的集成方案。

#### 已验证的开发路径 {#application-development-partner-sdks--verified-development-paths}

| 路径 | 依据 | 从这里开始 |
| --- | --- | --- |
| Python + TI ONNX Runtime | 已安装 TI 运行时，预编译模型推理成功，并已测量调用耗时 | [推理 API](#application-development-ai-inference-apis) |
| 板载 C/C++ Edge AI SDK | 已构建并运行随附的 `hello_inference` 示例 | [C/C++ 示例](#application-development-ai-inference-apis--cc-the-on-board-edge-ai-sdk) |
| GStreamer 与 TI 视觉插件 | 从 IMX219 使用 mmap 采集，经 ISP 处理后使用软件进行 JPEG 编码 | [摄像头与视频](#application-development-camera-and-video) |
| 容器化应用集成 | 已测试 Docker/Compose 和 Node-RED 编辑器 | [合作伙伴应用](#application-deployment-partner-applications) |

容器或编辑器运行成功不能证明应用已完成摄像头、加速器或实时功能集成。

#### 检查已安装环境 {#application-development-partner-sdks--inspect-the-installed-environment}

[![Mo62A 实际软件清单，在受测环境中已找到 TI ONNX Runtime 和 OpenCV，未找到 ros2 和 Ultralytics](images/mo62a-manual-442e4b3aed7bb780.png)](images/mo62a-manual-442e4b3aed7bb780.png)

通过导入模块和查找可执行文件检查当前安装环境。

```bash
python3 -c "import onnxruntime as o; print(o.__version__); print(o.get_available_providers())"
python3 -c "import cv2; print(cv2.__version__)"
python3 -c "import importlib.util; print(importlib.util.find_spec('ultralytics'))"
command -v ros2
```

可导入的模块可能通过 pip 以外的方式安装，仅缺少 wheel 元数据不足以证明模块未安装。另一方面，成功导入软件包只能确认安装情况，不能证明推理或外设测试已通过。

当前 V1.1.0 开发软件栈见[实测版本对照表](#resource-download-version-map)，包括板端 Python 3.13.5、TI ONNX Runtime 1.23.0 和 TFLite 2.12.1。请勿仅为匹配通用 SDK 的默认配置而让第三方安装程序替换这些软件包。

#### 候选集成方案 {#application-development-partner-sdks--candidate-integrations}

| 集成项 | 本文档中的状态 | 需要验证的内容 |
| --- | --- | --- |
| Ultralytics | 检查环境中未安装，尚未验证从自定义导出文件到 TIDL 的流程 | 固定软件包、模型及导出版本，检查 CPU 计算图，再验证量化、卸载和检测精度 |
| Edge Impulse | 尚未验证本板专用的 SDK 部署 | 导出格式、构建目标、输入处理、运行时依赖和实测目标端输出 |
| ROS 2 | 检查的 PATH 中未找到 `ros2` 命令，尚未验证任何发行版与镜像的组合 | 兼容的操作系统软件包或源码构建、中间件、发布与订阅测试以及硬件节点行为 |
| micro-ROS | 尚未验证目标端固件、传输方式或代理与客户端的匹配组合 | 受支持的内核与 RTOS、固件加载、资源归属和消息交换 |
| llama.cpp | 未找到 `llama-cli`，尚未验证任何模型或速度结果 | 运行时和模型修订版本、内存预算以及可重复的 CPU 推理 |

以上是候选评估对象，不能视为兼容性清单或合作伙伴背书。TI YOLOX-Lite 演示不能证明已安装 Ultralytics Python SDK，也不能证明标准 YOLO 导出文件可获得加速。

#### 保留已正常工作的运行时 {#application-development-partner-sdks--keep-the-working-runtime-intact}

请在隔离的开发环境中进行 SDK 实验。即使通用 wheel 包和镜像中的 TI ONNX Runtime 均通过 `onnxruntime` 导入，也请勿用前者替换后者，因为通用构建版本可能不提供 `TIDLExecutionProvider`。请准确记录应用使用的 Python 环境及库。

完成集成后，请保留版本清单、可复现的环境配置、最小示例、真实板端输出、清理说明和已知限制。请分别验证硬件加速与基本 CPU 执行。对于远程服务，还需检查身份验证及网络开放范围。

集成目录见[Mo62A 软件兼容性](#application-deployment-works-with-mo62a)。在判断面向微控制器的 SDK 能否使用片上内核前，请先查阅[实时核](#real-time-cores-overview)。

## 实时核（R5F）— Mo 62A {#real-time-cores}

Mo62A 的 AM62A SoC 除了运行 Linux 的 4 个 Cortex-A53 核，还有一个 C7x DSP 和两个 Cortex-R5F 核。你可以在其中的 MCU R5F 上运行自己的 FreeRTOS 或裸机固件。Linux 通过 remoteproc 加载固件，通过 RPMsg 与固件交换消息。

本节参考 TI 的《[适用于 AM62Ax 的 MCU+ SDK 11.01.00.16 用户指南](https://software-dl.ti.com/mcu-plus-sdk/esd/AM62AX/11_01_00_16/exports/docs/api_guide_am62ax/index.html)》，以运行 V1.1.0 镜像的 Mo62A 演示各步骤。

1. [概览](#real-time-cores-overview) 说明可用核、系统占用的核和共享内存布局。
2. [配置 SDK](#real-time-cores-sdk-setup) 介绍如何在 x86 Linux 主机上安装 MCU+ SDK、编译器和 SysConfig。
3. [构建和运行固件](#real-time-cores-getting-started) 介绍如何重新构建 TI IPC 回显固件，将其加载到 MCU R5F 并查看日志。
4. [与 Linux 通信（RPMsg）](#real-time-cores-rpmsg) 介绍如何通过 Linux 程序收发消息并测量往返时间。
5. [MCU 控制台](#real-time-cores-mcu-console) 介绍如何通过 SSH 或桌面终端使用 MCU R5F 上自编的 FreeRTOS 程序。
6. [恢复、已知问题与验证状态](#real-time-cores-examples) 介绍如何恢复原固件、避开 TI 示例卡死问题、排查故障和查看已测试的内容。

!!! info "准备工作"
    准备一台 x86-64 Linux 主机（TI 列出的是 Ubuntu 22.04 或更高版本），确认可通过 SSH 或桌面访问板卡，并可在板上使用 `sudo`。本节无需 JTAG 调试器。CCS 调试请参阅 TI 指南。

- [概览](#real-time-cores-overview) — 了解 Mo62A 的远程处理器、可运行自编固件的核及其内存布局要求。
- [配置 SDK](#real-time-cores-sdk-setup) — 在 x86 Linux 主机上为 Mo62A R5F 固件开发安装 TI MCU+ SDK 11.01.00.16、TI Arm Clang 和 SysConfig。
- [构建和运行固件](#real-time-cores-getting-started) — 通过 MCU+ SDK 重新构建 TI IPC 回显固件，从 Linux 加载到 Mo62A 的 MCU R5F 并查看日志。
- [与 Linux 通信（RPMsg）](#real-time-cores-rpmsg) — 在 Mo62A 上通过 ti-rpmsg-char 实现 Linux 程序与 MCU R5F 固件之间的消息收发并测量往返时间。
- [MCU 控制台](#real-time-cores-mcu-console) — 给 Mo62A 的 MCU R5F 添加简易 FreeRTOS 命令控制台，通过 SSH 或桌面终端使用。
- [恢复、已知问题与验证状态](#real-time-cores-examples) — 恢复 Mo62A 原有的 MCU R5F 固件，避开 TI 回显示例重新加载时卡死的问题，排查故障并查看已测试的内容。

### 概览 {#real-time-cores-overview}

AM62A 包含运行 Linux 的应用核和三个远程处理器。Linux 通过 [remoteproc 框架](https://docs.kernel.org/staging/remoteproc.html) 管理其中两个。第三个由引导程序启动，必须保持运行。

#### 哪些核可用 {#real-time-cores-overview--which-core-can-you-use}

| 处理器核 | Linux 节点 | 状态 | 用途 | 能否运行自编固件 |
| --- | --- | --- | --- | --- |
| MCU R5F (`mcu-r5fss0-0`) | `79000000.r5f` | `running` | 从 V1.1.3 镜像起运行 [MCU 控制台](#real-time-cores-mcu-console)，V1.1.2 及更早版本运行 TI IPC 回显示例 | 可以，本节使用该核 |
| 唤醒域 R5F（`r5fss0-0`，DM R5） | `78000000.r5f` | `attached` | 设备管理器固件，负责整个 SoC 的资源和电源管理 | No（否） |
| C7x DSP（`c75ss0-0`） | `7e000000.dsp` | `running` | AI 与视觉固件（`am62a-c71_0-fw`） | 不可用，替换后 [AI 运行时](#application-development-ai-overview) 将停止工作 |

唤醒域 R5F 由引导程序在 Linux 启动前启动，因此显示的状态为 `attached`，固件为 `unknown`。TI 要求 DM R5 必须由引导程序启动，不能从 Linux 或 CCS 加载。请勿停止此核。

V1.1.2 及更早版本的镜像在 MCU R5F 上启动 TI 示例 `ipc_rpmsg_echo_linux`。日志显示 `REL.MCUSDK.K3.11.01.00.03+`，公布的两个端点与 SDK 源码一致，适合作为开发自有固件的起点。从 V1.1.3 镜像起，`/lib/firmware/am62a-mcu-r5f0_0-fw` 指向 `mo62a-mcu-console.out`，即基于同一示例构建的 [MCU 控制台](#real-time-cores-mcu-console)。该固件关闭了与 DM R5F 及 C7x 的 IPC，可按 [空闲挂起（suspend-to-idle）](#system-configuration-sleep-and-wake) 的要求反复重启。TI 原示例仍保留在 `/opt/ti/firmware/am62a-mcu-r5f0_0-fw` 中。

测试板上没有进程打开 `/dev/rpmsg*` 设备，也没有系统服务引用 RPMsg。改用 [MCU 控制台](#real-time-cores-mcu-console) 固件后，C7x 的 [AI 基准测试](#application-development-ai-benchmarks) 仍将全部 329 个节点卸载到加速器执行。AI 软件栈中的 `vx_app_arm_remote_log.out` 进程通过 `/dev/mem` 读取远程核日志内存，未使用 RPMsg。

#### 查看处理器 {#real-time-cores-overview--inspect-the-processors}

列出各远程处理器的硬件名称、状态和固件。

```bash
for r in /sys/class/remoteproc/remoteproc*; do
  printf '%s  %-14s %-9s %s\n' "${r##*/}" "$(cat $r/name)" "$(cat $r/state)" "$(cat $r/firmware)"
done
```

测试板上的输出如下。

```text
remoteproc0  7e000000.dsp   running   am62a-c71_0-fw
remoteproc1  79000000.r5f   running   am62a-mcu-r5f0_0-fw
remoteproc2  78000000.r5f   attached  unknown
```

始终按 `name` 选择处理器。`remoteprocN` 编号取决于探测顺序，更换内核或修改设备树后可能变化。本节后续按以下方法查找 MCU R5F。

```bash
MCU=$(grep -l '^79000000.r5f$' /sys/class/remoteproc/remoteproc*/name | xargs dirname)
echo "$MCU"
```

[![Mo62A 的 SSH 会话，列出三个远程处理器、固件链接、镜像中 MCU R5F 固件的校验值和跟踪日志](images/mo62a-manual-a5bb6c3e82c56ac3.png)](images/mo62a-manual-a5bb6c3e82c56ac3.png)

#### 固件文件 {#real-time-cores-overview--firmware-files}

处理器启动时，Linux 加载 `/lib/firmware/<firmware name>`。镜像中的这些名称都是符号链接。

```bash
ls -l /lib/firmware/am62a-*fw
sha256sum /opt/ti/firmware/am62a-mcu-r5f0_0-fw
```

```text
/lib/firmware/am62a-c71_0-fw -> /opt/ti/firmware/am62a-c71_0-fw
/lib/firmware/am62a-mcu-r5f0_0-fw -> /opt/ti/firmware/am62a-mcu-r5f0_0-fw
29228716885522642ba205e9b1256f33d08b32512699c0fbedf2bc1bfb502a4c  /opt/ti/firmware/am62a-mcu-r5f0_0-fw
```

修改前请记下该校验值，以便在 [恢复](#real-time-cores-examples--restore-the-original-firmware) 时确认原文件已还原。固件会将版本写入 [跟踪日志](#real-time-cores-getting-started--read-the-firmware-log)。

```text
[mcu-r5f0-0]     0.000495s : [IPC RPMSG ECHO] Version: REL.MCUSDK.K3.11.01.00.03+ (Jun 16 2025 08:51:33):
```

#### 共享内存布局 {#real-time-cores-overview--shared-memory-layout}

远程核固件在 Linux 设备树中预留的 DDR 区域内运行。Mo62A 的设备树与 TI AM62A 入门套件（`am62ax-sk`）采用相同布局，因此可直接使用 SDK 的链接文件。

| 地址范围 | 大小 | 用途（TI MCU+ SDK 内存映射） | Mo62A 预留内存节点 |
| --- | --- | --- | --- |
| `0x9B800000`–`0x9B8FFFFF` | 1 MiB | Linux 与 MCU R5F 之间的 IPC VRING | `r5f-dma-memory@9b800000` |
| `0x9B900000`–`0x9B9003FF` | 1 KiB | 供 Linux 读取的资源表 | `r5f-dma-memory@9b900000` |
| `0x9B900400`–`0x9B9FFFFF` | 约 1 MiB | 跟踪日志缓冲区 | 同一节点 |
| `0x9BA00000`–`0x9C7FFFFF` | 14 MiB | MCU R5F 代码和数据 | 同一节点 |
| `0xA0000000`–`0xA0FFFFFF` | 16 MiB | 远程核之间的 IPC VRING | `ipc-memories@a0000000` |

在板上查看预留区域。

```bash
for n in /proc/device-tree/reserved-memory/*@9b*; do
  printf '%s  ' "${n##*/}"; xxd -p "$n/reg" | tr -d '\n'; echo
done
```

```text
r5f-dma-memory@9b800000  000000009b8000000000000000100000
r5f-dma-memory@9b900000  000000009b9000000000000000f00000
```

每个值由 64 位起始地址和紧随其后的 64 位长度组成。修改设备树或固件的 `linker.cmd` 时必须保持两者一致。链接地址超出预留区域的固件即使能加载，也可能覆盖 Linux 或其他核的内存。

#### 使用限制 {#real-time-cores-overview--limits-to-keep-in-mind}

- Linux 与 R5F 之间的消息使用 512 字节的缓冲区，包含 16 字节的 RPMsg 头，有效载荷最多 496 字节。每个 VRING 有 256 个缓冲区。传输较大数据时请放入共享内存，只发送偏移量。
- MCU 域外设默认归 MCU R5F 使用。要从 MCU R5F 使用主域外设（GPIO、I2C、SPI、UART），须先从 Linux 设备树移除相关外设，详见 [TI 关于从 MCU 访问主域外设的说明](https://software-dl.ti.com/mcu-plus-sdk/esd/AM62AX/11_01_00_16/exports/docs/api_guide_am62ax/MAIN_DOMAIN_PERIPHERAL_FROM_MCU.html)。Mo62A 尚未验证这种用法。
- 远程核无法保证 Linux 的响应时间。请将有严格时序要求的循环放到 R5F 固件中，只与 Linux 交换命令和结果。

下一步，[配置 SDK](#real-time-cores-sdk-setup)。

### 配置 SDK {#real-time-cores-sdk-setup}

R5F 固件需要在 x86-64 Linux 主机上交叉编译。板端镜像未包含 SDK 和编译器，这一步无需在板上安装任何软件。

#### 版本 {#real-time-cores-sdk-setup--versions}

请使用与 SDK 发布时测试的版本完全一致的工具。可在 SDK 的 [下载页](https://software-dl.ti.com/mcu-plus-sdk/esd/AM62AX/11_01_00_16/exports/docs/api_guide_am62ax/SDK_DOWNLOAD_PAGE.html)、版本说明及安装后的 `imports.mak` 文件中查看具体版本。

| 组件 | 版本号 | 安装程序（来自 ti.com） | 大小 |
| --- | --- | --- | --- |
| MCU+ SDK for AM62Ax | 11.01.00.16 | `mcu_plus_sdk_am62ax_11_01_00_16-linux-x64-installer.run` | 236024909 字节 |
| TI Arm Clang 编译器 | 4.0.1.LTS | `ti_cgt_armllvm_4.0.1.LTS_linux-x64_installer.bin` | 215898693 字节 |
| SysConfig | 1.24.0（构建号 4150） | `sysconfig-1.24.0_4150-setup.run` | 168809214 字节 |

下载链接

- SDK: [MCU-PLUS-SDK-AM62A 11.01.00.16](https://dr-download.ti.com/software-development/software-development-kit-sdk/MD-b4i0McWpWx/11.01.00.16/mcu_plus_sdk_am62ax_11_01_00_16-linux-x64-installer.run)
- 编译器 [ARM-CGT-CLANG 4.0.1.LTS](https://www.ti.com/tool/download/ARM-CGT-CLANG/4.0.1.LTS)
- SysConfig [SYSCONFIG 1.24.0.4150](https://www.ti.com/tool/download/SYSCONFIG/1.24.0.4150)

安装前请逐一比对下载文件与 ti.com 对应页面公布的 SHA-256。本节所用文件的校验值均相符。

```text
07c2f526505c0881dd9e7b57809f8b0c98983a7b9c182180dc97c88d8724cefe  mcu_plus_sdk_am62ax_11_01_00_16-linux-x64-installer.run
a7b34001e30f60c5dba219dca45f531512ee390b0946ad862df2d291ccea395f  ti_cgt_armllvm_4.0.1.LTS_linux-x64_installer.bin
a636a502bc82ec74a7a8a136440af603d2050e3094743280bbc37a0dd5ecb8e2  sysconfig-1.24.0_4150-setup.run
```

只有构建 C7x 或 A53 目标、进行 JTAG 调试时才需要相应的 C7x 编译器、AArch64 GCC 和 Code Composer Studio，本节无需安装这些工具。

#### 安装 {#real-time-cores-sdk-setup--install}

TI 默认将所有工具安装在 `${HOME}/ti`，SDK 的 Makefile 也会在这里查找工具。在全新安装的 Ubuntu 22.04 上，安装下列软件包即可完成本节操作。

```bash
sudo apt install make python3 openssl patch
```

TI 完整清单还包括 `mono-runtime`、`device-tree-compiler` 和用于烧录的 Python 模块，仅在生成引导程序镜像、构建 A53 目标或通过 UART 烧录时需要，本节无需安装。

接着以无人值守模式运行三个安装程序。

```bash
mkdir -p ~/ti
chmod +x mcu_plus_sdk_am62ax_11_01_00_16-linux-x64-installer.run \
         ti_cgt_armllvm_4.0.1.LTS_linux-x64_installer.bin \
         sysconfig-1.24.0_4150-setup.run
./mcu_plus_sdk_am62ax_11_01_00_16-linux-x64-installer.run --mode unattended --prefix ~/ti
./ti_cgt_armllvm_4.0.1.LTS_linux-x64_installer.bin --mode unattended --prefix ~/ti
./sysconfig-1.24.0_4150-setup.run --mode unattended --prefix ~/ti/sysconfig_1.24.0
```

SDK 和编译器会在安装前缀下分别创建带版本号的目录。SysConfig 会直接安装到指定目录，目录名必须是 `sysconfig_1.24.0`，否则 SDK 无法找到它。

```bash
ls ~/ti
```

```text
mcu_plus_sdk_am62ax_11_01_00_16  sysconfig_1.24.0  ti-cgt-armllvm_4.0.1.LTS
```

[![全新 Ubuntu 22.04 容器中的主机终端，显示三个已安装的 TI 工具、编译器版本和 SDK 要求的版本](images/mo62a-manual-789680820c9f3839.png)](images/mo62a-manual-789680820c9f3839.png)

#### 检查工具路径 {#real-time-cores-sdk-setup--check-the-tool-paths}

SDK 根目录的 `imports.mak` 设置工具版本，并在 Linux 上设置 `TOOLS_PATH ?= $(HOME)/ti`。

```bash
cd ~/ti/mcu_plus_sdk_am62ax_11_01_00_16
grep -E '^(CGT_ARMLLVM_VERSION|SYSCONFIG_VERSION)' imports.mak
```

```text
CGT_ARMLLVM_VERSION=4.0.1.LTS
SYSCONFIG_VERSION=1.24.0
```

按上述方法安装到 `~/ti` 以使用默认配置，然后确认编译器可以运行。

```bash
~/ti/ti-cgt-armllvm_4.0.1.LTS/bin/tiarmclang --version
```

```text
TI Arm Clang Compiler 4.0.1.LTS
Target: arm-ti-none-eabi
Thread model: posix
InstalledDir: /home/dev/ti/ti-cgt-armllvm_4.0.1.LTS/bin
```

从本页安装程序到后续页面的构建操作，均已在只安装上述四个软件包的全新 Ubuntu 22.04 容器内复验。截图中的主机运行 Ubuntu 24.04。

#### SDK 目录说明 {#real-time-cores-sdk-setup--where-things-are-in-the-sdk}

| 路径 | 内容 |
| --- | --- |
| `examples/drivers/ipc/ipc_rpmsg_echo_linux/` | 镜像在 MCU R5F 上运行的 Linux 回显示例 |
| `examples/hello_world/am62ax-sk/mcu-r5fss0-0_freertos/` | 最小 FreeRTOS 工程，通过 UART 打印信息，不含 Linux 资源表 |
| `source/kernel/dpl/` | 驱动移植层，提供任务、时钟、信号量和调试日志 |
| `source/drivers/ipc_rpmsg/`, `source/drivers/ipc_notify/` | RPMsg 和 IPC 通知驱动程序 |
| `docs/api_guide_am62ax/` | TI 用户指南离线副本 |

各示例按处理器核及操作系统分目录存放，例如 `am62ax-sk/mcu-r5fss0-0_freertos/ti-arm-clang/`。请使用 `mcu-r5fss0-0` 目录。`r5fss0-0` 对应唤醒域（DM）R5F。

下一步，[构建和运行固件](#real-time-cores-getting-started)。

### 构建和运行固件 {#real-time-cores-getting-started}

本页介绍如何重新构建 TI 示例 `ipc_rpmsg_echo_linux`，并把构建结果加载到 MCU R5F。V1.1.2 及更早版本的镜像默认启动该示例，V1.1.3 的默认固件也基于它构建。日志显示你的构建时间即可确认从编译器到 remoteproc 的整条工具链工作正常。随后可按 [MCU 控制台](#real-time-cores-mcu-console) 添加自己的代码。

此示例是 TI 指南中与 Linux 通信的参考实现（[IPC RP Message Linux Echo](https://software-dl.ti.com/mcu-plus-sdk/esd/AM62AX/11_01_00_16/exports/docs/api_guide_am62ax/EXAMPLES_DRIVERS_IPC_RPMESSAGE_LINUX_ECHO.html)）。启动后，固件等待 Linux 就绪，公布两个端点，并原样回送收到的每条消息。

| 端点 | 向 Linux 公布的服务名 | 使用方 |
| --- | --- | --- |
| 13 | `ti.ipc4.ping-pong` | Linux 内核测试驱动 |
| 14 | `rpmsg_chrdev` | 通过 `/dev/rpmsg*` 访问的 Linux 用户空间程序 |

示例还实现了 TI 的 [正常关停](https://software-dl.ti.com/mcu-plus-sdk/esd/AM62AX/11_01_00_16/exports/docs/api_guide_am62ax/GRACEFUL_REMOTECORE_SHUTDOWN.html) 机制。Linux 停止该核时，固件关闭驱动、发送确认消息并停机。请在自编固件中保留这部分代码。

#### 在主机上构建 {#real-time-cores-getting-started--build-on-the-host}

用 SDK 的 Makefile 构建 MCU R5F 的 FreeRTOS 工程。

```bash
cd ~/ti/mcu_plus_sdk_am62ax_11_01_00_16
make -s -C examples/drivers/ipc/ipc_rpmsg_echo_linux/am62ax-sk/mcu-r5fss0-0_freertos/ti-arm-clang \
     all PROFILE=release
```

构建输出的最后几行如下。

```text
Linking: am62ax:mcu-r5fss0-0:freertos:ti-arm-clang ipc_rpmsg_echo_linux.release.out Done !!!
Boot image: am62ax:mcu-r5fss0-0:freertos:ti-arm-clang .../ipc_rpmsg_echo_linux.release.appimage Done !!!
Boot image: am62ax:mcu-r5fss0-0:freertos:ti-arm-clang .../ipc_rpmsg_echo_linux.release.appimage.hs_fs Done !!!
```

SysConfig 还会输出 `The device AM62A7-Q1 has been automatically selected`。SDK 示例中指定了该器件型号，此警告不影响构建。

构建后，`ti-arm-clang` 目录中包含多个镜像。Linux 加载时请使用 `ipc_rpmsg_echo.mcu-r5f0_0.release.strip.out`，这是一个已去除调试段的 54 KB ELF 文件。

| 文件 | 大小 | 用途 |
| --- | --- | --- |
| `ipc_rpmsg_echo.mcu-r5f0_0.release.strip.out` | 54164 字节 | 从 Linux 加载（本页采用的方式） |
| `ipc_rpmsg_echo_linux.release.out` | 约 515 KB，随安装路径而异 | 同一程序，保留符号供 CCS 调试 |
| `*.appimage`, `*.rprc` |  | 用于 TI 二级引导程序流程，Linux 不使用 |

[![主机为 MCU R5F 构建 TI ipc_rpmsg_echo_linux 示例，最后生成 strip.out 和 .out 固件文件](images/mo62a-manual-0f70903b5a82e9ec.png)](images/mo62a-manual-0f70903b5a82e9ec.png)

也可以使用 `PROFILE=debug`，其中保留了供 CCS 调试的断言和符号。构建示例时不会重新构建 SDK 库，只有修改了库源码才需要先运行 `make -s libs PROFILE=release`。

#### 复制固件到板端 {#real-time-cores-getting-started--copy-the-firmware-to-the-board}

用独立文件名安装新镜像，保留系统镜像自带的默认文件。

```bash
scp examples/drivers/ipc/ipc_rpmsg_echo_linux/am62ax-sk/mcu-r5fss0-0_freertos/ti-arm-clang/ipc_rpmsg_echo.mcu-r5f0_0.release.strip.out \
    YOUR_USERNAME@BOARD_HOSTNAME.local:/tmp/
```

在板上执行以下命令。

```bash
sudo install -m 0644 /tmp/ipc_rpmsg_echo.mcu-r5f0_0.release.strip.out /lib/firmware/mo62a-mcu-r5f-echo.out
```

#### 加载到 MCU R5F {#real-time-cores-getting-started--load-it-on-the-mcu-r5f}

只有在处理器核停止时才能更改固件名。按名称选中该核，然后依次停止、切换固件并启动。

```bash
MCU=$(grep -l '^79000000.r5f$' /sys/class/remoteproc/remoteproc*/name | xargs dirname)
echo stop | sudo tee "$MCU/state"
echo -n mo62a-mcu-r5f-echo.out | sudo tee "$MCU/firmware"
echo start | sudo tee "$MCU/state"
cat "$MCU/state" "$MCU/firmware"
```

```text
stop
mo62a-mcu-r5f-echo.out
start
running
mo62a-mcu-r5f-echo.out
```

`sudo dmesg` 显示处理器核停止、新镜像启动以及固件公布的两个端点。

```text
remoteproc remoteproc1: stopped remote processor 79000000.r5f
remoteproc remoteproc1: powering up 79000000.r5f
remoteproc remoteproc1: Booting fw image mo62a-mcu-r5f-echo.out, size 54164
rproc-virtio rproc-virtio.7.auto: assigned reserved memory node r5f-dma-memory@9b800000
virtio_rpmsg_bus virtio0: rpmsg host is online
remoteproc remoteproc1: remote processor 79000000.r5f is now up
virtio_rpmsg_bus virtio0: creating channel ti.ipc4.ping-pong addr 0xd
virtio_rpmsg_bus virtio0: creating channel rpmsg_chrdev addr 0xe
```

[![Mo62A 的 SSH 会话，显示停止 MCU R5F、加载重新构建的回显固件、启动时的内核日志以及含新构建时间的固件跟踪日志](images/mo62a-manual-a4094605520931d9.png)](images/mo62a-manual-a4094605520931d9.png)

!!! danger "每次开机后请限制 TI 回显示例的重新加载次数"
    未经修改的 TI 示例每次启动都会与 DM R5F 和 C7x 同步。在运行 V1.1.0 镜像的 Mo62A 上，我们做了三次测试，其中两次使用原装固件，一次使用修改后构建的固件。三次测试均在板卡开机后第 5 次启动 MCU R5F 时卡在同步步骤。此时 Linux 无法停止该核，必须重启板卡。请用此示例检查工具链，然后以去掉了该同步操作的 [MCU 控制台](#real-time-cores-mcu-console) 为基础开发固件。详见 [已知问题](#real-time-cores-examples--the-ti-echo-example-hangs-after-repeated-reloads)。

此处写入的 `firmware` 值只在本次运行期间有效。重启后，板卡会再次启动镜像的默认固件。要将自己的固件设为默认值，请参阅 [使修改在重启后生效](#real-time-cores-getting-started--make-the-change-persistent)。

!!! warning "警告"
    请只操作 `79000000.r5f`。停止 `78000000.r5f`（设备管理器）或 `7e000000.dsp`（AI 使用的 C7x）会中断系统服务，详见 [概览](#real-time-cores-overview--which-core-can-you-use)。

#### 读取固件日志 {#real-time-cores-getting-started--read-the-firmware-log}

固件的 `DebugP_log()` 输出写入共享内存的环形缓冲区，Linux 通过 debugfs 提供读取接口。读取需要 root 权限。

```bash
sudo cat /sys/kernel/debug/remoteproc/${MCU##*/}/trace0
```

```text
[mcu-r5f0-0]     0.000495s : [IPC RPMSG ECHO] Version: REL.MCUSDK.K3.11.01.00.16+ (Oct 21 2026 13:46:57):
[mcu-r5f0-0]     0.006041s : [IPC RPMSG ECHO] Remote Core waiting for messages at end point 13 ... !!!
[mcu-r5f0-0]     0.011011s : [IPC RPMSG ECHO] Remote Core waiting for messages at end point 14 ... !!!
```

首行显示 SDK 版本和构建时间，可据此区分自己构建的镜像和随系统提供的镜像（`11.01.00.03`、`Jun 16 2025 08:51:33`）。两行“waiting for messages”表示固件已进入接收循环。缓冲区约为 1 MiB，写满后会循环覆盖，仅用于开发调试。请勿在中断处理程序中记录日志（TI 说明此时日志调用无效），也不要在时序敏感的路径上逐条记录消息。

#### 确认 Linux 能够与固件通信 {#real-time-cores-getting-started--confirm-that-linux-can-talk-to-it}

固件公布端点后，Linux 会为其创建 RPMsg 通道。按以下方法查找属于 MCU R5F 的通道。

```bash
for d in /sys/bus/rpmsg/devices/*; do
  case "$(readlink -f "$d")" in *79000000.r5f*) echo "${d##*/}";; esac
done
```

```text
virtio0.rpmsg_chrdev.-1.14
virtio0.rpmsg_ctrl.0.0
virtio0.rpmsg_ns.53.53
virtio0.ti.ipc4.ping-pong.-1.13
```

接着运行 [Linux 通信](#real-time-cores-rpmsg--measure-the-round-trip) 中的消息测试。本次构建的测试结果为 1000/1000 条消息匹配，往返时间中位数为 38.0 µs。

#### 使修改在重启后生效 {#real-time-cores-getting-started--make-the-change-persistent}

开机时 Linux 使用 `/lib/firmware/am62a-mcu-r5f0_0-fw` 启动 MCU R5F。从 V1.1.3 镜像起，此链接指向 `mo62a-mcu-console.out`，即 [MCU 控制台](#real-time-cores-mcu-console)。在 V1.1.2 及更早版本中，它指向 `/opt/ti/firmware/am62a-mcu-r5f0_0-fw`。要默认启动自己的固件，请将该链接指向自己的文件。下例使用支持反复加载的 MCU 控制台固件，从 V1.1.3 起它已是默认固件。

```bash
sudo ln -sfn /lib/firmware/mo62a-mcu-console.out /lib/firmware/am62a-mcu-r5f0_0-fw
sudo reboot
```

重启后，`sudo dmesg` 显示镜像大小，固件返回以下响应。

```text
remoteproc remoteproc1: Booting fw image am62a-mcu-r5f0_0-fw, size 59316
```

```text
$ sudo mcu-console version
Mo62A MCU console, REL.MCUSDK.K3.11.01.00.16+, built Oct 21 2026 13:52:25, 800000000 Hz
```

请保留 `/opt/ti/firmware/am62a-mcu-r5f0_0-fw` 文件本身，这样 [还原](#real-time-cores-examples--restore-the-original-firmware) 时只需重设链接。切换和还原都经过了重启验证。更新系统镜像时，这些链接可能被替换。

### 与 Linux 通信（RPMsg） {#real-time-cores-rpmsg}

RPMsg 利用共享内存缓冲区（VRING）和硬件邮箱中断在 Linux 与远程核之间传递消息。它规定了寻址方式，载荷格式由双方约定。通信双方需要商定端点号和消息格式。按 TI 的术语，R5F 端点是服务端口，Linux 程序是客户端（[IPC 指南](https://software-dl.ti.com/mcu-plus-sdk/esd/AM62AX/11_01_00_16/exports/docs/api_guide_am62ax/IPC_GUIDE.html)）。

!!! info "已验证"
    本页所有操作均在运行 V1.1.0 镜像的 Mo62A 上完成，使用 TI `ipc_rpmsg_echo_linux` 固件的端点 14。测试覆盖了镜像自带的版本和按 [构建和运行固件](#real-time-cores-getting-started) 重新构建的版本，截图展示后者。

#### Linux 用户空间如何访问 R5F {#real-time-cores-rpmsg--how-linux-user-space-reaches-the-r5f}

| 层次 | Mo62A 上的实现 |
| --- | --- |
| 内核层 | `rpmsg_char` 驱动为每个核创建一个 `/dev/rpmsg_ctrlN`，并为每个打开的端点创建一个 `/dev/rpmsgN` |
| 库 | TI `ti-rpmsg-char` 0.6.9 提供 `/opt/ti/edgeai/lib/libti_rpmsg_char.so`（未安装头文件） |
| 固件 | 在端点 14 公布 `rpmsg_chrdev`，通过发送方端点回复 |

库会定位该核的控制设备、创建本地端点并返回一个文件描述符。可通过 `write()` 写入消息，通过 `read()` 读取消息。每条消息连同 RPMsg 头在内最多 512 字节，请将载荷限制在 496 字节以内。

镜像中的设备节点仅允许 root 访问。请用 `sudo` 运行以下程序，保留 `/dev/rpmsg*` 的原有权限。

#### 获取库的头文件 {#real-time-cores-rpmsg--get-the-library-headers}

镜像里的库对应 TI 标签 `0.6.9`。请在板上获取相同版本的源码（也可以从主机复制），其中包含 `ti_rpmsg_char.h`、`rproc_id.h` 和示例程序。

```bash
git clone --branch 0.6.9 --depth 1 https://git.ti.com/git/rpmsg/ti-rpmsg-char.git
cd ti-rpmsg-char
```

`rproc_id.h` 定义了各核的名称。在 AM62A 上，MCU R5F 对应 `R5F_MCU0_0`（`0`），C7x 对应 `DSP_C71_0`（`8`）。

#### 收发消息 {#real-time-cores-rpmsg--exchange-messages}

在板上使用预装的 GCC 编译 TI 示例，并以 MCU R5F 为目标运行。

```bash
gcc -O2 -Iinclude examples/rpmsg_char_simple.c -o rpmsg_char_simple \
    -L/opt/ti/edgeai/lib -lti_rpmsg_char -Wl,-rpath,/opt/ti/edgeai/lib -lpthread
sudo ./rpmsg_char_simple -r 0 -n 10
```

[![Mo62A 的 SSH 会话，显示 MCU R5F 的 RPMsg 通道、通过测试的 rpmsg_char_simple 及 rpmsg_echo_latency 返回的 1000 条匹配消息](images/mo62a-manual-676a801bc3f9d54c.png)](images/mo62a-manual-676a801bc3f9d54c.png)

```text
Sending message #9: hello there 9!
Received message #9: round trip delay(usecs) = 35160
hello there 9!

Communicated 10 messages successfully on rpmsg-char-0-3288

TEST STATUS: PASSED
```

`-p` 选择远端端点（默认 14），`-n` 指定消息数量。

!!! note "注意"
    `rpmsg_char_simple` 输出的延迟只计算两个 `tv_nsec` 字段的差值。虽然标为 `usecs`，实际单位为纳秒。如果收发跨越整秒边界，结果就会出错。因此上面一行的结果应读作约 35 µs。测量时请使用下一节的程序。

#### 测量往返时间 {#real-time-cores-rpmsg--measure-the-round-trip}

[`rpmsg_echo_latency.c`](https://developer.inhand.com/docs/downloads/real-time-cores/rpmsg_echo_latency.c) 发送带序号的消息，逐条等待回复（超时为 1 秒），检查回复是否匹配，并报告按完整 `CLOCK_MONOTONIC` 时间戳计算的往返时间分布。在 `ti-rpmsg-char` 目录中构建该程序。

```bash
gcc -O2 -Wall -Iinclude rpmsg_echo_latency.c -o rpmsg_echo_latency \
    -L/opt/ti/edgeai/lib -lti_rpmsg_char -Wl,-rpath,/opt/ti/edgeai/lib
sudo ./rpmsg_echo_latency 0 1000      # rproc id, message count [, endpoint]
```

测试板在 Linux 无其他负载时的结果如下。

```text
rproc 0, remote port 14, local port 1025, 1000 messages
round trip us: min 29.2 median 33.5 avg 34.7 p99 59.7 max 124.5
RESULT: PASS 1000/1000 replies matched
```

将测试延长至 10000 条消息，分别测试空闲状态和用 4 个 Shell 循环占满 4 个 Cortex-A53 核时的情况（运行 4 次 `timeout 60 sh -c 'while :; do :; done' &`）。

| Linux 负载 | 匹配消息数 | 中位数 | p99 | 最大值 |
| --- | --- | --- | --- | --- |
| 空闲 | 10000/10000 | 37.9 µs | 100.9 µs | 1988.4 µs |
| 4 个忙循环 | 10000/10000 | 35.1 µs | 485.6 µs | 6306.1 µs |

这里测量的是 Linux 从 `write()` 到收到匹配的 `read()` 所用的时间，包含两次内核边界切换及 Linux 调度时间。单看该值无法判断 R5F 的响应时间。负载升高后，中位数几乎不变，但 Linux 调度会使尾部延迟增大。普通优先级的忙循环就能把最大值提高到几毫秒。设计协议时，应确保 R5F 在时序敏感的循环中无需等待 Linux。

端点号错误时程序直接报错退出，不会挂起。

```text
$ sudo ./rpmsg_echo_latency 0 3 99
cannot open rproc 0 port 99
```

#### 查找端点所属的处理器核 {#real-time-cores-rpmsg--find-which-core-owns-an-endpoint}

`/dev/rpmsgN` 编号按创建顺序分配。请通过 sysfs 查找端点归属，避免依赖固定编号。

```bash
for e in /sys/class/rpmsg/rpmsg[0-9]*; do
  printf '%s  %s\n' "${e##*/}" "$(readlink -f "$e/device")"
done
```

含 `79000000.r5f` 的路径属于 MCU R5F，`78000000.r5f` 和 `7e000000.dsp` 分别属于设备管理器与 C7x。C7x 也会在端点 14 响应（`-r 8`）。其固件为 AI 软件栈提供服务，运行 AI 应用时请勿用它作为测试目标。

#### 设计自己的协议 {#real-time-cores-rpmsg--designing-your-own-protocol}

- 固定端点号，固件在调用 `RPMessage_waitForLinuxReady()` 后通过 `RPMessage_announce()` 公布该端点。
- 在每个载荷开头加入命令 ID 和长度或版本字段，并向发送方端点回复状态。
- 每次 Linux 读取都应设置超时，可参考 `rpmsg_echo_latency.c` 对 `poll()` 的用法。还要处理远程核重启的情况，此时端点会消失，需要重新打开。
- 数据超过单条消息容量时，将其写入双方约定的共享缓冲区，只发送偏移量。

[MCU 控制台](#real-time-cores-mcu-console) 在端点 15 上通过一个简易文本命令协议演示了这种方法。

### MCU 控制台 {#real-time-cores-mcu-console}

MCU 控制台是一个在 MCU R5F 上运行自编程序的最小示例。FreeRTOS 任务响应文本命令，Linux 端通过 `mcu-console` 输入命令。可通过 SSH 会话或 Mo62A 桌面终端使用。

从 V1.1.3 镜像起，MCU R5F 默认启动此固件（`/lib/firmware/mo62a-mcu-console.out`）。镜像未附带 Linux 端命令，请按 [直接试用预编译版本](#real-time-cores-mcu-console--try-it-without-building) 所述安装 `mcu-console`。

```text
$ sudo mcu-console
Connected to 79000000.r5f console on /dev/rpmsg5. Type 'help', or 'exit' to quit.
mcu> version
Mo62A MCU console, REL.MCUSDK.K3.11.01.00.16+, built Oct 21 2026 13:52:25, 800000000 Hz
mcu> tasks
task                 state prio stack_free
MO62A_CONSOLE        run      8       5776
IDLE                 ready    0       3816
Tmr Svc              block   31        720
LPM_MCU_SUSPEND      block    8      65128
RPMESSAGE_PING       block    8      64200
RPMESSAGE_CHAR_PING  block    8      64200
mcu> exit
```

#### 使用控制台 {#real-time-cores-mcu-console--use-the-console}

使用控制台需要在 MCU R5F 上运行控制台固件，请按 [直接试用预编译版本](#real-time-cores-mcu-console--try-it-without-building) 安装。安装后选择合适的访问方式。

##### SSH {#real-time-cores-mcu-console--ssh}

按 [首次启动](#getting-started-first-boot--ssh) 所述从计算机连接板卡，然后运行 `sudo mcu-console`。以下命令及响应通过 SSH 记录。

[![Mo62A 上的 SSH 会话，演示用 mcu-console 以交互和单命令方式访问 MCU R5F 控制台固件](images/mo62a-manual-8d5c35241e2d4f34.png)](images/mo62a-manual-8d5c35241e2d4f34.png)

##### 本地桌面 {#real-time-cores-mcu-console--local-desktop}

在 HDMI 桌面上，从应用程序菜单打开终端并运行相同命令。

[![Mo62A 的 HDMI 显示器上打开了 XFCE 桌面，在本地终端运行 mcu-console 访问 MCU R5F 控制台固件](images/mo62a-manual-9dba4bf486ba98ef.png)](images/mo62a-manual-9dba4bf486ba98ef.png)

#### 命令 {#real-time-cores-mcu-console--commands}

| 命令 | 响应 |
| --- | --- |
| `help` | 命令列表 |
| `version` | SDK 版本、构建日期和时间、R5F 时钟频率 |
| `uptime` | 固件启动后经过的时间 |
| `load` | FreeRTOS 测得的 R5F CPU 总负载 |
| `tasks` | FreeRTOS 各任务的状态、优先级及剩余栈空间（字节） |
| `echo <text>` | 返回 `<text>` |

其他输入均返回 `unknown command '<name>', try help`。每条回复都能装入一条 RPMsg 消息，最长 496 字节。

#### 工作原理 {#real-time-cores-mcu-console--how-it-works}

控制台在 TI 的 `ipc_rpmsg_echo_linux` 示例基础上扩展，原有的回显端点及 TI 正常关停机制仍然可用。

| 运行端 | 组件 | 用途 |
| --- | --- | --- |
| R5F | `mo62a_console.c` | 创建端点 15，并以 `rpmsg_chrdev` 为名向 Linux 公布该端点。运行一个任务，每次读取一条命令，生成回复并发回 |
| R5F | `ipc_rpmsg_echo.c` | 保留 TI 原有代码，仅在 Linux 就绪后增加一次 `mo62a_console_start()` 调用 |
| R5F | `example.syscfg` | 将与 DM R5F 和 C7x 的 IPC 设为 `NONE`，使固件仅与 Linux 通信，见 [已知问题](#real-time-cores-examples--the-ti-echo-example-hangs-after-repeated-reloads) |
| Linux | 内核 `rpmsg_char` | 为公布的端点创建 `/dev/rpmsgN` 设备 |
| Linux | `mcu-console` | Python 脚本，查找 `79000000.r5f` 上端点 15 对应的设备，写入命令并等待回复，最长等待 1 秒 |

控制台任务等待消息时设有 100 ms 超时，以便在 Linux 停止该核时及时检测到并退出。板上无需安装库或编译器。

#### 直接试用预编译版本 {#real-time-cores-mcu-console--try-it-without-building}

下载预编译固件和 Linux 命令。该固件使用 [配置 SDK](#real-time-cores-sdk-setup) 指定的工具版本，从下方提供的源码构建而成。

- [mo62a-mcu-console.out](https://developer.inhand.com/docs/downloads/real-time-cores/mo62a-mcu-console.out)（59316 字节）及其 [SHA-256](https://developer.inhand.com/docs/downloads/real-time-cores/mo62a-mcu-console.out.sha256)
- [mcu-console.py](https://developer.inhand.com/docs/downloads/real-time-cores/mcu-console.py)，在板端安装为 `mcu-console`

将固件、校验文件和 Python 客户端复制到板上。更换固件前请保持串口控制台可用，并遵守 [重新加载限制](#real-time-cores-examples)。下面的子 Shell 在任何一步失败时都会退出，当前登录会话仍会保留。

```bash
(
set -euo pipefail
sha256sum -c mo62a-mcu-console.out.sha256
sudo install -m 0644 mo62a-mcu-console.out /lib/firmware/
sudo install -m 0755 mcu-console.py /usr/local/bin/mcu-console

MCU=
for name in /sys/class/remoteproc/remoteproc*/name; do
  [[ -r $name && $(cat "$name") == 79000000.r5f ]] || continue
  [[ -z $MCU ]] || { echo 'More than one MCU R5F found' >&2; exit 1; }
  MCU=${name%/name}
done
[[ -n $MCU ]] || { echo 'MCU R5F not found' >&2; exit 1; }
echo stop | sudo tee "$MCU/state"
echo -n mo62a-mcu-console.out | sudo tee "$MCU/firmware"
echo start | sudo tee "$MCU/state"

sudo mcu-console version
)
```

内核日志会显示端点 15 新增的通道（`0xf`）。

```text
remoteproc remoteproc1: Booting fw image mo62a-mcu-console.out, size 59316
remoteproc remoteproc1: remote processor 79000000.r5f is now up
virtio_rpmsg_bus virtio0: creating channel ti.ipc4.ping-pong addr 0xd
virtio_rpmsg_bus virtio0: creating channel rpmsg_chrdev addr 0xe
virtio_rpmsg_bus virtio0: creating channel rpmsg_chrdev addr 0xf
```

固件日志也会显示控制台信息。

```text
[mcu-r5f0-0]     0.017495s : [MO62A CONSOLE] ready at end point 15
```

在脚本中，将命令作为参数传入即可单独执行。

```bash
sudo mcu-console load
sudo mcu-console echo hello from Linux
```

```text
cpu load 0.03 %
hello from Linux
```

#### 自行构建 {#real-time-cores-mcu-console--build-it-yourself}

获取 [mo62a_mcu_console.diff](https://developer.inhand.com/docs/downloads/real-time-cores/mo62a_mcu_console.diff)（其中也包含 [mo62a_console.c](https://developer.inhand.com/docs/downloads/real-time-cores/mo62a_console.c)）。在主机上复制 TI 示例并应用补丁。

```bash
cd ~/ti/mcu_plus_sdk_am62ax_11_01_00_16/examples/drivers/ipc
cp -r ipc_rpmsg_echo_linux mo62a_mcu_console
cd mo62a_mcu_console
patch -p1 < ~/Downloads/mo62a_mcu_console.diff

cd ~/ti/mcu_plus_sdk_am62ax_11_01_00_16
make -s -C examples/drivers/ipc/mo62a_mcu_console/am62ax-sk/mcu-r5fss0-0_freertos/ti-arm-clang \
     all PROFILE=release
```

```text
patching file am62ax-sk/mcu-r5fss0-0_freertos/example.syscfg
patching file am62ax-sk/mcu-r5fss0-0_freertos/ti-arm-clang/makefile
patching file ipc_rpmsg_echo.c
patching file mo62a_console.c
```

该补丁将 `mo62a_console.c` 添加到 Makefile，将输出文件改名为 `mo62a_mcu_console`，在 `ipc_rpmsg_echo.c` 中增加两行，并在 `example.syscfg` 中禁用与 DM R5F 和 C7x 的 IPC。供 Linux 加载的固件是 `ti-arm-clang` 目录下的 `ipc_rpmsg_echo.mcu-r5f0_0.release.strip.out`。将其复制到板端，命名为 `mo62a-mcu-console.out`，然后按上文加载。自行构建的时间不同，因此校验值也不同。

[![主机终端中复制 TI 示例、应用 MCU 控制台补丁并构建固件的过程](images/mo62a-manual-a5cd6eca13ccf2c6.png)](images/mo62a-manual-a5cd6eca13ccf2c6.png)

#### 添加命令 {#real-time-cores-mcu-console--add-a-command}

命令匹配在 `console_execute()` 中完成。要新增命令，请比较命令字并将回复写入 `out`。

```c
else if (strcmp(line, "ticks") == 0)
{
    snprintf(out, size, "%u ticks", (unsigned)ClockP_getTicks());
}
```

请使用 SDK 的驱动移植层（`ClockP`、`TaskP`、`SemaphoreP`）或 SDK 配置启用的 FreeRTOS 调用。例如，`xPortGetFreeHeapSize()` 无法链接，因为 SDK 构建 FreeRTOS 时选用的 `heap_3` 使用 C 库的内存分配器。

重新构建、复制并加载固件。每条回复应小于 496 字节。如果固件中还有时序敏感的任务，请避免在控制台任务里执行耗时操作，并为时序敏感的任务设置高于控制台的优先级（`CONSOLE_TASK_PRI` 为 8）。

#### Mo62A 实测情况 {#real-time-cores-mcu-console--tested-on-mo62a}

- 在 SSH 会话和 Mo62A 桌面终端中，均测试了全部六条命令、交互模式和单命令模式。
- 未使用 `sudo` 时，命令停止并提示 `/dev/rpmsg5: permission denied, run with sudo`。
- TI 回显端点 14 仍能正常工作。运行控制台固件时，[`rpmsg_echo_latency`](#real-time-cores-rpmsg--measure-the-round-trip) 测试的 1000/1000 条消息均匹配。
- 连续对控制台固件执行 30 轮停止、加载和启动操作，30/30 轮均进入接收循环并通过回显测试。
- `echo stop` 在约 0.1 秒内完成，状态变为 `offline`。此时 `mcu-console` 显示 `MCU console not found`。执行 `echo start` 后控制台恢复响应。
- MCU R5F 运行控制台固件期间，C7x AI [基准测试](#application-development-ai-benchmarks) 仍将 329/329 个节点卸载到加速器执行，100 次运行的中位数为 10.84 ms。

如需恢复镜像自带固件，请参阅 [恢复原固件](#real-time-cores-examples--restore-the-original-firmware)。

### 恢复、已知问题与验证状态 {#real-time-cores-examples}

#### 恢复原固件 {#real-time-cores-examples--restore-the-original-firmware}

默认固件取决于镜像版本。从 V1.1.3 起使用 `/lib/firmware/mo62a-mcu-console.out`（[MCU 控制台](#real-time-cores-mcu-console)），V1.1.2 及更早版本使用 `/opt/ti/firmware/am62a-mcu-r5f0_0-fw` 中的 TI 回显示例。除非手动覆盖，否则两份文件均保留在原处。可按以下步骤还原。

##### 1. 重置启动链接 {#real-time-cores-examples--1-reset-the-boot-link}

如果之前修改过启动链接，请恢复原指向。V1.1.3 及更新版本的镜像执行以下命令。

```bash
sudo ln -sfn mo62a-mcu-console.out /lib/firmware/am62a-mcu-r5f0_0-fw
```

V1.1.2 及更早版本的镜像执行以下命令。

```bash
sudo ln -sfn /opt/ti/firmware/am62a-mcu-r5f0_0-fw /lib/firmware/am62a-mcu-r5f0_0-fw
```

##### 2. 加载原固件 {#real-time-cores-examples--2-load-the-original-firmware}

可立即加载而无需重启，也可重启板卡，让该核通过启动链接加载固件。

```bash
MCU=$(grep -l '^79000000.r5f$' /sys/class/remoteproc/remoteproc*/name | xargs dirname)
echo stop | sudo tee "$MCU/state"
echo -n am62a-mcu-r5f0_0-fw | sudo tee "$MCU/firmware"
echo start | sudo tee "$MCU/state"
```

##### 3. 确认文件和运行版本 {#real-time-cores-examples--3-confirm-the-file-and-the-running-version}

```bash
sha256sum "$(readlink -f /lib/firmware/am62a-mcu-r5f0_0-fw)"
sudo head -1 /sys/kernel/debug/remoteproc/${MCU##*/}/trace0
```

```text
29228716885522642ba205e9b1256f33d08b32512699c0fbedf2bc1bfb502a4c  /opt/ti/firmware/am62a-mcu-r5f0_0-fw
[mcu-r5f0-0]     0.000502s : [IPC RPMSG ECHO] Version: REL.MCUSDK.K3.11.01.00.03+ (Jun 16 2025 08:51:33):
```

上面的校验值是在 V1.1.0 镜像上记录的，见 [概览](#real-time-cores-overview--firmware-files)。使用 V1.1.3 镜像时，链接指向 `/usr/lib/firmware/mo62a-mcu-console.out`，其 SHA-256 为 `b74622b86f0a237ae103791df5d7f20f0d6a45ee2ca46127b83b2aa9f18ea693`。自行安装的文件（如 `/lib/firmware/mo62a-mcu-console.out` 和 `/usr/local/bin/mcu-console`）可以保留，也可用 `sudo rm` 删除。

#### 已知问题 {#real-time-cores-examples--known-issues}

##### 反复加载 TI 回显示例后卡死 {#real-time-cores-examples--the-ti-echo-example-hangs-after-repeated-reloads}

现象为板卡开机后多次启动 MCU R5F，再次启动时跟踪日志只显示第一行。

```text
[mcu-r5f0-0]     0.000487s : [IPC RPMSG ECHO] Version: REL.MCUSDK.K3.11.01.00.03+ (Jun 16 2025 08:51:33):
```

此时能看到 RPMsg 通道，但没有任何消息得到响应，下一次 `echo stop` 在 5 秒后失败。

```text
platform 79000000.r5f: k3_r5_rproc_stop: timeout waiting for rproc completion event
remoteproc remoteproc1: can't stop rproc: -16
```

通过 SSH 使用镜像自带固件和 [reload-cycle.sh](https://developer.inhand.com/docs/downloads/real-time-cores/reload-cycle.sh) 复现了此问题。第 4 次重新加载（开机后第 5 次启动）时，固件未进入接收循环，此后无法停止该核。

[![Mo62A 上的 SSH 会话，原装 MCU R5F 固件在第 4 次重新加载时卡死，echo stop 返回 Device or resource busy，内核报告 can't stop rproc -16，跟踪日志中仅有版本行](images/mo62a-manual-bd3e433119f363b6.png)](images/mo62a-manual-bd3e433119f363b6.png)

现象及初步分析如下。原装固件测试两次，修改后构建的固件测试一次，三次测试均在开机后第 5 次启动时卡死（开机自动启动计为第 1 次）。启动时 `ipc_rpmsg_echo_linux` 调用 `IpcNotify_syncAll()`，通过硬件邮箱向 SysConfig 启用的所有 RTOS 核发送同步消息，此处为 DM R5F 和 C7x。`IpcNotify_sendMsg()` 在最高优先级任务（31）中循环等待邮箱 FIFO 出现空位。在此期间，接收任务（优先级 8）和关停处理都无法运行。每次成功启动的次数相同，推测可能是其他核没有读取 MCU R5F 重启后发出的同步消息，导致 FIFO 填满。尚未通过读取邮箱寄存器证实这一推测。按下文移除同步操作后，未再出现此问题。

恢复方法为重启板卡。该内核的 R5F remoteproc 驱动必须收到固件对关停请求的确认后才能停止该核，没有强制停止功能。

仅与 Linux 通信的固件可以省去同步操作。在示例的 `example.syscfg` 中将与其他 RTOS 核的 IPC 设为 `NONE`（SysConfig 中选择 TI DRIVERS 下的 IPC），即可避开此问题。

```text
ipc.r5fss0_0              = "NONE";
ipc.c75ss0_0              = "NONE";
```

[MCU 控制台](#real-time-cores-mcu-console) 采用了这一方法，连续通过 30 轮停止、加载和启动测试，C7x AI 基准测试结果未受影响。因此 V1.1.3 镜像默认启动 MCU 控制台。[空闲挂起（suspend-to-idle）](#system-configuration-sleep-and-wake) 每轮都会停止并重启 MCU R5F，若加载 TI 示例，板卡开机后从第 5 轮起就会被拒绝。如果固件确实需要与 C7x 或 DM R5F 进行 IPC，双方还需处理反复启动的情况。Mo62A 尚未验证这一场景。

测试脚本为 [reload-cycle.sh](https://developer.inhand.com/docs/downloads/real-time-cores/reload-cycle.sh)。将它放在 [Linux 通信](#real-time-cores-rpmsg--measure-the-round-trip) 中的 `rpmsg_echo_latency` 程序所在目录，运行 `sudo bash reload-cycle.sh <firmware name> <cycles>`。脚本会反复加载固件，每次等待日志出现“end point 14”后运行回显测试。使用未经修改的 TI 示例测试时，请做好重启板卡的准备。

##### 其他注意事项 {#real-time-cores-examples--other-observations}

- TI 的 `rpmsg_char_simple` 示例输出的延迟单位为纳秒，虽然标为 `usecs`，而且计算忽略了秒字段。详见 [Linux 通信](#real-time-cores-rpmsg--exchange-messages)。
- SysConfig 对 SDK 示例发出 `The device AM62A7-Q1 has been automatically selected` 警告，不影响构建。
- `xPortGetFreeHeapSize()` 无法链接，因为 SDK 使用 `heap_3` 构建 FreeRTOS。

#### 故障排查 {#real-time-cores-examples--troubleshooting}

| 现象 | 检查项 |
| --- | --- |
| `echo stop` 返回 `Device or resource busy` | 若 `sudo dmesg` 显示 `timeout waiting for rproc completion event`，说明固件已无响应。请重启并参阅上述已知问题 |
| `can't change firmware while running` | 先停止该核，状态必须为 `offline` |
| `echo start` 失败并提示 `No such file or directory`，该核保持 `offline` 状态 | `sudo dmesg` 显示 `Direct firmware load for <name> failed with error -2`。写入 `firmware` 的名称必须对应 `/lib/firmware` 中的文件 |
| 跟踪日志到版本行就停止 | 固件在任务运行前已阻塞。如果使用 TI 示例，请参阅上述已知问题 |
| `mcu-console` 报告 `MCU console not found` | 控制台固件未运行，或该核已停止。请查看 `cat $MCU/state $MCU/firmware` |
| 访问 `/dev/rpmsg*` 或 `trace0` 时出现 `permission denied` | 请使用 `sudo`，设备节点和 debugfs 仅允许 root 访问 |
| 超时时间内未收到回复 | 端点号或固件协议不匹配，请查看 `/sys/bus/rpmsg/devices` 中的通道列表 |

#### 已验证的内容 {#real-time-cores-examples--what-has-been-tested}

全部结果均来自一块运行 V1.1.0 镜像（Linux 6.12.35 PREEMPT_RT）的 Mo62A，使用 MCU+ SDK 11.01.00.16、TI Arm Clang 4.0.1.LTS 和 SysConfig 1.24.0。

| 物品 | 结果 |
| --- | --- |
| 安装 SDK、编译器和 SysConfig | 安装包校验值与 ti.com 一致，并在全新 Ubuntu 22.04 容器中从头复验 |
| 构建 TI 回显示例和 MCU 控制台 | 分别在 Ubuntu 24.04 和全新容器中完成构建 |
| 从 Linux 加载固件、跟踪日志及内核日志 | 用构建的 TI 回显示例和 MCU 控制台完成验证 |
| Linux 用户空间消息收发 | `rpmsg_char_simple` 通过，`rpmsg_echo_latency` 中 1000/1000 条消息均匹配 |
| MCU 控制台命令，含单命令和交互两种模式 | 已验证 |
| 反复重新加载 | TI 回显示例在开机后第 5 次启动时卡死（3/3 次测试复现）。MCU 控制台通过 30/30 轮测试 |
| 正常停止与重启 | 使用 MCU 控制台完成验证 |
| 通过链接启动固件并还原 | 切换和还原均经过重启验证 |
| MCU R5F 运行自编固件期间的 C7x AI 基准测试 | 329/329 个节点均卸载到加速器执行，结果不变 |

本节未覆盖 CCS 的 JTAG 调试、低功耗模式、MCU R5F 对主域外设或引脚的使用、唤醒域（DM）R5F、C7x 固件、R5F 任务的时序保证以及电机或 CAN 等实时控制应用。如需使用这些功能，请参阅《[TI MCU+ SDK 用户指南](https://software-dl.ti.com/mcu-plus-sdk/esd/AM62AX/11_01_00_16/exports/docs/api_guide_am62ax/index.html)》并在实际硬件上验证。

## Mo 62A 硬件开发 {#hardware-development}

先查阅规格并识别连接器，再针对目标板检查供电、散热及机械安装是否合适。各页会分别标明已公布的额定参数、设计参考和有记录的测试结果。

### 硬件指南 {#hardware-development--hardware-guides}

| 指南 | 内容概览 |
| --- | --- |
| [概述与规格](#hardware-development-overview) | 产品规格、配置和验证范围 |
| [硬件接口](#hardware-development-hardware-interfaces) | 连接器位置、电气要求和扩展信号 |
| [功耗与散热](#hardware-development-power-and-thermal) | 额定供电参数、实测负载、散热和传感器读数 |
| [机械结构](#hardware-development-mechanical) | 2D图纸、STEP 模型、尺寸和机箱预留空间 |
| [原理图](#hardware-development-schematics) | 电路文件、图页索引和来源及修订说明 |
| [硬件版本](#hardware-development-hardware-revisions) | PCB 和装配版本识别及文档版本 |

### 硬件文件 {#hardware-development--hardware-files}

请从 [资源下载](#resource-download) 获取规格书、原理图、元件布局图、机械图（2D）、机械图（DXF）、3D模型（STEP）及 40 针排针引脚定义。请将各文件的版本和 SHA-256 校验值一并存入设计记录。

### 概述与规格 {#hardware-development-overview}

Mo62A 基于 TI AM62A 视觉处理器。下表分别列出产品规格和所选系统镜像的信息。硬件额定参数不能代表应用的基准测试结果。实测推理耗时见 [AI 基准测试](#application-development-ai-benchmarks)，远程处理器的实际归属见 [实时核](#real-time-cores-overview)。

[![Mo 62A 开发板元件面俯视图](images/mo62a-manual-20492a81ce59449c.png)](https://developer.inhand.com/docs/img/boards/mo-62a.png)

#### 规格 {#hardware-development-overview--specifications}

##### 硬件 {#hardware-development-overview--hardware}

| 参数 | 规格 |
| --- | --- |
| 处理器 | TI AM62A74，4 × Arm Cortex-A53，最高 1.4 GHz，另含 MCU Cortex-R5F 和设备管理器 Cortex-R5F（保留） |
| AI 加速器 | C7x DSP + MMA, 2 TOPS |
| ISP 与视觉处理 | 片上 ISP 和 VPAC（RGB-IR、WDR、LDC） |
| 内存 | LPDDR4，2 / 4 GB（默认 2 GB），型号为 MO62A-2G / MO62A-4G |
| Storage（存储设备） | microSD 卡 |
| 以太网 | 1 个千兆以太网接口 |
| USB | 4 个 USB 2.0 Type-A 端口 |
| 显示 | 1 个 micro HDMI 接口 |
| 摄像头 | 1 路 4 通道 MIPI CSI-2，22 针、间距 0.5 mm 的 FPC 连接器。请核对排线引脚定义和触点朝向 |
| 音频 | 3.5 mm 插孔，另可通过 40 针排针使用 PCM |
| 扩展 | 40 针排针，支持 GPIO / I²C / SPI / UART / PWM / PCM，逻辑电平为 3.3 V |
| 调试 | 1 路 TTL UART 控制台（115200 8N1） |
| 风扇 | 1 个 4 针风扇排针接口 |
| 按键 | 1 个电源键（S1，接 PMIC 输入端，具体行为取决于软件配置） |
| LED 指示灯 | PWR, USER |
| RTC | 外置 RTC 和电池连接器，未测试电池供电下的走时保持情况 |

##### 无线通信 {#hardware-development-overview--wireless}

| 参数 | 规格 |
| --- | --- |
| Wi-Fi | 双频 Wi-Fi 5（802.11ac） |
| 蓝牙 | BLE 4.2 |
| 天线 | 板载卡扣式天线 |

##### 供电与机械参数 {#hardware-development-overview--power--mechanical}

| 参数 | 规格 |
| --- | --- |
| 电源输入 | USB Type-C，5 V / 5 A |
| 功耗 | 最大额定功率为 25 W，此值不代表工作负载的实测功耗 |
| 尺寸与重量 | 85 × 56 mm，47 g |
| 散热 | 主动散热风扇（选配），4 针风扇连接器 |
| 工作温度 | 0 – 50 °C |
| 存储温度 | -20 – 70 °C |

##### 软件 {#hardware-development-overview--software}

| 参数 | 规格 |
| --- | --- |
| 操作系统 | Debian（trixie），Linux 6.12.35，镜像版本 V1.1.3 |
| AI 运行时 | TI TIDL 配合 ONNX Runtime / TFLite |
| 开发工具 | Python, C/C++, OpenCV, GStreamer, NumPy, apt |
| 安全性 | SoC 具备相应安全能力，尚未验证板级安全启动配置 |

#### 设计参考与验证范围 {#hardware-development-overview--design-reference-and-validation-scope}

系统框图和电路源文件见 [原理图](#hardware-development-schematics--preview-and-connector-references)，连接器位置见 [硬件接口](#hardware-development-hardware-interfaces--connector-map)。设计图中列出的功能不一定已启用或经过验证。板上没有内置 PoE 受电设备（PD）或电源转换器，实测系统从 microSD 卡启动，未使用旧版原理图中的可选 eMMC 模块。

| 项目 | 现有依据 | 适用范围及限制 |
| --- | --- | --- |
| Linux 系统 | [首次启动](#getting-started-first-boot) 和 [系统信息](#mo-os-using-mo-os) | 结果适用于文档所述的镜像和开发板 |
| AI 推理 | [Python/C++ 接口](#application-development-ai-inference-apis)、示例模型及实测结果 | 加速器的 TOPS 额定值无法直接表示模型帧率（FPS） |
| 摄像头 | [使用 IMX219 采集 JPEG 图像](#application-development-camera-and-video) | 经 TI ISP 处理后由 CPU 进行 JPEG 编码，硬件编码尚未通过验证 |
| 扩展 | [GPIO、UART5 和 PWM 环回测试](#application-development-gpio-and-peripherals) | 未对所有 HAT、SPI 或外接 I²C 设备进行统一认证 |
| 供电与散热 | 产品额定参数和 [六种实测工作负载](#hardware-development-power-and-thermal) | 依据为仪表人工读数和传感器日志，不能据此确定绝对最大功率或判定环境适应性合格 |
| MCU R5F / FreeRTOS | [MCU 控制台](#real-time-cores-mcu-console)、RPMsg、30 次重新加载循环及与 AI 任务并行运行 | 示例已在 MCU R5F 上验证，DM R5F 仍保留用于系统管理 |
| 安全启动 | SoC/SDK 功能及 [配置指南](#low-level-development-secure-boot) | 尚未验证板级密钥配置 |

内存容量在订购时选定。规格书 V1.5 列出了 2 GB（默认）和 4 GB 两种配置。请确认所购 SKU，并使用 `free -h` 查看 Linux 可见的内存。由于部分内存已预留，这一读数不能直接反映实际安装的 DRAM 容量。

#### 集成参考 {#hardware-development-overview--integration-references}

- [硬件接口](#hardware-development-hardware-interfaces) 介绍物理引脚、电压、Linux 映射关系及连接器位号差异。
- [功耗与散热](#hardware-development-power-and-thermal) 介绍额定供电参数、实测负载和传感器实时读数。
- [机械结构](#hardware-development-mechanical) 提供可下载的装配 STEP 模型、校验和验证方法、CAD 视图及标称尺寸的适用限制。
- [原理图](#hardware-development-schematics) 和 [硬件版本](#hardware-development-hardware-revisions) 介绍已验证的下载文件及硬件识别的限制。
- [开发板对比](https://developer.inhand.com/hardware/#compare) 提供产品层面的比较。迁移前请核实目标板上已实测的操作流程。

#### 下载资源 {#hardware-development-overview--downloads}

| 文档 | 版本号 | 下载 |
| --- | --- | --- |
| 规格书 | V1.5 | [PDF](https://developer.inhand.com/docs/downloads/hardware/mo62a/Mo62A_datasheet_V1.5-20261026.pdf) |

请对照 [SHA-256 校验值](https://developer.inhand.com/docs/downloads/hardware/mo62a/SHA256SUMS.txt) 校验下载的文件。

全部硬件文件见 [资源下载](#resource-download)，系统镜像见 [操作系统镜像](https://developer.inhand.com/software/#os-images)。

### 硬件接口 {#hardware-development-hardware-interfaces}

先查看连接器位置图并核对电气要求，再通过 [40 针引脚表](#hardware-development-hardware-interfaces--expansion-header) 查找信号及对应的 Linux GPIO 线路。可直接运行的 GPIO、UART 和 PWM 示例见 [GPIO 与外设](#application-development-gpio-and-peripherals)。

!!! warning "接线前请先断电"
    排针信号使用 3.3 V 逻辑电平。请勿向 GPIO 施加 5 V 电压，或将两个输出端相连。即使 HAT 的机械结构匹配，也需确认信号与软件是否兼容。连接任何设备前，请先在板上找到物理引脚 1。

<a id="hardware-development-hardware-interfaces--locate-the-board-features"></a>

#### 连接器位置图 {#hardware-development-hardware-interfaces--connector-map}

下图使用 Mo62A 的标准元件面产品照片，40 针排针位于上边缘，USB 和以太网端口位于右侧。编号从顶部的 J6 开始按顺时针排列，仅用于标记位置，不代表电气引脚编号。图片保留原始透视效果，不能用作正投影视图或尺寸依据。

[![Mo62A 标准元件面照片，从 40 针排针开始顺时针排列醒目且对齐的位置标记 01 至 14，电气引脚编号另见 J6 一节](images/mo62a-manual-186e8b70c1973060.svg)](https://developer.inhand.com/docs/img/hardware-development/mo62a-connectors-numbered.svg)

| 位置标记 | 连接器或控制器件 | 用途与后续检查 |
| --- | --- | --- |
| 01 | J6 · 40 针扩展接口 | 3.3 V 信号及独立的电源和接地引脚，详见 [J6 朝向与引脚分配](#hardware-development-hardware-interfaces--expansion-header) |
| 02 | J1 · 风扇 | 4 针风扇连接器，请对照下文核实引脚定义和线缆 |
| 03 | USB Type-A | 四个 USB 2.0 端口，两两上下堆叠，共用上行链路和供电额度 |
| 04 | 以太网 | 千兆 RJ45 端口，板上未集成 PoE 电源转换功能 |
| 05 | J5 · 变压器抽头 | 需外接匹配的 PoE 受电设备（PD）或转换器，不能作为稳压 5 V 输出使用 |
| 06 | JP1 · CSI 摄像头 | 22 针、间距 0.5 mm 的 FPC 连接器，请核对排线引脚定义和触点朝向 |
| 07 | 3.5 mm 音频插孔 | 板载模拟音频接口 |
| 08 | J4 · 调试 UART | 3.3 V TTL 控制台，不兼容 RS-232，串口参数为 115200 8N1 |
| 09 | micro HDMI | 显示输出，请使用匹配的线缆 |
| 10 | J2 · RTC 电池 | 2 针备用电池连接器，请确认电池类型和极性 |
| 11 | USB-C · 电源输入 | 5 V 供电，详见 [功耗与散热](#hardware-development-power-and-thermal) |
| 12 | 状态指示灯 | Linux 提供红色和绿色 LED 设备，详见 [控制器件与板卡识别](#hardware-development-hardware-interfaces--controls-and-board-identification) |
| 13 | S1 · 电源键 | PMIC 的电源键输入，具体行为取决于软件配置 |
| 14 | CON1 · 天线 | Wi-Fi 和 BLE 共用的天线接口 |

打开图片即可放大。接线前，请核对实物板上的连接器外形、丝印和引脚 1 标记。J5 是变压器抽头排针，不能用作 5 V 电源，详见 [其他连接器](#hardware-development-hardware-interfaces--other-connectors)。

##### 其他连接器 {#hardware-development-hardware-interfaces--other-connectors}

| 接口 | 板端连接 | 集成注意事项 |
| --- | --- | --- |
| 电源 | USB Type-C，5 V | 详见 [功耗与散热](#hardware-development-power-and-thermal) |
| 以太网 | 千兆 RJ45 端口，使用 DP83867 PHY | 变压器中心抽头引至 J5，可外接 PoE 受电设备（PD）或转换器 |
| PoE 排针 J5 | 2 × 2 排针，间距 2.54 mm，位于 RJ45 旁 | 变压器抽头为 1 脚 `TR1_TAP`、2 脚 `TR0_TAP`、3 脚 `TR3_TAP`、4 脚 `TR2_TAP`（原理图第 18 页）。这些引脚不能作为 GPIO 或稳压 5 V 输出使用 |
| USB | 通过集线器连接的四个 USB 2.0 Type-A 端口 | 共用上行链路和供电额度 |
| 显示 | 通过 SiI9022A 连接的 micro HDMI 接口 | 请使用已测试的 [显示配置](#mo-os-display-and-audio) |
| 音频 | 采用 TLV320AIC3106 的 3.5 mm 插孔 | 与选配的排针音频 HAT 相互独立 |
| 天线 | CON1，U.FL 型射频连接器 | Wi-Fi 和 BLE 共用天线，请按 [连接指南](#mo-os-network--shared-wi-fi-and-ble-antenna) 操作 |

!!! warning "J5 不能用作 5 V 电源排针"
    J5 需要外接匹配的 PoE 受电设备（PD）及电源转换板。将转换板的稳压 5 V 输出和地线接到 J6 上对应的电源和接地引脚，切勿将 J5 直接连接到 5 V 电源轨或 GPIO。请核对扩展板的引脚定义、极性、PoE 等级、额定输出、保护措施和机械间隙。仅凭四个引脚无法确定是否兼容。请勿同时通过 USB-C 和 HAT 接入两路可能相互冲突的电源。

映翰通报告曾通过 PoE HAT 成功上电。本次核查未复现该过程，也未记录具体的 HAT 型号、IEEE PoE 等级或实际供电功率。不能据此认定任意 PoE HAT 均适用。集成前请确认已获认可的配件信息。

<a id="hardware-development-hardware-interfaces--camera-fan-and-debug-uart"></a>

#### 摄像头与显示 {#hardware-development-hardware-interfaces--camera-and-display}

CSI 摄像头接口 JP1 为 22 针、间距 0.5 mm 的 FPC 连接器。仅支持 MIPI CSI-2 并不能保证 FPC 引脚定义或线缆兼容，请核对接线和触点朝向。实测传感器为 IMX219。插拔排线前请先断电，并参阅 [摄像头连接指南与 JPEG 采集测试](#application-development-camera-and-video)。

显示输出使用 micro HDMI。软件配置见 [显示与音频](#mo-os-display-and-audio)。

<a id="hardware-development-hardware-interfaces--40-pin-header-j6"></a>

#### 扩展排针 {#hardware-development-hardware-interfaces--expansion-header}

已发布的 [原理图](#hardware-development-schematics) 第 17 页将扩展排针标为 J6，将风扇连接器标为 J1。旧版 SDK 的 README 则分别称其为 J9 和 J6。本页沿用原理图位号。请同时核对实物板上的 `USER EXPN` 标记、连接器外形和引脚 1 标识。位号有冲突时，请勿仅凭位号选择连接器。

##### 确认实物朝向 {#hardware-development-hardware-interfaces--confirm-the-physical-orientation}

将开发板元件面按 [连接器位置图](#hardware-development-hardware-interfaces--connector-map) 所示方向放置，使 J6 位于上边缘，USB 和以太网端口位于右侧。下方单独的示意图标注物理引脚编号，请与位置图中的位置标记区分。

[![从元件面观察 J6 的物理编号。外排为 2 至 40，内排为 1 至 39。最左列为引脚 1 和 2，最右列为引脚 39 和 40](images/mo62a-manual-1cac651cbf7530d0.svg)](https://developer.inhand.com/docs/img/hardware-development/mo62a-j6-orientation.svg)

| 图中位置 | 物理编号 | 读图方法 |
| --- | --- | --- |
| 上排，靠近板外缘 | 2, 4, 6, …, 40 | 从左向右 |
| 下排，靠近板中心 | 1, 3, 5, …, 39 | 从左向右 |
| 最左列 | 2 在 1 上方 | 引脚 1 位于引脚 2 下方 |
| 最右列 | 40 在 39 上方 | 引脚 39 位于引脚 40 下方 |

上述方向只适用于从元件面观察的情况。翻转开发板后，左右方向看起来会相反。连接跳线或安装 HAT 前，请先断电并确认实物上的引脚 1 标记。

##### 信号参考 {#hardware-development-hardware-interfaces--signal-reference}

接线时使用物理引脚编号，编程时使用 SoC 控制器名称。HAT 上采用 BCM 编号的标记（例如 `GPIO17`）并不对应 Mo62A 上 Linux 的 GPIO 线路 17。下表适用于已测试的 `microSD-default` 配置。引脚 27/28 仍为摄像头 I²C 保留，电源和接地引脚不能用作 GPIO。启用外设的设备树覆盖层后，该外设会占用对应的信号引脚。

如需单独查阅精简图表，请 [打开逻辑引脚映射图](https://developer.inhand.com/docs/img/hardware-development/mo62a-40pin-reference.svg)。该图显示相同的引脚分配，不表示观察实物时的方向。可打印的 [40 针排针引脚定义 PDF](https://developer.inhand.com/docs/downloads/hardware/mo62a/Mo62A_pinout_V1.1-20261028.pdf) 将此表与朝向示意图合在一起。

| 物理引脚编号 | 电源或 SoC 信号 | GPIO 芯片与偏移量 | 复用功能 |
| --- | --- | --- | --- |
| 1 | 3.3 V | — | 电源 |
| 2 | 5 V | — | 电源 |
| 3 | `MCU_GPIO0_20` | `gpiochip0` / 20 | WKUP_I2C0 SDA |
| 4 | 5 V | — | 电源 |
| 5 | `MCU_GPIO0_19` | `gpiochip0` / 19 | WKUP_I2C0 SCL |
| 6 | GND | — | 地 |
| 7 | `GPIO0_39` | `gpiochip1` / 39 | GPIO |
| 8 | `GPIO1_25` | `gpiochip2` / 25 | UART5 TX |
| 9 | GND | — | 地 |
| 10 | `GPIO1_24` | `gpiochip2` / 24 | UART5 RX |
| 11 | `GPIO1_23` | `gpiochip2` / 23 | GPIO |
| 12 | `GPIO1_0` | `gpiochip2` / 0 | MCASP2 ACLKX |
| 13 | `GPIO0_42` | `gpiochip1` / 42 | GPIO |
| 14 | GND | — | 地 |
| 15 | `GPIO1_22` | `gpiochip2` / 22 | GPIO |
| 16 | `GPIO0_38` | `gpiochip1` / 38 | GPIO |
| 17 | 3.3 V | — | 电源 |
| 18 | `GPIO0_40` | `gpiochip1` / 40 | GPIO |
| 19 | `GPIO1_18` | `gpiochip2` / 18 | SPI0 MOSI |
| 20 | GND | — | 地 |
| 21 | `GPIO1_19` | `gpiochip2` / 19 | SPI0 MISO |
| 22 | `GPIO0_14` | `gpiochip1` / 14 | GPIO |
| 23 | `GPIO1_17` | `gpiochip2` / 17 | SPI0 CLK |
| 24 | `GPIO1_15` | `gpiochip2` / 15 | SPI0 CS0 |
| 25 | GND | — | 地 |
| 26 | `GPIO1_16` | `gpiochip2` / 16 | SPI0 CS1 |
| 27 | I2C2 SDA | 保留 | 摄像头总线 |
| 28 | I2C2 SCL | 保留 | 摄像头总线 |
| 29 | `GPIO0_36` | `gpiochip1` / 36 | GPIO |
| 30 | GND | — | 地 |
| 31 | `GPIO0_33` | `gpiochip1` / 33 | GPIO |
| 32 | `GPIO1_14` | `gpiochip2` / 14 | EHRPWM0 B |
| 33 | `GPIO1_13` | `gpiochip2` / 13 | EHRPWM0 A |
| 34 | GND | — | 地 |
| 35 | `GPIO0_91` | `gpiochip1` / 91 | MCASP2 AFSX |
| 36 | `GPIO1_9` | `gpiochip2` / 9 | EHRPWM1 A，与风扇共用控制器 |
| 37 | `GPIO0_41` | `gpiochip1` / 41 | GPIO |
| 38 | `GPIO1_5` | `gpiochip2` / 5 | MCASP2 AXR0 |
| 39 | GND | — | 地 |
| 40 | `GPIO1_2` | `gpiochip2` / 2 | MCASP2 AXR1 |

##### Linux 名称与实测状态 {#hardware-development-hardware-interfaces--linux-names-and-observed-state}

在实测镜像中，`gpiochip0` 对应 `4201000.gpio`（MCU GPIO0），`gpiochip1` 对应 `600000.gpio`（主域 GPIO0），`gpiochip2` 对应 `601000.gpio`（主域 GPIO1）。换用其他镜像时，请重新确认名称，芯片序号可能变化。

```bash
bootcfg show
sudo gpiodetect
sudo gpioinfo -c gpiochip2
```

[![Mo62A 实机检查结果，显示默认启动项、GPIO 控制器名称、三个 RTC 设备以及 ttyS2 控制台配置](images/mo62a-manual-59e1fdbaf898c8ca.png)](https://developer.inhand.com/docs/img/hardware-development/mo62a-interfaces.png)

GPIO 输出驱动、边沿监测和资源清理请按已测试的 [GPIO 与外设](#application-development-gpio-and-peripherals) 步骤操作。在 libgpiod v2 中，`gpioset --hold-period=2s` 指定最短保持时间，单凭此设置并不意味着进程会在两秒后退出。只要请求未释放，GPIO 就会保持输出。

#### 风扇、调试 UART 和 RTC {#hardware-development-hardware-interfaces--fan-debug-uart-and-rtc}

风扇、调试和电池使用各自独立的小型连接器，请勿将它们当作可互换的电源插座。

| 连接器 | 原理图引脚分配 | 连接前检查 |
| --- | --- | --- |
| J1 风扇，SH1.0-4p | 1 脚为 5 V，2 脚为 PWM，3 脚为 GND，4 脚为转速反馈 | 请使用匹配的风扇和线缆，切勿仅按线色判断 |
| J4 调试，SH1.0-3p | 1 脚为板端 RX，2 脚为 GND，3 脚为板端 TX | 3.3 V TTL USB 转 UART 适配器，波特率 115200，8N1 |
| J2 RTC 电池，SH1.0-2p | 1 脚为 GND，2 脚为 VBAT | 核实认可的电池类型和插头极性 |

调试 UART 为 `ttyS2`，与排针上的 UART5（`/dev/ttyS3`）不同。将适配器 TX 接板端 RX、适配器 RX 接板端 TX，并连接地线。请勿接入 RS-232 电平接口，也不要使用适配器的电源线为开发板供电。详见 [首次启动](#getting-started-first-boot--serial-console)。

J2 是电池连接器，不能直接安装 CR1220 纽扣电池。原理图将外置 RTC 标为 PCF85263ATL，Linux 报告的兼容驱动名称为 `pcf85363`。仅凭驱动名称无法确定板卡版本。本次核查未测试电池供电下的走时保持情况。

#### 控制器件与板卡识别 {#hardware-development-hardware-interfaces--controls-and-board-identification}

- **S1:** SDK 资料显示电源键接到 PMIC 的 `NPWRON` 输入端，与规格书 V1.5 的电源键标注一致。本页未测试短按和长按的行为，不能据此认定按键必定触发复位。
- **指示灯。** Linux 提供 `/sys/class/leds/red` 和 `/sys/class/leds/green`。可读取 `brightness` 和 `trigger` 查看软件状态。仅凭这些值无法确认实际显示的颜色，也无法核实所有开关机指示。已记录的启动顺序见 [首次启动](#getting-started-first-boot)。
- **板卡标识。** 参考图片中，J6 下方印有型号和版本丝印。请记录实物板上的标记和装配标签，参考图片无法确定手中板卡的版本。详见 [硬件版本](#hardware-development-hardware-revisions)。

<a id="hardware-development-hardware-interfaces--select-a-peripheral-function"></a>

#### 软件配置 {#hardware-development-hardware-interfaces--software-configuration}

使用 `bootcfg` 选择预设启动项。更改默认项会使开发板重启。重启后，请检查当前生效的设备树状态。如果 GPIO/PWM 环回跳线仍连接在板上，请勿启用音频覆盖层。

| 功能 | 物理引脚 | 启动项 | 验证范围 |
| --- | --- | --- | --- |
| GPIO | 未保留的信号引脚 | `microSD-default` | 已对三对引脚进行双向测试 |
| UART5 | 8 脚为 TX，10 脚为 RX | `microSD-uart5` | `/dev/ttyS3`，115200 8N1 环回测试通过 |
| EHRPWM0 | 33 A, 32 B | `microSD-ehrpwm0` | 引脚 33 实测为 50 Hz、占空比 25%，引脚 32 未测 |
| WKUP_I2C0 | 3 脚为 SDA，5 脚为 SCL | `microSD-i2c0` | 本次核查未测试外接 I²C 外设 |
| SPI0 | 19, 21, 23, 24, 26 | `microSD-spi0` | 本次核查未进行 SPI 环回测试 |
| MCASP2 音频 | 12、35、38、40 脚，控制信号使用 3/5 脚 | `microSD-audio` | 需要匹配的 WM8960 硬件和驱动 |

SDK 中包含组合覆盖层 `exp-periph`，但实测镜像未将其列为预设的 `microSD-periph` 启动项。支持的启动项、引脚冲突及恢复方法见 [设备树叠加](#system-configuration-device-tree-overlays)。

请通过 `/sys/class/pwm/pwmchip*/device` 查找 PWM 控制器。EHRPWM0 对应 `23000000.pwm`，风扇使用 `23010000.pwm`。不要将 `pwmchip0` 写死在代码中。排针引脚 36 与风扇共用 EHRPWM1 控制器，不能将其视为已独立测试的 PWM 输出。

#### 下载资源 {#hardware-development-hardware-interfaces--downloads}

| 文档 | 版本号 | 下载 |
| --- | --- | --- |
| 元件布局 | V1.1 | [PDF](https://developer.inhand.com/docs/downloads/hardware/mo62a/Mo62A_component_placement_V1.1-20260504.pdf) |
| 40 针排针引脚定义 | V1.1 | [PDF](https://developer.inhand.com/docs/downloads/hardware/mo62a/Mo62A_pinout_V1.1-20261028.pdf) |

请对照 [SHA-256 校验值](https://developer.inhand.com/docs/downloads/hardware/mo62a/SHA256SUMS.txt) 校验下载的文件。

<a id="hardware-development-hardware-interfaces--sources-and-checks"></a>

#### 来源及验证范围 {#hardware-development-hardware-interfaces--sources-and-validation-scope}

物理引脚映射已与 [SDK README](https://github.com/inhandnet/Mo62A#7-hardware-reference)、逐个焊盘的设备树定义、各个覆盖层及公开原理图交叉核对。图中全部 40 个引脚的逻辑映射均已检查。仅上文链接的 GPIO、UART5 和引脚 33 的 PWM 环回测试属于电气测试，其余条目供设计参考。

可在 [原理图原件第 17 页预览](#hardware-development-schematics--connector-circuits-sheet-17) 中查看 J6、J1、J4 和 J2，或从该页面下载完整 PDF。带标记的产品图片用于识别位置，具体引脚分配仍须查阅电路图。

### 功耗与散热 {#hardware-development-power-and-thermal}

<a id="hardware-development-power-and-thermal--power-supply-and-measurement-boundary"></a>

#### 供电要求 {#hardware-development-power-and-thermal--supply-requirements}

这些额定参数来自 [映翰通资源中心](https://www.inhand.com/en/resources-center/#/IndustrialDigitalization/AISingleBoardComputer/MO62A) 中 Mo62A 英文规格书 V1.5 第 5 页，均为已公布的产品额定值，未经本次文档测试台测量。

| 物品 | 公布值 | 说明 |
| --- | --- | --- |
| 输入 | USB Type-C，5 V | 请使用合适的 5 V 电源和线缆 |
| 电源额定参数 | 5 V / 5 A | 请核对适配器的 5 V 额定输出，仅看总功率无法判断是否合适 |
| 最大功耗 | 25 W | 产品公布的额定值，与下列工作负载的实测功耗不同 |
| 工作温度 | 0–50 °C | 产品工作温度范围，不能与 SoC 内部传感器读数等同 |

选择电源容量时，请计入 USB 设备、摄像头、风扇和所有 HAT 的功耗。J6 的引脚 2/4 连接至 5 V 电源轨，没有独立的供电额度。请勿同时通过排针和 USB-C 接入两路可能相互冲突的电源。板上没有内置 PoE 受电设备（PD）或电源转换器。J5 引出变压器抽头，不能提供稳压 5 V。使用 PoE 时，需外接匹配的 PD 或转换器，并按认可的方式将其 5 V 输出和地线接至 J6，详见 [硬件接口](#hardware-development-hardware-interfaces--other-connectors)。

如遇间歇性复位，请先用推荐电源和合适的短线缆进行测试，关机后移除非必需外设，并采集串口启动日志。测试压降和功耗需要外部测量设备。下列负载观测结果不能替代推荐电源规格及其外设供电要求。

#### 实测负载功耗与温度 {#hardware-development-power-and-thermal--measured-workload-power-and-temperature}

2026 年 10 月 22 日，测试人员在一套 Mo62A 开发环境中观测了从空闲到双摄像头 AI 应用叠加 CPU 负载的多种工况。记录的最高负载功率读数为 8.07 W。以下结果仅供应用规划参考，不能保证每块板、每个镜像或每种外设组合都达到相同数值。

**测量限制。** 功率值由人工读取 USB 功率表的屏幕示值，未计算时间平均功率，也未采集电气峰值。温度值来自三个片上传感器，采样频率约为 1 Hz，反映的是片上温度，不能当作环境温度。功率表读数未附精确时间戳，因此同一行的功率值和最高温度未必同时出现。这些短时测试无法证明系统已达到热平衡或能在机箱内持续运行，也无法确定电源最低额定要求或整板绝对最大功耗。

<a id="hardware-development-power-and-thermal--test-environment-and-electrical-boundary"></a>

##### 测量配置 {#hardware-development-power-and-thermal--measurement-setup}

功率表串接在 USB-C 供电线路中。读数包括开发板及由功率表下游供电的已连接外设，不含显示器的独立电源。因此，读数不能单独反映裸板、SoC 或 NPU 的功耗。

| 物品 | 记录条件 |
| --- | --- |
| 系统 | Mo62A V1.1.0 开发环境，Debian 13、Linux 6.12.35。未对全新安装的原始镜像进行鉴定 |
| CPU | 四个 Cortex-A53 核心，采用 performance 调频策略，观测频率为 1.4 GHz |
| AI 应用 | 已安装 C++ 版 `app_edgeai`，使用带 TIDL EP 的 ONNX Runtime 1.23.0 和 GStreamer 1.26.2。测试期间未更改软件包或固件 |
| 摄像头 | UGREEN Camera 4K 通过 USB 连接，Sony IMX219 通过 CSI 连接。USB 摄像头从 P2 起工作，CSI 摄像头仅在 P5 及其单独的短时预检中工作 |
| 其他连接 | USB 键盘、鼠标和 U 盘，以太网、3.5 mm 耳机、调试 UART、Micro HDMI、RTC 电池、microSD、40 针环回板以及已供电的风扇。Wi-Fi 始终保持连接 |
| 反向供电检查 | UART 只接 TX、RX 和 GND，环回板没有独立电源 |
| 外设活动 | 未额外施加 U 盘读写负载或网络吞吐压力，也未增加音频播放或 GPIO 输出驱动测试 |
| 散热 | 风扇按已有控制策略运行，PWM 未固定。未记录风扇型号、散热器细节、机箱配置和环境温度 |
| 功率表 | 仅配屏幕显示的 USB 功率表，由操作人员读取。未记录型号、精度、采样率和校准信息，也未随读数提供功率表照片或录像 |
| 板卡标识 | 本次测量未记录被测板的实际内存 SKU 和 PCB 标记 |

<a id="hardware-development-power-and-thermal--what-each-workload-tests"></a>

##### 工作负载 {#hardware-development-power-and-thermal--workloads}

P0 至 P2 保持 HDMI 登录画面可见。P3 至 P5 暂时停止登录画面服务，应用通过 KMS 直接显示。表中所列连接均予以保留，未单独记录接入 CSI 模块的准确时间。

| 工况 | 用途 | 负载 | AI 模型 |
| --- | --- | --- | --- |
| P0 | 在连接外设的条件下建立空闲基准 | 摄像头不采集图像，HDMI 显示登录画面，风扇和网络保持工作 | 无 |
| P1 | 单独施加 CPU 密集型负载以便对比 | 四个绑定到指定核心的工作线程各自对 1 MiB 缓冲区重复计算 SHA-256，登录画面保持可见 | 无 |
| P2 | 测量采集和软件解码的开销 | USB MJPEG 1280 × 720、30 fps → 软件 JPEG 解码 → 丢弃，不实时显示摄像头画面 | 无 |
| P3 | 完整的单摄像头视觉应用工况 | USB MJPEG 1280 × 720，协商帧率 60 fps → 解码 → 预处理 → 推理 → 检测框及类别 → KMS 显示 | YOLOX-S-Lite 8220，640 × 640，COCO |
| P4 | 观察同时运行的 CPU 任务造成的资源竞争 | 运行与 P3 相同的单摄像头应用，另加四个按普通优先级运行、绑定到指定核心的 SHA-256 工作线程 | 使用相同的 8220 模型和配套文件 |
| P5 | 观察摄像头、ISP、AI、显示和 CPU 的综合负载 | USB 摄像头加上经 TI ISP 处理的 IMX219 RAW8 1920 × 1080 输入。两路检测流、KMS 拼接显示和四个绑定到指定核心的低优先级工作线程（`nice 19`） | 两路数据流共用一个 8220 模型实例及其配套文件 |

P3 至 P5 使用 `ONR-OD-8220-yolox-s-lite-mmdet-coco-640x640`，检测阈值为 0.4。每次启动均报告一个 TIDL 子图，模型节点卸载数为 329/329。可下载的记录中包含 ONNX 文件的 SHA-256 校验值。本次测试没有训练或重新编译模型。

显示画布为 1920 × 1080。P3/P4 使用一个 1280 × 720 的应用视图，P5 使用两个 960 × 540 的视图。P5 的 CSI 配置目标为 30 fps，未单独测量 CSI 采集帧率（FPS）。P3 至 P5 的 USB 60 fps 表示设备报告的协商帧间隔所对应的帧率，不代表推理完成帧率。P2 明确限制为 30 fps，实际解码帧率约为 30 fps。

<a id="hardware-development-power-and-thermal--meter-readings-and-observed-temperature"></a>

##### 功率表读数与温度 {#hardware-development-power-and-thermal--meter-readings-and-temperatures}

最后一列为每次运行记录中三个温区的最高采样值，四舍五入保留两位小数。它不代表相对环境温度的温升、芯片额定温度或读取功率表瞬间的温度。

| 工况 | 电压（V） | 电流（A） | 功率（W） | 传感器最高读数（°C） |
| --- | --- | --- | --- | --- |
| P0 | 5.097 | 0.840 | 4.28 | 55.87 |
| P1 | 5.101 | 1.060 | 5.406 | 63.11 |
| P2 | 5.1 | 1.01 | 5.16 | 56.52 |
| P3 | 5.1 | 1.37 | 6.99 | 66.24 |
| P4 | 5.10 | 1.44 | 7.344 | 68.50 |
| P5 | 5.11 | 1.58 | 8.07 | 69.72 |

表中保留功率表所显示的精度，未用重新计算的瓦数替换表计读数。P4 采用操作人员更正后的读数。P5 的 8.07 W 是六个已报告的工作负载读数中的最高值，并非在该次运行期间单独采集的最大值。这些数据未用于确定瞬时峰值或平均功率。

| 工况 | 遥测样本数 | 负载启动至最后一次采样的时间（s） | 记录的温度范围（°C） |
| --- | --- | --- | --- |
| P0 | 300 | 300.003 | 52.151–55.867 |
| P1 | 194 | 197.723 | 55.216–63.114 |
| P2 | 203 | 204.504 | 53.470–56.517 |
| P3 | 265 | 269.978 | 54.781–66.235 |
| P4 | 234 | 247.155 | 57.810–68.495 |
| P5 | 287 | 300.319 | 55.433–69.717 |

这些时间反映日志记录的观测窗口。各次观测并非统一持续五分钟，也不包含后续清理时间。P1 的日志记录在监控程序正常结束前停止，随后停止了工作线程并确认其已退出。P3/P4 在取得读数后结束，P5 运行至约 300 秒的时限。P0 的功率表读数在空闲遥测窗口结束后上报。其余读数均在收到对应负载的读数请求后上报，未记录精确的观测时间。

[![Mo62A 的六条实测温度曲线，各负载的计时分别从零开始，每个采样点取三个片上传感器的最高读数，未进行平滑或外推](images/mo62a-manual-46f52fb951d17096.svg)](https://developer.inhand.com/docs/img/hardware-development/mo62a-power-temperature-20261022.svg)

此图根据遥测记录绘制，并非仪表照片。每条曲线都以对应负载启动时刻为起点。各次测试依次进行，起始温度不同，风扇转速也有变化。曲线在最后一个实测采样点结束，均未平滑或外推，也没有同步的功率曲线。

下载 [测量记录及全部温度、CPU 和风扇样本（JSON）](https://developer.inhand.com/docs/downloads/hardware/mo62a-power-temperature-20261022.json)。文件将人工上报的电压、电流和功率（V/A/W）与软件遥测数据分别记录，还包括每次运行的样本数、精确温度极值、模型标识、AI 运行摘要和测量限制。文件不含私有连接信息及原始终端会话。

<a id="hardware-development-power-and-thermal--ai-load-and-useful-application-throughput"></a>

##### CPU、DSP 与吞吐量 {#hardware-development-power-and-thermal--cpu-dsp-and-throughput}

以下平均值均剔除了各 AI 负载开始后的前 60 秒。CPU 忙碌率按全部四个核心统计，C7x 负载来自单个 TI 性能采集器。没有独立的加速器利用率计数器，因此这些数据不足以证明 NPU 已经满载。

| 工况 | CPU 忙碌率 | C7x 平均负载 | 应用吞吐量 |
| --- | --- | --- | --- |
| P3 | 45.11% | 82.08% | 单路约 20.64 fps |
| P4 | 每个核心均为 100% | 64.48% | 单路约 15.99 fps |
| P5 | 每个核心均为 100% | 84.48% | USB 约 10.17 fps，CSI 约 10.17 fps，合计约 20.34 fps |

应用吞吐量统计已完成后处理并提交给输出流水线的帧数。此数值不能当作显示器刷新率、采集到显示的端到端延迟或纯硬件推理计时。P5 的两个推理线程在应用全局计时中存在区间重叠，因此分别使用各路计数器。与推理调用计时的区别见 [性能与基准测试](#application-development-ai-benchmarks)。

P4 比 P3 多消耗 0.354 W，应用吞吐量却下降了约 22.5%。CPU 满载时，加速器未能维持同等负载。P5 比 P4 多消耗 0.726 W，两台摄像头同时工作且 CPU 工作线程低优先级运行时，C7x 负载保持在较高水平。P5 还改变了输入组合、ISP 活动和显示视图尺寸，因此不能用这组数据单独衡量优先级的影响或某个器件的功耗。

P5 两路处理计数器均持续递增。未另行提供操作人员对动态画面和可见检测框的确认或录像。因此，这些功耗与负载结果不能作为画面验收、模型精度验证或工业检测合格的依据。

<a id="hardware-development-power-and-thermal--limits-and-safe-interpretation"></a>

##### 测试结束条件与局限 {#hardware-development-power-and-thermal--completion-and-limits}

每次运行时限约为 300 秒，设置了 80 °C 的传感器停测阈值和风扇运行保护。P5 还检查了两路数据流是否持续处理。各次测试均未达到停测温度。该阈值是保守的测试保护设置，并未改变产品工作温度规格。

P5 结束时，AI 应用和 CPU 工作线程退出，登录画面恢复，摄像头已释放，开发板回到空闲状态。期间未重启开发板或复位远程处理器。摄像头的临时格式和控制设置已恢复，CSI 驱动仍保留一个色彩空间请求标志。CSI 持久化配置未变。

若要给出产品级最大功耗或散热指标，还需明确最终机箱、散热方式、环境温度、电源和线缆、外设供电预算、板卡型号及可重复的测试场景。应运行至热平衡，并使用合适的仪器测量启动和瞬态峰值。这里观测到的 4.28–8.07 W 未涵盖所有接口组合，也不能替代已公布的供电要求。

#### 低功耗状态 {#hardware-development-power-and-thermal--low-power-states}

2026 年 12 月 10 日，测试人员使用 V1.1.3 候选发行镜像，读取了一块 Mo62A 在空闲和挂起至空闲（suspend-to-idle）状态下的供电功率。MCU R5F 运行 V1.1.3 默认的 MCU 控制台固件。据操作人员说明，接线与上文负载测量时相同，但内核在此次读数期间未检测到 CSI 摄像头。每次均通过 `rtcwake` 进入休眠，由外置 RTC 闹钟唤醒，并在休眠期间读取功率表。电压和电流取自仪表显示值，功率按电压 × 电流计算。

| 状态 | 电压（V） | 电流（A） | 功率（W，V × I） |
| --- | --- | --- | --- |
| 空闲，无工作负载 | 5.1 | 0.7 | 约 3.6 |
| 挂起至空闲（`rtcwake -m freeze`） | 5.115 | 0.349 | 1.785 |

空闲状态只读取一次，挂起至空闲状态读取了三次，三次结果相同。从 V1.1.3 起，`rtcwake -m mem` 也会选择挂起至空闲模式。

- 空闲读数保留两位有效数字（电流读至 0.1 A）。该读数低于上文的 P0（V1.1.0 使用 performance 调频策略时为 4.28 W）。两次使用的镜像和设置不同，不能直接比较。
- 在这些候选发行镜像上还读取了深度休眠（Deep Sleep）状态的数值，分别为 5.126 V、0.055 A、0.282 W。由于深度休眠后摄像头和 AI 流水线无法正常工作，正式发行镜像不提供该模式，详见 [为什么不提供深度睡眠](#system-configuration-sleep-and-wake--why-not-deep-sleep)。
- 未测量进入或退出休眠时的功率，也未测量完整休眠与唤醒周期的平均功率。

开发板的休眠方法及唤醒后的变化见 [休眠、唤醒与看门狗](#system-configuration-sleep-and-wake)。

#### 散热与风扇连接器 {#hardware-development-power-and-thermal--cooling-and-the-fan-connector}

根据负载和机箱选择合适的散热方式。保持风道畅通，并用最终工作负载检查运行情况。单次温度采样不足以证明持续散热性能。

原理图将 5 V PWM 风扇连接器标为 J1，型号为 SH1.0-4p。引脚 1 为 5 V，引脚 2 为 PWM，引脚 3 为 GND，引脚 4 为转速反馈。旧版 README 将此连接器称为 J6，请根据原理图核对实物连接器和线缆。

在 [连接器位置图](#hardware-development-hardware-interfaces--connector-map) 中找到 J1，选择线缆前请参阅 [第 17 页的原始风扇电路](#hardware-development-schematics--connector-circuits-sheet-17)。

请勿通过直接写入 PWM 的 sysfs 原始值来试验散热效果。风扇使用位于 `23010000.pwm` 的 EHRPWM1，排针引脚 36 也有 EHRPWM1 复用功能。启用其他覆盖层后，控制器序号可能改变。[排针 PWM 测试](#application-development-gpio-and-peripherals) 使用位于 `23000000.pwm` 的 EHRPWM0，与风扇控制器不同。

#### 读取温度与风扇状态 {#hardware-development-power-and-thermal--read-temperature-and-fan-state}

以下命令仅读取已有属性。每次都应重新查找设备名称，`hwmon3` 或 `pwmchip0` 可能发生变化。

```bash
for zone in /sys/class/thermal/thermal_zone*; do
  printf '%s: ' "${zone##*/}"
  tr '\n' ' ' < "$zone/type"
  cat "$zone/temp"
done

for sensor in /sys/class/hwmon/hwmon*; do
  [ -r "$sensor/fan1_input" ] || continue
  printf '%s: ' "${sensor##*/}"
  cat "$sensor/name"
  for attribute in fan1_input pwm1; do
    [ -r "$sensor/$attribute" ] || continue
    printf '  %s=' "$attribute"
    cat "$sensor/$attribute"
  done
done

for controller in /sys/class/pwm/pwmchip*; do
  printf '%s: ' "${controller##*/}"
  readlink -f "$controller/device"
done
```

[![Mo62A 实机只读检查。三个传感器读数约为 52 至 53 °C，pwmfan 转速为 9990 RPM，原始 PWM 值为 109，风扇控制器位于 23010000.pwm，桌面处于活动状态](images/mo62a-manual-cbc3f032da7fdd97.png)](https://developer.inhand.com/docs/img/hardware-development/mo62a-thermal.png)

本次采集的三个温度读数分别为 51709、52371 和 53250 毫摄氏度，`fan1_input` 为 9990 RPM，`pwm1` 为 109。这是早于 P0 至 P5 的一次独立只读采集。单次观测不能作为热性能鉴定、风扇校准或功率读数。`pwm1` 为原始控制值，单位并非 RPM 或摄氏度。

为便于重复评估，请记录镜像版本、环境温度、机箱、散热器与风扇、工作负载、持续时间、CPU 频率及所有温区的读数。[AI 基准测试页面](#application-development-ai-benchmarks) 记录了运行开始和结束时的温度，未对长时间热稳定性作出结论。

### 机械结构 {#hardware-development-mechanical}

请根据2D图纸确定尺寸，使用 STEP 装配模型检查元件和连接器的间隙。设计机箱前，请逐一确认文件与实际 PCB 和装配版本相符。

<a id="hardware-development-mechanical--download-the-assembly-step-model"></a>

#### 下载资源 {#hardware-development-mechanical--downloads}

| 文档 | 版本号 | 下载 |
| --- | --- | --- |
| 机械图（2D） | V1.0 | [PDF](https://developer.inhand.com/docs/downloads/hardware/mo62a/Mo62A_mechanical_drawing_V1.0-20260409.pdf) |
| 机械图（DXF） | V1.1 | [DXF (ZIP)](https://developer.inhand.com/docs/downloads/hardware/mo62a/Mo62A_2d_dxf_V1.1-20260504.zip) |
| 3D模型（STEP） | V1.1 | [STEP (ZIP)](https://developer.inhand.com/docs/downloads/hardware/mo62a/Mo62A_3d_model_V1.1-20261030.stp.zip) |
| 元件布局 | V1.1 | [PDF](https://developer.inhand.com/docs/downloads/hardware/mo62a/Mo62A_component_placement_V1.1-20260504.pdf) |
| 规格书 | V1.5 | [PDF](https://developer.inhand.com/docs/downloads/hardware/mo62a/Mo62A_datasheet_V1.5-20261026.pdf) |

请对照 [SHA-256 校验值](https://developer.inhand.com/docs/downloads/hardware/mo62a/SHA256SUMS.txt) 校验下载的文件。

DXF ZIP 压缩包包含以毫米为单位的 PCB 顶层和底层布局图（DXF R12），涵盖外形、焊盘、丝印、元件位号和钻孔。STEP ZIP 压缩包大小为 24.1 MiB，解压后得到大小为 158.1 MiB 的 `Mo_62A_P_MB_V11.stp`。

<a id="hardware-development-mechanical--published-dimensions"></a>

#### 尺寸与安装 {#hardware-development-mechanical--dimensions-and-mounting}

英文版 [Mo62A 规格书 V1.5](https://developer.inhand.com/docs/downloads/hardware/mo62a/Mo62A_datasheet_V1.5-20261026.pdf) 第 3 页列出标称尺寸，第 5 页列出质量。下列数值来自参考资料，未经 STEP 模型或实物样品测量。

!!! warning "仅供参考，不得用作生产图纸"
    原始资料明确说明，所有尺寸均为近似值，仅供参考，不得用于制造。尺寸可能随时变更，恕不另行通知。本页不能替代受版本控制且标有公差的机械图纸。

| 物品 | 数值 | 来源与用途 |
| --- | --- | --- |
| 板卡外形 | 85 × 56 mm | 仅供初步空间规划 |
| 质量 | 47 g | 产品规格值，配件另计 |
| 安装孔中心距 | 随附2D机械图标注为 58 × 49 mm | 请对照实际版本和带公差的图纸确认 |
| 孔径 | 随附2D机械图标注为 2.5 mm | 请勿据此推断认可的螺钉规格或拧紧扭矩 |
| 连接器位置及部分尺寸 | 第 3 页的正视图、侧视图及接口参考图 | 未完整规定高度和禁布空间，请对照版本匹配的机械资料确认 |

#### 装配模型与预览 {#hardware-development-mechanical--assembly-model-and-previews}

V1.1 装配模型于 2026 年 10 月 30 日提供，文件名为 `Mo_62A_P_MB_V11.stp`。STEP 文件头记录的 Creo 导出日期为 2026 年 10 月 30 日，同时保留了内部标识 `0_MO_62A_MB_PCBA_V1_ASM`。发布版本按所提供的 V1.1 模型确定，不采用该内部名称。STEP 文件按原内容打包，未做修改。

!!! warning "根据模型开展设计前，请先确认装配版本"
    可下载的模型仅用于参考标称装配关系，不能用作带公差的制造图纸。它无法证明机箱适配、紧固规格、禁布空间或投产已获认可。请与映翰通确认板卡版本和实际装配的元件，并在机箱开模前检查实物样品。不能假定模型的 `V1` 标识与原理图文件名代表相同版本。

    所提供的 V1.1 文件已成功导入 OpenCascade，并通过整模拓扑有效性检查。下载文件保留原始几何形状，未做自动修复。编辑或进行布尔运算前，请先在自己的 CAD 软件中检查导入结果。软件检查无法验证实物间隙或机箱适配性。

<a id="hardware-development-mechanical--1-download-and-check-the-files"></a>

##### 校验并打开模型 {#hardware-development-mechanical--verify-and-open-the-model}

将 ZIP 压缩包和 `SHA256SUMS.txt` 保存到新目录，然后在 Linux 工作站上运行以下命令。

```bash
unzip Mo62A_3d_model_V1.1-20261030.stp.zip
sha256sum -c SHA256SUMS.txt --ignore-missing
```

ZIP 压缩包和解压后的 STEP 文件均须显示 `OK`。在 Windows 上，请使用 `Get-FileHash -Algorithm SHA256`，并将每个结果与下载的校验和文件逐项比对。请将校验和保存在机箱设计项目中，以便准确识别引用的文件。

<a id="hardware-development-mechanical--2-import-and-inspect-the-assembly"></a>

##### CAD 预览 {#hardware-development-mechanical--cad-previews}

用支持 STEP 的 CAD 软件打开解压后的 `.stp` 文件，确认单位为毫米。以下视图使用 OpenCascade 成功导入文件后生成。它们是原始几何模型的投影视图，并非照片或根据产品图片重建的图纸。

[![直接根据所提供的 Mo62A 装配 STEP 模型渲染的等轴测投影，展示板卡、排针及连接器本体](images/mo62a-manual-c742c7454a50b3c8.png)](https://developer.inhand.com/docs/img/hardware-development/mo62a-step-isometric.png)

[![同一 Mo62A 装配 STEP 模型的俯视投影，用于参考元件标称位置，不含制造公差](images/mo62a-manual-b1dc43f298c37254.png)](https://developer.inhand.com/docs/img/hardware-development/mo62a-step-top.png)

在文件的坐标系中，完整装配体的轴对齐包围盒约为 **89.28 × 58.00 × 21.66 mm**（X × Y × Z）。该范围包含模型中突出板外的元件和连接器，与 85 × 56 mm 的 PCB 外形尺寸不同，也不代表推荐的机箱内部尺寸或板卡实测结果。请另行为对接插头、线缆弯曲、安装公差及产品所配附件预留空间。

#### 机箱与线缆间隙 {#hardware-development-mechanical--enclosure-and-cable-clearance}

使用 [接口位置图](#hardware-development-hardware-interfaces--connector-map) 识别连接器，通过上文 STEP 视图查看元件标称位置。板卡外形尺寸相近，并不能保证适用于另一块 85 × 56 mm 板卡的机箱也适用。请对实际出货的板卡版本及配件逐项检查以下内容。

- micro HDMI、堆叠式 USB 和以太网插头本体，以及线缆弯曲和应力释放所需的空间。
- USB-C 电源插头、microSD 卡插拔和操作控制器件所需的空间。
- 摄像头 FPC 排线插入口、锁扣操作空间、弯曲空间和正确的触点朝向。
- 排针和 HAT 的高度、底部间隙及与导电部件的安全距离。
- 散热器、风扇、风道、天线和射频线缆所需的空间。
- 安装点、绝缘垫柱以及外接线缆产生的机械负载。

连接器识别方法见 [硬件接口](#hardware-development-hardware-interfaces)，散热注意事项见 [功耗与散热](#hardware-development-power-and-thermal)。

<a id="hardware-development-mechanical--production-drawings-and-validation-limits"></a>

#### 集成限制 {#hardware-development-mechanical--integration-limits}

上文提供 STEP、2D PDF 和 DXF 文件下载。尚未核实带公差的生产图纸。本页未进行机箱适配或安装负载测试。即使提供模型，原规格书对尺寸图仅供参考的限制仍然适用。

机箱开模前，请索取与实际 PCB 和装配版本匹配的机械资料，包括连接器外廓、禁布区域、安装公差和认可的紧固件。申请时请提供板卡丝印和订购的 SKU，仅凭原理图文件名不足以识别版本。详见 [硬件版本](#hardware-development-hardware-revisions)。

#### 相关资源 {#hardware-development-mechanical--related-resources}

- [硬件接口](#hardware-development-hardware-interfaces) 介绍连接器与线缆的识别方法。
- [功耗与散热](#hardware-development-power-and-thermal) 介绍供电与散热要求。
- [硬件版本](#hardware-development-hardware-revisions) 介绍 PCB、装配及文件标识。
- [资源下载](#resource-download) 提供全部硬件文件和校验和。

### 原理图 {#hardware-development-schematics}

本页介绍各硬件模块的连接方式以及相应电路所在的图页。说明依据下方的 V1.1 原理图，不提供实际装配的完整物料清单（BOM）或已测试功能清单。实物接线见 [硬件接口](#hardware-development-hardware-interfaces)，实测表现请查阅相关应用指南。

<a id="hardware-development-schematics--download-the-published-files"></a>

#### 下载资源 {#hardware-development-schematics--downloads}

| 文档 | 版本号 | 下载 |
| --- | --- | --- |
| 原理图 | V1.1 | [PDF](https://developer.inhand.com/docs/downloads/hardware/mo62a/Mo62A_schematic_V1.1-20260504.pdf) |
| 元件布局 | V1.1 | [PDF](https://developer.inhand.com/docs/downloads/hardware/mo62a/Mo62A_component_placement_V1.1-20260504.pdf) |

请对照 [SHA-256 校验值](https://developer.inhand.com/docs/downloads/hardware/mo62a/SHA256SUMS.txt) 校验下载的文件。

<a id="hardware-development-schematics--find-a-module-in-the-schematic"></a>

#### 图页索引 {#hardware-development-schematics--sheet-index}

下列图页编号采用原理图标题栏中印刷的编号。在 V1.1 PDF 中，阅读器显示的第 7、8 页分别对应原理图图页 8、7。查找电路时，请结合图页标题和 PDF 页码定位。

| 模块 | 原理图图页 | 重点查看内容 |
| --- | --- | --- |
| 电源输入与上电时序 | 2, 4–7 | USB-C 输入、受控电源轨、PMIC 输出及 SoC 供电 |
| 处理器、时钟、复位和启动 | 9–14 | SoC 复用焊盘、复位链、启动配置电阻和时钟连接 |
| LPDDR4 与 microSD | 8, 14–15 | DDR 数据与供电、MMC1 数据总线、卡检测及卡电源切换 |
| I²C 控制与 EEPROM | 3, 13, 17 | 控制总线、地址、上拉及写保护 |
| Wi-Fi 与蓝牙 | 14, 16 | SDIO、UART、模块使能及天线 |
| 以太网与 PoE 抽头 | 9, 18 | RGMII、PHY 控制、RJ45 网络变压器及 J5 |
| USB | 4, 19 | USB0 接 Type-C，USB1 接集线器，四个下行端口及 VBUS 开关 |
| CSI 摄像头 | 20 | 四对数据信号、一对时钟信号、I²C 和摄像头控制 |
| 显示与模拟音频 | 9–10, 21–22 | 并行显示总线、HDMI 桥接芯片、McASP 信号通路和音频编解码器 |
| 扩展、散热、RTC 与调试 | 17 | J6、风扇 PWM 和转速反馈、备用电池及控制台缓冲器 |

#### 电路参考 {#hardware-development-schematics--circuit-reference}

##### 预览与连接器位号 {#hardware-development-schematics--preview-and-connector-references}

下方英文参考图根据 V1.1 PDF 的图页 1 重绘，将中文标注译成英文并保留原有连接关系。该图不能替代原始原理图或实际装配的元件清单。

[![根据文件名标为 V1.1 的 Mo62A 原理图图页 1 重绘的英文参考图，电路设计请使用原始 PDF](images/mo62a-manual-09306d0d6a50f450.svg)](https://developer.inhand.com/docs/img/hardware-development/mo62a-block-v11-en.svg)

原图中的 `RJ45+PoE` 标注指图页 18 的 PoE 排针 J5，用于将 RJ45 变压器抽头连接到外部 PoE 受电设备（PD）或转换器。板卡本身没有 PoE 供电电路。

不同图页的标注可能不一致。例如，框图将 EEPROM 标为 `M24M02E`，而 V1.1 文件图页 17 将其标为 `BL24C02F`。此处保留原始差异，未对未经核实的实际装配器件作出判断。元件选型时请索取与版本对应的物料清单（BOM）。

###### 连接器电路（图页 17） {#hardware-development-schematics--connector-circuits-sheet-17}

图页 17 包含扩展、风扇、调试和 RTC 电路。

[![V1.1 PDF 中未经修改的图页 17，标有 J6 扩展接口、J1 风扇接口、J4 调试接口和 J2 电池接口](images/mo62a-manual-54e448a603d87467.png)](https://developer.inhand.com/docs/img/hardware-development/mo62a-connectors-v11.png)

详细检查时请使用原始 PDF，预览图不能作为可编辑的设计源文件。引脚映射和旧版 README 中冲突的连接器位号见 [硬件接口](#hardware-development-hardware-interfaces)。

##### 电源输入与上电时序 {#hardware-development-schematics--power-input-and-sequencing}

USB-C 的 5 V 输入为板载配电电路供电。图页 2 给出电源轨概览，图页 4 至 7 包含输入、稳压器及负载开关、TPS6593 PMIC 和 SoC 供电电路。该设计将系统 3.3 V 电源轨与受开关控制的扩展电源分开，由 PMIC 为内核、DDR 和 I/O 电源域供电。

修改集成设计时，应从负载经开关或稳压器回溯至输入端，不能把每个连接器都当作独立电源。电源框图中的电流标注仅供设计参考，不代表板卡实测功耗，也不能替代已公布的 5 V / 5 A 额定输入要求。外接负载上限还取决于实际装配的保护器件、电源及线缆。本指南未验证任何新增供电路径。

S1 连接到 PMIC 的电源键或使能输入。PMIC 和 SoC 的复位网络与软件对按键动作的处理是不同环节。额定参数与传感器只读查询见 [功耗与散热](#hardware-development-power-and-thermal)，尚未验证的按键和指示灯行为见 [控制器件](#hardware-development-hardware-interfaces--controls-and-board-identification)。

##### 处理器、时钟、复位和启动 {#hardware-development-schematics--processor-clocks-reset-and-boot}

AM62A 处理器包含运行 Linux 的应用核心、MCU 和设备管理器的 R5F 核心，以及带矩阵乘法加速器（MMA）的 C7x DSP。它们均为 SoC 内部模块，并非独立的板载连接器。图页 9 至 14 显示外部焊盘分组及其布线。原理图中的焊盘名称可能只描述某一种复用功能，Linux 实际使用的功能由当前生效的设备树决定。

图页 11 记录了通过电阻选择的启动配置。图页 12 至 13 包含时钟和复位相关连接，图页 14 汇总了 MMC 接口。请沿 `RESETSTATz` 等跨页网络标号及各外设专用的复位网络追踪，区分共用复位源与由 GPIO 控制的设备复位。请勿通过短接测试点或更改配置电阻来选择软件功能。

本文档所述的板卡从 microSD 启动。芯片支持的启动模式清单或一组未接线的 MMC0 焊盘不能证明板上已装配或已验证其他启动设备。支持的镜像操作流程见 [存储与启动](#system-configuration-storage-and-boot)，处理器归属见 [实时核](#real-time-cores-overview)。

##### LPDDR4 与 microSD {#hardware-development-schematics--lpddr4-and-microsd}

图页 8 包含 32 位 LPDDR4 接口、地址和控制信号以及去耦电路。实际内存器件和引导程序的 DDR 配置必须与所购装配版本匹配。2 GB 和 4 GB 这两种产品选项无法说明某块具体板卡装配了哪种器件，本节不据此推断默认容量。

图页 14 至 15 将 MMC1 连接到 microSD 连接器，包括卡检测、信号保护以及受控的存储卡和 I/O 供电。MMC2 由无线模块使用，并非另一个可移动存储卡槽。旧原理图中的可选 eMMC 模块不能证明板上已安装 eMMC 器件。

请分别记录内存容量、引导程序训练数据和硬件版本。`free -h` 显示扣除预留空间后 Linux 可用的内存，无法据此确定 DRAM 料号或 PCB 版本。选择依赖硬件版本的文件前请参阅 [硬件版本](#hardware-development-hardware-revisions)。

##### I²C 控制与 EEPROM {#hardware-development-schematics--ic-control-and-eeprom}

V1.1 原理图图页 3 的 I²C 拓扑图及详细电路显示了下列连接。表中使用 SoC 总线名称，不能保证其与 Linux 的 `/dev/i2c-N` 编号相同，也不能证明每个设备都已被探测到。

| SoC 总线 | V1.1 图纸中的连接 | 集成注意事项 |
| --- | --- | --- |
| `SoC_I2C0` | TPS6593 PMIC、PCF85263 RTC 和 BL24C02 EEPROM | 请勿将配置 PMIC 或写入 EEPROM 作为常规的设备探测操作 |
| `SoC_I2C1` | TLV320AIC3106 音频编解码器和 SiI9022A HDMI 桥接芯片 | 板载设备共用的控制总线 |
| `SoC_I2C2` | CSI 摄像头及 J6 引脚 27/28 | 文档所述引脚配置中为摄像头保留的总线 |
| `WKUP_I2C0` | J6 引脚 3/5 | 需要相应的外设覆盖层，请使用兼容 3.3 V 电平的硬件 |

图页 17 将 EEPROM 标为 `BL24C02F`，7 位地址为 `0x50`，并显示了写保护连接。图页 1 则将其标为 `M24M02E`，旧版 SDK 的 README 又将 EEPROM 列在 `SoC_I2C1` 上，与 V1.1 的图页 3 和 17 不符。请勿根据这些旧说明自动选择总线或判断实际装配的器件。添加驱动前，请索取与硬件版本相符的原理图和物料清单（BOM），并检查生效的设备树。本指南未确认 EEPROM 的数据格式，也未确认其中存储的 PCB 版本值。

##### Wi-Fi 与蓝牙 {#hardware-development-schematics--wi-fi-and-bluetooth}

图页 16 显示了 `FG6221ASRC-0L` 无线模块。Wi-Fi 数据通过图页 14 中的 MMC2/SDIO 连接传输，蓝牙使用带流控信号的 UART6。设计中还包含独立的使能和中断网络以及模块供电电路，因此仅接好天线不足以完成软件调试。

CON1 提供 Wi-Fi 和 BLE 共用的天线接口。加装机箱时，请考虑天线类型、安装位置和射频（RF）净空。文档中的配置方法见 [网络](#mo-os-network--shared-wi-fi-and-ble-antenna)。仅凭模块料号无法证明最终产品已获得无线电核准。认证和法规信息将在具备发布条件后公布于 [合规](#compliance)。

##### 以太网与 PoE 抽头 {#hardware-development-schematics--ethernet-and-poe-taps}

图页 9 的 SoC RGMII1 接口连接到图页 18 的 DP83867 PHY。同一图页还包含管理与控制、复位和时钟连接、RJ45 网络变压器以及引至 J5 的以太网变压器抽头。

J5 未接成稳压 5 V 输出或 GPIO。使用以太网供电时，需要外接匹配的受电设备电路和 DC/DC 转换电路，并将符合要求的输出接至板上电源轨。框图中的 `RJ45+PoE` 标注未说明支持的 IEEE 等级、HAT 型号或实际供电功率。选择扩展板前请参阅 [J5 集成注意事项](#hardware-development-hardware-interfaces--other-connectors)。

##### USB 集线器与 Type-C 连接 {#hardware-development-schematics--usb-hub-and-type-c-connection}

图页 19 将 SoC 的 USB1 连接到 USB2514 集线器，由该集线器提供四个 USB 2.0 Type-A 数据端口。四个端口共用一条 USB 2.0 上行链路，没有各自独立的主机控制器链路。该页还显示了下行 VBUS 开关和过流检测连接，因此应分别规划设备供电和数据带宽。

图页 19 和图页 4 显示 USB0 接至 Type-C 连接器。仅凭这一电路连接无法确认设备模式（Gadget）或恢复流程已经过测试，也无法确认支持 USB Power Delivery 电压协商。文档规定的输入电压为 5 V，请勿根据 Type-C 连接器的外形推断支持更高的输入电压。

##### CSI 摄像头信号通路 {#hardware-development-schematics--csi-camera-path}

图页 20 将 CSI0 引至 22 针、间距 0.5 mm 的 JP1 FPC 连接器，包含四对差分数据信号、一对差分时钟信号、I²C 控制通路以及摄像头控制和电源连接。接收器具备四条数据通道，并不意味着每种传感器都会使用四条通道，也不意味着所有 22 针排线的接线方式都相同。

传感器兼容性还取决于驱动、设备树、所支持的模式及 ISP 配置。已验证的指南使用 IMX219，详见 [摄像头与视频](#application-development-camera-and-video)。不能仅按间距和针数选择线缆，上电前请核对 FPC 引脚定义和触点朝向。

##### 显示与模拟音频 {#hardware-development-schematics--display-and-analogue-audio}

图页 22 将 SoC 的并行显示输出接至 SiI9022A RGB 转 HDMI 发送器，再接至 micro HDMI 接口。其控制和复位通路以及 McASP0 音频连接均独立于像素数据总线。原理图说明了信号路径，实际支持的显示模式取决于驱动和连接的显示器。

图页 21 使用 TLV320AIC3106 编解码器连接板载模拟音频插孔，数字音频通过 McASP1 传输，由 `SoC_I2C1` 控制。这一路与 McASP0 上的 HDMI 音频及 McASP2 上可选的排针音频 HAT 相互独立。请通过 [显示与音频](#mo-os-display-and-audio) 选择正确的 Linux 输出，不能将三条通路视为同一声卡设备。

##### 扩展、散热、RTC 与调试 {#hardware-development-schematics--expansion-cooling-rtc-and-debug}

[图页 17 预览](#hardware-development-schematics--connector-circuits-sheet-17) 汇集了以下几组相互独立的电路。

| 电路 | 信号路径 | 集成注意事项 |
| --- | --- | --- |
| J6 扩展接口 | 复用为 GPIO 或外设信号的 SoC 焊盘，另有电源和地线 | 请使用物理引脚编号，并在 [硬件接口](#hardware-development-hardware-interfaces--expansion-header) 中核对覆盖层和引脚冲突 |
| J1 风扇接口 | 通过风扇接口由 EHRPWM1 控制，转速反馈信号送至定时器输入端 | 与 J6 引脚 33 上实测的 EHRPWM0 输出不同。J6 引脚 36 共用 EHRPWM1 控制器 |
| RTC 与 J2 电池接口 | PCF85263 RTC、晶体及备用电源 | 电池极性、类型和断电走时保持能力需单独验证。Linux 可能报告兼容驱动名称 `pcf85363` |
| J4 调试接口 | SoC 的 UART0 经缓冲后接至 3.3 V 控制台 RX/TX，另接地线 | 该接口不兼容 RS-232，也未声明具备电气隔离。文档中的控制台为 `ttyS2`，与排针上的 UART5 相互独立 |

旧版 README 中部分连接器名称和风扇信号分配与原理图不一致。请结合已核查的图页 17 位号、引脚表和实际生效的设备树映射，并在对应版本的实物板上验证所有改动。原理图中绘出了网络不代表已完成电气测试。

<a id="hardware-development-schematics--repository-and-download-checks"></a>

#### 校验下载文件 {#hardware-development-schematics--verify-downloads}

mo-docs 仓库通过 Git LFS 将硬件下载文件保存在 `hardware/products/mo62a/files/` 下。请在克隆仓库前安装 Git LFS，或在克隆后运行 `git lfs pull`，再检查文件。

```bash
cd hardware/products/mo62a/files
sha256sum -c SHA256SUMS.txt --ignore-missing
```

以 `version https://git-lfs.github.com/spec/v1` 开头的短文本文件是 LFS 指针，不能当作 PDF 使用。请运行 `git lfs pull` 或从网站下载文件。

<a id="hardware-development-schematics--revision-caveat"></a>

#### 来源与版本说明 {#hardware-development-schematics--source-and-revision-notes}

该文件首页标题栏标为 `V1.1`，日期是 2026 年 10 月 27 日，而文件名中的日期是 2026 年 5 月 4 日。请比对标题栏与实物板上的标记。哪些信息可以确认、哪些信息无法确认，详见 [硬件版本](#hardware-development-hardware-revisions)。

### 硬件版本 {#hardware-development-hardware-revisions}

<a id="hardware-development-hardware-revisions--identify-the-board-not-just-the-software"></a>

#### 板卡标识 {#hardware-development-hardware-revisions--board-identification}

请根据实物板上的标记以及订购和装配记录识别硬件，再确认适用的原理图和机械资料。仅凭原理图文件名、Linux 型号字符串或连接器外观，无法确定硬件版本。

##### 1. 查看实物标记 {#hardware-development-hardware-revisions--1-read-the-physical-markings}

接触开发板前，请断开所有电源。按 [连接器位置图](#hardware-development-hardware-interfaces--connector-map) 所示方向放置开发板，元件面朝上，J6 位于上边缘，USB 和以太网端口位于右侧。参考板的型号和版本丝印位于 J6 下方。

请完整抄录标记，包括标点和相邻日期。标准产品图片中显示 `Mo_62A_P_MB_V1.0` 和 `2026-02-04`，它们仅是该图片中的示例，不能代表所有出货板卡的标识，也不能视为已核实的生产日期。请检查实物板正反两面是否有其他装配或序列号标签，切勿拆卸元件或撕下标签。

##### 2. 分别记录各类标识 {#hardware-development-hardware-revisions--2-keep-the-identifiers-separate}

| 标识 | 获取位置 | 可确认的信息 |
| --- | --- | --- |
| PCB 型号与版本标记 | 实物板丝印 | PCB 上印刷的标识，无法据此取得完整的实装元件清单 |
| 日期或其他相邻标记 | 从实物板上原样抄录 | 可追溯的标记。如无文档说明，需另行确认其含义 |
| 装配或物料清单（BOM）版本及序列号或批次号 | 装配标签或供应商记录（如有） | 与供应商记录匹配后可确认装配配置 |
| 订购的 SKU 和内存选项 | 订单确认信息或随附的产品标签 | 所购配置。2 GB 和 4 GB 表示内存容量，不能用作 PCB 版本号 |
| 原理图文件名和 SHA-256 校验值 | 下载的 PDF 和 [已公布的校验和](#hardware-development-schematics--downloads) | 可准确识别已查阅的设计文档，无法证明其与实际装配相符 |
| 固件与 Linux 版本 | 镜像发行版本、`/etc/os-release` 和 `uname -r` | 软件配置，无法据此确认实物硬件身份 |

`free -h` 显示扣除预留空间后 Linux 可用的内存。设备树型号由软件提供，一个 RTC 驱动名称可能对应多种兼容器件。上述信息均不能单独确定 PCB 或实际装配的物料清单（BOM）。

##### 3. 匹配设计文件 {#hardware-development-hardware-revisions--3-match-the-design-files}

将以下标识与所下载的 PDF 逐项比对。如果文件名、标题栏或板卡标记之间存在差异，请保留原始标识，并向映翰通索取匹配的原理图、物料清单（BOM）及相关工程变更通知。请勿自行重命名版本，也不要假定文件名看起来更新的文件一定适用于手中的板卡。

<a id="hardware-development-hardware-revisions--published-schematic-identifiers"></a>

#### 已发布的文档 {#hardware-development-hardware-revisions--published-documents}

| 文档 | 版本及文件名日期 | 说明 |
| --- | --- | --- |
| 规格书 | V1.5 / 2026-10-26 | 产品文档版本 |
| 机械图（2D） | V1.0 / 2026-04-09 | 文件标识，需确认与 PCB 及装配版本相符 |
| 3D模型（STEP） | V1.1，提供日期为 2026-10-30 | 更新后的装配模型，需确认与实物 PCB 及装配版本相符 |
| 原理图 | V1.1 / 2026-05-04 | 文件标识，需确认与 PCB 及装配版本相符 |
| 元件布局 | V1.1 / 2026-05-04 | 文件标识，需确认与 PCB 及装配版本相符 |
| 机械图（DXF） | V1.1 / 2026-05-04 | 文件标识，需确认与 PCB 及装配版本相符 |
| 40 针排针引脚定义 | V1.1 / 2026-10-28 | 引脚定义文档版本，请核对其注明的来源 |

##### 原理图标题栏差异 {#hardware-development-hardware-revisions--schematic-title-block-discrepancy}

[原理图](#hardware-development-schematics) 目前仅发布一份原理图，并列出文件大小和 SHA-256 校验值。早期原理图文件已撤下。为方便核对，以下直接抄录首页标题栏字段，无需从裁切后的截图中辨读。

| 文件 | 首页标题栏 | 说明 |
| --- | --- | --- |
| `Mo62A_schematic_V1.1-20260504.pdf` | V1.1，2026 年 10 月 27 日 | 标题栏日期与文件名日期（2026 年 5 月 4 日）不同。请使用文件名和校验值识别文件 |

该信息仅用于识别文档，不能作为已核准的板卡版本对照表或发布时序表。[模块说明与电路参考](#hardware-development-schematics--sheet-index) 用于解读图纸，其中的标注不能直接作为实际装配的物料清单（BOM）。

##### 能否通过软件读取硬件版本？ {#hardware-development-hardware-revisions--can-software-read-the-hardware-revision}

V1.1 原理图图页 9 包含 `HW_REV0`、`HW_REV1` 和 `HW_REV2` 配置网络。本次核查的公开资料未提供经过验证的映射关系，无法根据这些信号的值确定完整的 PCB 和装配版本。仅凭存在这些网络，不足以发布可靠的版本解码命令。

同样，EEPROM 电路无法说明身份记录格式，也不能保证已写入版本信息。请勿为识别板卡而探测文档未说明的配置引脚、修改引脚复用设置或写入 EEPROM。除非已提供与版本对应的识别流程，否则请依据上文的实物标记和供应商记录。

<a id="hardware-development-hardware-revisions--what-is-not-established"></a>

#### 变更历史与限制 {#hardware-development-hardware-revisions--change-history-and-limitations}

本次查阅的公开资料中未找到权威的工程变更通知、装配或物料清单（BOM）变更表，以及版本与序列号的对应关系。因此，无法确认已发布的原理图与每块出货板卡均相符，也无法确认所有版本的配件和镜像均可互换。

V1.1 PDF 的部分图页包含局部变更标注，不足以构成完整的发布历史。连接器位号也与旧版 SDK 的 README 存在冲突。原理图将扩展排针标为 J6，将风扇接口标为 J1。请参阅 [硬件接口](#hardware-development-hardware-interfaces)，并核对实物连接器和引脚 1。

<a id="hardware-development-hardware-revisions--record-a-board-for-integration-or-support"></a>

#### 技术支持记录 {#hardware-development-hardware-revisions--support-record}

咨询与特定版本相关的问题时，请附上实物 PCB 标记和相关装配标签的清晰照片。使用以下模板，无法获得的信息请保留为 `not recorded`，不要猜测。请通过适当的支持渠道提供序列号或批次号，避免将其放在公开的问题截图中。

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

<a id="hardware-development-hardware-revisions--before-a-revision-dependent-change"></a>

#### 集成检查清单 {#hardware-development-hardware-revisions--integration-checklist}

1. 记录板卡实物及装配标识。
2. 保存实际使用的原理图文件及其校验值，不能只记录会随分支更新而变化的网址（URL）。
3. 请映翰通确认匹配的原理图和物料清单（BOM）、工程变更及任何必要的软件或配件限制。
4. 在目标硬件版本上重新验证受影响的接口、供电或机械适配性。

制造机箱前还需取得带公差的机械资料。已公开的 [尺寸与 STEP 参考资料](#hardware-development-mechanical) 明确禁止用于生产。成功导入 CAD 软件无法证明模型与每种装配配置都相符。

## Mo 62A 合规信息 {#compliance}

Mo 62A 的认证和法规信息。

- [认证](#compliance-certifications)
- [声明与测试报告](#compliance-declarations)
- [集成注意事项](#compliance-integration-notes)
- [法规与安全信息](#compliance-regulatory-and-safety)

### 认证 {#compliance-certifications}

Mo 62A 的以下认证工作正在进行中。进行中的项目尚未取得证书或核准编号。相关文档可用后，本页将提供下载链接。

| 认证项目 | 状态 | 文档 |
| --- | --- | --- |
| CE (EU) | 进行中 | 待提供 |
| FCC (US) | 进行中 | 待提供 |
| IC（加拿大，ISED） | 进行中 | 待提供 |
| EN 18031（欧盟（EU）RED 网络安全要求） | 进行中 | 待提供 |
| RoHS | 进行中 | 待提供 |

两款开发板的情况见 [系列产品认证概览](https://developer.inhand.com/hardware/#certifications)。如需产品或目标市场要求的认证文件，请联系 [映翰通](https://developer.inhand.com/contact/)。

### 声明与测试报告 {#compliance-declarations}

#### 当前可获取的资料 {#compliance-declarations--what-is-available-now}

本站目前尚未发布 Mo 62A 的声明或测试报告。未在本站发布的文件暂不提供下载。

对于尚未发布的材料，本页不列出证书、认证结果或签发日期。

#### 索取文档 {#compliance-declarations--requesting-documents}

如果项目需要声明或测试报告，请 [联系映翰通](https://developer.inhand.com/contact/)，并说明所需文档和适用市场。

### 集成注意事项 {#compliance-integration-notes}

将 Mo 62A 集成到完整产品中后，合规范围会发生变化。本页介绍适用于板卡的要求及集成商应承担的责任。

#### 板卡适用范围 {#compliance-integration-notes--scope-of-the-board}

Mo 62A 以单板计算机形式供客户集成到设备中。针对板卡出具的声明或测试结果仅适用于交付时的板卡形态，不会自动涵盖最终产品。

#### 集成商的责任 {#compliance-integration-notes--integrator-responsibilities}

作为集成商，您须负责以下事项。

- 确定最终产品在各个目标市场适用的法规和标准。
- 评估整机的电磁兼容性（EMC）和安全性，范围包括机箱、布线、电源和所连接的外设。
- 为最终产品编制并维护自己的产品文档、记录和声明。

#### 问题咨询 {#compliance-integration-notes--questions}

如有具体集成问题，请 [联系映翰通](https://developer.inhand.com/contact/)，并说明您的产品及目标市场。

### 法规与安全信息 {#compliance-regulatory-and-safety}

本页列出 Mo 62A 的安全与法规要求。请在给开发板上电或连接任何设备前阅读。

#### 供电 {#compliance-regulatory-and-safety--power-supply}

请通过 USB-C 端口以 5 V / 5 A 为开发板供电。最大额定功率为 25 W。该数值是额定输入功率，不代表实测功耗。已公布的额定供电参数与实测负载功耗见 [功耗与散热](#hardware-development-power-and-thermal)。

!!! warning "警告"
    40 针排针的引脚 2 和 4 由同一 USB-C 电源提供 5 V 电压，不能作为独立电源输入。请勿同时通过排针和 USB-C 为开发板供电。

    J5 引出的是以太网变压器抽头，不能作为 5 V 输出使用。请勿用它给任何设备供电。

#### 工作环境 {#compliance-regulatory-and-safety--operating-environment}

工作温度范围为 0 至 50 °C。芯片内部温度读数不能代表环境温度。请确保开发板所在机箱内的环境温度保持在这一范围内。

#### 信号电平 {#compliance-regulatory-and-safety--signal-levels}

40 针排针上的全部信号均采用 3.3 V 电平。请勿将 5 V 信号接入排针。

更改接线、插入 FPC 排线或安装 HAT 前，请先关闭开发板电源。

#### 静电放电 {#compliance-regulatory-and-safety--electrostatic-discharge}

开发板对静电放电敏感，请遵循以下操作要求。

1. 拿取开发板时请握住板边。
2. 佩戴已接地的防静电腕带。
3. 在防静电垫上操作。

#### 高温 {#compliance-regulatory-and-safety--heat}

运行期间，散热器和芯片可能发热。[功耗与散热](#hardware-development-power-and-thermal) 页面所列工作负载测试中记录的最高芯片温度为 69.72 °C。该值是这些负载测试中记录的最高传感器读数，不能作为温度限值。

!!! warning "警告"
    触摸散热器或芯片可能烫伤皮肤。关闭开发板电源后，请等待板卡冷却再触摸这些部件。

#### 电池 {#compliance-regulatory-and-safety--battery}

J2 用于连接 RTC 备用电池。引脚 1 为 GND，引脚 2 为 VBAT，详见 [硬件接口](#hardware-development-hardware-interfaces) 页面。配件清单中的 RTC 电池为 CR2032，配有 50 mm 引线和 2 针、间距 1.0 mm 的插头。该电池为选配件。

插入电池插头前，请检查极性。

!!! warning "警告"
    备用电池为锂电池。请勿充电、短接、加热或拆解。请将电池放在儿童接触不到的地方。

#### 无线通信 {#compliance-regulatory-and-safety--radio}

板卡通过 FG6221ASRC-0L 模块提供 Wi-Fi 5 和蓝牙功能。天线连接器为 CON1。

CON1 未连接天线时，请勿长时间发射无线信号。天线连接到 CON1 的方法见 [网络](#mo-os-network)。

无线认证正在进行中，目前尚无 FCC ID 或其他无线电核准编号。

#### 认证状态 {#compliance-regulatory-and-safety--certification-status}

CE、FCC、IC、EN 18031 和 RoHS 认证均在进行中，目前尚未完成任何一项核准。最新进度见 [认证](#compliance-certifications) 页面。

#### 废弃处置 {#compliance-regulatory-and-safety--disposal}

请勿将开发板作为生活垃圾丢弃。处置时请遵守当地电子废弃物管理规定。

#### 相关页面 {#compliance-regulatory-and-safety--related-pages}

- [功耗与散热](#hardware-development-power-and-thermal) 介绍额定供电参数及实测功耗和温度
- [硬件接口](#hardware-development-hardware-interfaces) 介绍连接器位置及引脚分配，包括 J2
- [认证](#compliance-certifications) 提供最新认证状态

## 底层开发 — Mo 62A {#low-level-development}

本节介绍源码构建准备、串口控制台访问和底层只读检查。已核对源码及命令行工具的行为，尚未从头构建新镜像。观察到 OP-TEE 初始化也不足以证明量产安全启动已验证。

Yocto 支持和量产配置仍需针对具体板卡验证。本节提供的客户诊断方法与内部工厂工具分开。文档测试不涉及 OTP、EEPROM 身份信息或破坏性存储操作。

- [从源码构建](#low-level-development-build-from-source) — Mo62A 的 SDK 准备、实际构建目标、离线镜像制作及本次构建验证的范围。
- [串口控制台](#low-level-development-serial-console) — Mo62A J4 调试串口接线、主机终端设置、只读控制台检查和故障排查。
- [安全启动与 OP-TEE](#low-level-development-secure-boot) — Mo62A 的 OP-TEE 只读检查依据、安全启动验证范围及受控配置的前提条件。
- [Yocto BSP](#low-level-development-yocto) — 区分 Mo62A Debian 镜像工作流程与 TI 的 Yocto SDK，了解验证 Mo62A Yocto BSP 所需的工作。
- [工厂测试与客户检查](#low-level-development-factory-test) — 区分 Mo62A 内部生产工具、客户可安全执行的诊断和文档列出的功能测试。

### 从源码构建 {#low-level-development-build-from-source}

#### 范围与前提条件 {#low-level-development-build-from-source--scope-and-prerequisites}

SDK 包含针对本板的 U-Boot 和 Linux 源码、TI 交叉编译器、固件、Debian 根文件系统归档及镜像制作脚本。其基础版本为 TI Processor SDK Linux RT EdgeAI AM62A 11.01.07.05。本文所述的运行环境还包含 TI 后续发布的 AI 组件更新。请通过 [版本对照表](#resource-download-version-map) 了解完整软件组合，仅凭 SDK 版本号无法确定。

版本对照表描述的是当前开发板，其他 rootfs 归档或新构建结果可能不同。板上选用的 C7x 固件和五个目标端库与 TI 的 `11_02_17_00` AM62A 补丁一致，Python 为 3.13.5，TFLite 为 2.12.1。构建后请检查输出镜像及实际启动的目标板。仅凭 SDK 目录名或 `--version V1.1.0` 无法证明复现了上述组件组合。

本次文档检查已核对 Makefile 目标、两个编译器可执行文件、烧录工具的帮助信息及非破坏性命令行测试。尚未从头完整构建 SDK、制作镜像或启动新构建的镜像。以下命令描述已核对的源码流程，构建可复现性仍待验证。

请在 x86-64 Linux 主机上使用独立的源码工作目录。SDK 配置脚本注明已验证的主机系统为 Ubuntu 22.04 LTS，其他发行版需自行验证。请为 Git LFS 对象、解压后的根文件系统、构建产物和镜像预留足够空间。所需磁盘空间大于根文件系统压缩包的下载大小。

```bash
git clone https://github.com/inhandnet/Mo62A.git mo62a-sdk
cd mo62a-sdk
git lfs pull
git status --short
git rev-parse HEAD
```

请在构建记录中保留源码版本。避免在其他工作的目录中构建，也不要在含有待保留改动的目录中运行清理命令。LFS 指针文本不能代替 rootfs 归档、工具链或固件二进制文件。

#### 准备主机前先核查配置 {#low-level-development-build-from-source--prepare-the-host-deliberately}

执行前请先阅读 `setup.sh` 和 `bin/setup-package-install.sh`。配置过程可能安装软件包、将用户加入 `dialout`、编辑 `~/.bashrc`，并创建或更改 `/opt` 下的 SDK 符号链接。这些操作会修改主机环境。已有 SDK 可能正在被其他项目使用。

```bash
./setup.sh
export TI_SDK_PATH="$PWD"

linux-devkit/sysroots/x86_64-arago-linux/usr/bin/aarch64-oe-linux/aarch64-oe-linux-gcc --version
k3r5-devkit/sysroots/x86_64-arago-linux/usr/bin/arm-oe-eabi/arm-oe-eabi-gcc --version
```

检查时两个编译器均报告 GCC 13.4.0。显式导出变量只影响当前 Shell，直接执行 `./setup.sh` 无法将变量导出到父 Shell。若用户组发生变化，请重新登录。

工具链的 ELF 解释器需要 `/opt/ti-processor-sdk-linux-rt-edgeai-am62a-evm-11.01.07.05`。即使编译器文件存在，缺少解释器也可能导致“No such file”错误。更换编译器前请检查 SDK 符号链接和 LFS 对象。

#### 实际目标的构建和暂存 {#low-level-development-build-from-source--build-and-stage-the-actual-targets}

| 目标板 | 检查确认的行为 | 输出位置 |
| --- | --- | --- |
| `make u-boot` | 准备开发签名所需的输入文件，构建 R5 SPL 和 A53 U-Boot | `board-support/u-boot-build/` |
| `make linux-dtbs` | 应用板级配置，构建选定的设备树和叠加层 | 内核源码树 |
| `make linux` | 依赖设备树和 U-Boot，构建内核、模块及 FIT 相关产物 | 内核源码树及 `board-support/built-images/` |
| `make u-boot_stage` | 复制已构建的启动文件 | `board-support/built-images/` |
| `make linux_stage` | 通过依赖关系暂存设备树和 U-Boot，再暂存内核镜像 | `board-support/built-images/` |

旧版 README 提到的 `all_stage` 目标在本次检查的 Makefile 中不存在。实际检查返回“No rule to make target 'all_stage'”，未启动构建。

[![SDK 目标实查结果，显示查找不存在的 all_stage 目标失败、GCC 13.4.0 工具链版本及板级平台设置](images/mo62a-manual-f299d5bb9b9daa42.png)](images/mo62a-manual-f299d5bb9b9daa42.png)

如需一起构建内核和 U-Boot，请在独立的源码工作目录中使用已有目标。

```bash
make linux MAKE_JOBS=8
make linux_stage
```

请根据主机配置选择并行任务数。暂存仅复制文件，需先确认构建成功。内核配置、`Image`、模块、DTB、叠加层和引导程序文件应来自同一次构建。烧录工具从内核构建树安装模块，因此仅暂存 `Image` 并不够。

请勿将开发或示例签名密钥用于量产，也不能仅凭文件名带有签名标记就认定系统强制执行安全启动。详见 [安全启动与 OP-TEE](#low-level-development-secure-boot)。本页不写入密钥，也不更改 OTP 状态。

#### 制作离线镜像 {#low-level-development-build-from-source--assemble-an-offline-image}

使用前请查看实际工具接口。

```bash
bash bin/mo-62a-flash.sh --help
```

[![烧录工具帮助信息摘录，显示离线镜像选项及仅演练、不写入的参数](images/mo62a-manual-2eb0a762e122ed2a.png)](images/mo62a-manual-2eb0a762e122ed2a.png)

请使用真实的 rootfs 归档和全新的输出目录。本例使用仓库文档指定的基础归档，先确认文件存在且并非 Git LFS 指针。

```bash
bash bin/mo-62a-flash.sh --image \
  --rootfs filesystem/debian-13.5-edgeai-base-arm64.tar.xz \
  --version V1.1.0 \
  --output-dir /path/to/new-output \
  --dry-run
```

将 `/path/to/new-output` 换成预期目录。版本号只用于本地镜像元数据，自定义镜像不会因此成为正式发行版。`--dry-run` 会检查参数、rootfs 是否存在及输出文件是否冲突，未检查归档内容、构建依赖、可用空间或镜像能否启动。

确认执行计划和前提条件后，去掉 `--dry-run`，保留其他参数，以 `sudo` 运行镜像制作命令。该操作会创建磁盘镜像、通过回环设备挂载，安装模块、应用、驱动及叠加层，最后压缩镜像。涉及 chroot 构建时，需要可用的 AArch64 模拟和 binfmt 支持。该操作不会选择实体 SD 卡或发布 Release。

请勿复用失败或正在运行的构建任务的输出目录。重试前先检查进程、挂载点和输出锁。切勿删除来源不明的锁或清空共享工作区。并行构建请使用独立的源码工作目录。

直接写 SD 卡是单独的交互模式，会覆盖卡上数据。常规安装建议使用已发布的镜像，步骤见 [安装 Mo OS](#getting-started-install-os)。明确核实目标设备前，请勿执行向裸设备写入的命令。

#### 验证和验收 {#low-level-development-build-from-source--verification-and-acceptance}

命令行回归测试使用临时测试数据，模拟需要特权的操作及构建操作。

```bash
python3 -B -m unittest discover -s tests -p 'test_flash_cli.py' -v
```

[![烧录工具非破坏性命令行测试结果。这些测试不构建镜像，也不写入实体 SD 卡](images/mo62a-manual-6b9aaed2d3c3ad8a.png)](images/mo62a-manual-6b9aaed2d3c3ad8a.png)

分发自定义镜像前，请先用备用卡核实分区布局、校验值、启动日志、内核与模块、硬件接口、账户设置、应用运行环境和恢复途径。记录确切的源码版本和 rootfs 摘要。命令行模拟测试通过或成功生成镜像归档，均不足以证明板卡能成功启动。

源码详情见 [SDK README](https://github.com/inhandnet/Mo62A#2-environment-setup)。若早期资料与已检查的目标或运行中的镜像不符，请以上述修正及验证依据为准。

### 串口控制台 {#low-level-development-serial-console}

#### 连接调试串口 {#low-level-development-serial-console--connect-the-debug-uart}

使用 3.3 V USB 转 TTL 适配器连接 J4。J4 是 3 针 SH1.0 调试接口，与 40 针排针上的 UART5 不同。接线前请先关机并断开板卡电源，在实物板上确认接口及物理引脚 1 的位置。

| J4 引脚 | 板端信号 | USB 串口适配器接线 |
| --- | --- | --- |
| 1 | UART0 RX | 适配器 TX |
| 2 | GND | 适配器 GND |
| 3 | UART0 TX | 适配器 RX |

适配器电源线请保持悬空，Mo62A 仍使用正常电源供电。禁止接入 RS-232 电平接口或 5 V 信号输出。请按引脚定义接线，不要仅凭线色判断。

J4 电路位于 [原理图原件第 17 页](#hardware-development-schematics--connector-circuits-sheet-17) 的右侧，板上位置见 [接口表](#hardware-development-hardware-interfaces--connector-map)。

#### 打开主机终端 {#low-level-development-serial-console--open-a-host-terminal}

选择适配器实际对应的设备。如果有稳定的 `/dev/serial/by-id/` 路径，建议优先使用。示例中的 `/dev/ttyUSB0` 在其他主机上可能不同。

```bash
ls -l /dev/serial/by-id/
minicom -s
```

在 **Serial port setup（串口设置）** 中选择设备，设置波特率 115200、8 个数据位、无校验、1 个停止位，关闭硬件和软件流控。保存配置后打开终端，例如执行以下命令。

```bash
minicom -D /dev/ttyUSB0 -b 115200
```

该命令指定了设备和波特率，其他设置请在 minicom 中核对，避免沿用错误的历史配置。如果主机限制串口设备访问，请加入相应用户组并重新登录，切勿开放所有用户的写权限。

上电前先打开终端以记录启动过程。采集完整启动日志期间请勿输入。当前源码已调整自动启动和菜单行为，旧版的交互菜单或倒计时可能不再显示。系统运行后常规选择叠加层的方法见 [设备树叠加](#system-configuration-device-tree-overlays)。

#### 确认 Linux 控制台状态 {#low-level-development-serial-console--confirm-linux-console-state}

在已有的本地或 SSH 会话中执行以下检查，既不读取串口输入，也不改变串口设置。

```bash
tr ' ' '\n' < /proc/cmdline | grep '^console='
systemctl is-active [email protected]
```

[![运行系统的只读采集结果，显示默认启动项、console=ttyS2,115200n8 和运行中的 serial-getty](images/mo62a-manual-ae0caaa24fd5c163.png)](images/mo62a-manual-ae0caaa24fd5c163.png)

测试镜像报告 `console=ttyS2,115200n8`，且 getty 处于运行状态。该结果通过 SSH 采集，本次没有另录 USB 串口启动日志，也未进行电气回环测试。[UART5 回环测试](#application-development-gpio-and-peripherals) 使用另一个串口，无法验证 J4。

#### 故障排查与日志分享 {#low-level-development-serial-console--troubleshooting-and-log-sharing}

| 现象 | 检查项 |
| --- | --- |
| 完全没有输出 | 检查主机适配器是否选对、是否共地、TX 和 RX 是否交叉连接、J4 脚号及板卡供电 |
| 出现乱码 | 检查 115200 8N1、3.3 V 信号电平、供电稳定性和线缆质量 |
| 有输出但无法输入 | 确认适配器 TX 接板端 RX，已关闭流控，且没有其他程序占用串口 |
| Linux 已启动但没有登录提示 | 核实 `ttyS2` 控制台参数和 `[email protected]` 的状态 |
| 主机提示权限不足 | 检查适配器设备的所有者及用户组访问权限，修改用户组后重新登录 |

审核前请妥善保管原始日志。将日志附在公开问题报告前，需要时移除账户名，并清除密码、令牌、网络标识和机密应用输出。切勿为编写文档录制输入密码的过程。

### 安全启动与 OP-TEE {#low-level-development-secure-boot}

#### 实际检查内容 {#low-level-development-secure-boot--what-has-actually-been-checked}

测试板上可见 OP-TEE 设备节点，内核驱动已初始化。仅凭这些信息无法确认板卡的安全生命周期、已写入的密钥、启动认证策略或应用机密的保护情况。

| 物品 | 本次观察结果 | 据此无法证明的事项 |
| --- | --- | --- |
| OP-TEE 驱动 | 内核日志显示版本 4.6，驱动已初始化 | 已强制执行基于客户密钥的安全启动 |
| TEE 节点 | `/dev/tee0` 和 `/dev/teepriv0` 均存在，且仅允许 root 访问 | 指定可信应用通过测试 |
| 用户空间辅助程序 | 观察时没有 `tee-supplicant` 进程在运行 | 所有 OP-TEE 服务或安全存储均能正常工作 |
| 客户密钥与 OTP | 未检查或写入 | 量产配置或恢复流程已通过验证 |
| 安全启动反向测试 | 未执行 | 系统会拒绝被篡改或未经授权的镜像 |

[![Mo62A 只读采集结果，显示 OP-TEE 4.6 初始化、仅允许 root 访问的 TEE 设备，且未发现运行中的 tee-supplicant 进程](images/mo62a-manual-0462a0a4132b33b2.png)](images/mo62a-manual-0462a0a4132b33b2.png)

[OP-TEE 客户端文档](https://optee.readthedocs.io/en/latest/building/gits/optee_client.html) 将 `tee-supplicant` 描述为普通世界中的辅助程序，用于协助访问文件系统等服务。本次采集未发现该进程，这仅说明当时测试环境的状态，无法据此判定内核驱动初始化失败。本次未测试可信应用、安全存储或密钥隔离。

#### 只读检查 {#low-level-development-secure-boot--read-only-inspection}

以下命令只查看现有状态，不写入密钥、不替换固件，也不调用可信应用。

```bash
sudo ls -l /dev/tee*
ls /sys/bus/tee/devices
sudo dmesg | grep -i -E 'optee|op-tee'
pgrep -x tee-supplicant
```

没有匹配进程时，`pgrep` 返回非零状态。请勿为得到看似成功的截图而把设备权限改为 `0666` 或启动不明辅助程序。完整启动日志经过敏感信息审查后方可分享。

#### 安全配置须单独受控执行 {#low-level-development-secure-boot--provisioning-is-a-separate-controlled-operation}

!!! danger "请勿在正常使用的板卡上试验 OTP"
    OTP 或 Keywriter 操作会永久改变设备安全状态，密钥、配置或流程有误可能导致设备无法启动。本指南不提供熔丝编程命令。编写文档时未写入 OTP、切换生命周期、吊销密钥或替换引导程序。

量产配置前请取得 Mo62A 专用操作规程，确认其适用于确切的 SoC 型号、安全类型及板卡版本。规程必须涵盖密钥归属、安全保管、授权签名、备份与恢复、编程供电要求、验证及故障处理。请使用指定的测试设备，执行不可逆步骤前必须获得明确授权。

SDK 包含多种启动镜像。文件名中含有 `hs`、`hs-fs` 或签名标识，都无法单独证明设备所处的生命周期或已写入的客户密钥。切勿仅根据文件名选择或替换 `tiboot3.bin`。

开发密钥、示例密钥和共享源码包中的密钥均不得作为保密的量产根密钥。严禁将量产私钥、设备机密或配置凭据放入代码仓库、截图、问题单、日志归档或 Release。

#### 核对参考资料版本 {#low-level-development-secure-boot--match-the-reference-versions}

公开仓库中有一份《[AM62Ax OTP Keywriter 指南](https://github.com/inhandnet/Mo62A/blob/master/doc/Secureboot/AM62AX_OTP_Keywriter_User_Guide_11.01.00.pdf)》。虽然文件名以 `11.01.00` 结尾，但封面标注版本为 v11.01.09，导出日期为 2025 年 8 月 14 日。

[![公开的 AM62Ax OTP Keywriter 指南原始封面，标注版本 v11.01.09，仓库文件名却以 11.01.00 结尾](images/mo62a-manual-e4d0cd208d956994.png)](images/mo62a-manual-e4d0cd208d956994.png)

使用任何配置工具前，请一并核对文档、安装程序、MCU+ SDK、SoC 版本和板级编程要求。直接套用 AM62Ax 评估板流程无法保证符合 Mo62A 的量产要求。TI 的 [AM62Ax 安全启动参考资料](https://software-dl.ti.com/mcu-plus-sdk/esd/AM62AX/latest/exports/docs/api_guide_am62ax/SECURE_BOOT.html) 介绍平台概念，实际实施请参照匹配版本的指南。

本次检查的 PDF 大小为 1,432,367 字节，SHA-256 如下。

```text
3fcd6cf09c34f0e7e684cbf232f47a7f409d2e738504c6a7c4146be19b9d3c7f
```

#### 仍需完成的验收 {#low-level-development-secure-boot--acceptance-still-required}

量产安全评审应明确并验证预期启动链、授权镜像的接受条件、对篡改镜像的拒绝、更新与回滚策略、密钥保管及恢复途径。本次未验证上述事项。常规 Linux 加固见 [用户与安全](#mo-os-users-and-security)，通用安全指南见 [安全性](https://developer.inhand.com/docs/security/)。

### Yocto BSP {#low-level-development-yocto}

#### 当前支持范围 {#low-level-development-yocto--current-support-boundary}

文档介绍的 Mo OS 镜像基于 Debian。本次检查尚未确认有经过验证的 Mo62A 专用 Yocto 层组合、BitBake 机器配置、构建清单及上板启动过的镜像。SDK 中的 `YOCTO_MACHINE=am62axx-evm` 设置不能代表一套完整的 Mo62A Yocto BSP。

《使用 Mo OS》中的 [软件与资源采集结果](#mo-os-using-mo-os--identify-the-software-and-resources) 展示了本站所述的 Debian 环境。

#### 为什么 SDK 中会出现 Yocto 相关名称 {#low-level-development-yocto--why-yocto-names-appear-in-the-sdk}

TI SDK 包含源自 OpenEmbedded 和 Arago 的工具链、sysroot、清单及固件。其 `Rules.make` 保留了与平台有关的构建变量 `am62axx-evm`，而 U-Boot 的板级 defconfig 则为 Mo62A 专用。《从源码构建》中的 [SDK 目标检查](#low-level-development-build-from-source--build-and-stage-the-actual-targets) 展示了这两项设置。它记录的是源码检查结果，本次未执行 BitBake 构建。

TI 的《[Processor SDK 11.01.07.05 Yocto 构建指南](https://software-dl.ti.com/processor-sdk-linux/esd/AM62AX/11_01_07_05/exports/docs/linux/Overview_Building_the_SDK.html)》介绍上游层的配置和 `am62axx-evm` 镜像构建。该目标用于 TI 平台参考，尚未证明生成的镜像可直接用于 Mo62A。

#### 移植到 Mo62A 所需的工作 {#low-level-development-yocto--work-needed-for-a-mo62a-port}

| 项目 | Mo62A 需要验证的内容 |
| --- | --- |
| 层及版本清单 | 锁定各层、补丁、许可证和源码版本 |
| 机器定义 | DRAM 选项、启动介质、设备树、引导程序变体及镜像布局 |
| 内核与 U-Boot | 移植板卡实际配置、叠加层和接口修复 |
| 固件与 AI 用户空间 | 匹配 C7x 和 R5 固件、TIDL 库、运行时及模型文件 |
| 镜像内容 | 驱动、网络、桌面或无桌面服务、用户及更新策略 |
| 量产流程 | 可复现构建、SBOM 与许可证审查、签名、更新和恢复 |
| 硬件验收 | 在目标板卡版本及配套外设上测试启动和各接口 |

上述清单列出待做的移植工作。尚未找到匹配且经过验证的机器定义，因此不提供 `MACHINE=mo62a` 命令。请勿将评估板镜像写入生产用卡来测试兼容性。

当前文档所述的源码流程见 [从源码构建](#low-level-development-build-from-source)。该流程将 Debian 基础归档与 Mo62A 启动文件、模块和叠加层组装成镜像。若量产需要 Yocto，请在选定构建方案前向映翰通索取受支持的层和机器配置包及其验证记录。

### 工厂测试与客户检查 {#low-level-development-factory-test}

#### 生产工具不供客户自检使用 {#low-level-development-factory-test--production-tooling-is-not-a-customer-self-test-package}

SDK 的工厂接口参考资料介绍了产线工具，并说明工厂软件不向客户分发。本页不提供该软件包、安装步骤、EEPROM 身份设置命令或量产验收证书。

工厂功能可能修改序列号、MAC 地址或型号数据，变更外设归属、停止服务，或需要专用夹具。请勿在已部署的板卡上运行这些功能，也不得复用其他设备的身份信息。产线操作人员应采用本产线获准使用的流程、分配给该设备的数据和受控测试环境。

#### 从客户可执行的只读检查开始 {#low-level-development-factory-test--start-with-read-only-customer-checks}

以下命令检查运行中的系统，不重新划分存储分区、不修改 EEPROM 身份信息，也不接管外设。

```bash
uname -r
getconf LONG_BIT
nproc
bootcfg show
lsblk -o NAME,SIZE,TYPE,FSTYPE
lsusb
systemctl is-active lightdm
```

[![客户检查实测结果，显示内核 6.12.35、具有四个 CPU 的 64 位系统、默认启动项、三个 microSD 分区、USB 设备和运行中的桌面](images/mo62a-manual-dcfb605800350f0f.png)](images/mo62a-manual-dcfb605800350f0f.png)

该结果确认了文档所用开发板的设备枚举和服务状态。存储寿命、USB 吞吐量、全部连接器触点、环境可靠性及工厂验收情况仍需另行验证。无桌面镜像可能按设计不运行桌面服务。

#### 按需选择功能测试 {#low-level-development-factory-test--run-only-the-relevant-functional-test}

| 项目 | 文档中的步骤 | 适用范围及限制 |
| --- | --- | --- |
| 启动与存储 | [首次启动](#getting-started-first-boot) 和 [存储与启动](#system-configuration-storage-and-boot) | 查看分区布局，请勿运行破坏性磁盘测试 |
| 网络 | [网络](#mo-os-network) | 使用已知网络，分享日志前检查网络标识信息 |
| 显示与音频 | [显示与音频](#mo-os-display-and-audio) | 需连接相应的显示或音频设备 |
| 摄像头 | [摄像头与视频](#application-development-camera-and-video) | 已测试 IMX219 JPEG 流水线，请检查拍摄图像是否涉及隐私 |
| GPIO / UART / PWM | [GPIO 与外设](#application-development-gpio-and-peripherals) | 只使用文档指定的跳线和启动项，测试结束后恢复资源配置 |
| AI | [基准测试](#application-development-ai-benchmarks) | 涵盖已测试模型和计时方法，不代表精度或功耗认证 |
| 散热 | [功耗与散热](#hardware-development-power-and-thermal) | 读取传感器和风扇状态，无人值守测试期间请勿关闭散热 |

例如，文档中的 GPIO 步骤对三对引脚进行了双向测试。[实测记录](#application-development-gpio-and-peripherals--gpio-python-loopback) 展示客户自检过程，未覆盖整套产线测试。

更改接线前请先断电并阅读测试前提条件。若所需夹具未连接，请将测试记为未执行，不能记为通过。本次检查中，三对 GPIO、UART5 和引脚 33 的 PWM 均通过测试。外接 I²C 和 SPI、RTC 电池保持及 J4 调试串口电气回环均未测试。

#### 安全报告故障 {#low-level-development-factory-test--report-a-failure-safely}

记录镜像和源码版本、板卡版本、实际接线、外设、预期及实际结果，并说明正常重启后能否复现。请提供故障测试本身的日志和图片，避免使用无关的成功示例。

请勿在公开问题单和截图中包含工厂身份信息、凭据、客户数据或未经审查的摄像头画面。如需提供序列号或制造信息，请仅使用约定的私有支持渠道。上述检查有助于诊断故障，正式生产测试仍须遵循受控的测试规范。

## 其他系统 — Mo 62A {#other-systems}

以下各页分别介绍镜像写入工具、其他操作系统及云管理集成。指南以经过测试的 MoOS 为基准。本次未在 Mo62A 上验证 Armbian OS 镜像或 Torizon 部署。

- [Armbian](#other-systems-armbian) — 区分 Armbian 镜像写入工具与 Armbian 操作系统。
- [Torizon](#other-systems-torizon) — Mo62A 的 Torizon OS 和云端集成状态。

### Armbian {#other-systems-armbian}

#### 当前验证状态 {#other-systems-armbian--current-validation-status}

已使用 Armbian Imager 写入 Mo62A 的 MoOS 镜像。本次文档验证未在 Mo62A 上启动测试 Armbian 操作系统镜像。仅凭写入工具的名称无法判断卡上安装的是哪个操作系统。

| 物品 | 已确认的内容 | 尚未确认的内容 |
| --- | --- | --- |
| Armbian Imager | 文档介绍了通过本地或自定义镜像方式写入 MoOS 的流程 | Armbian OS 的支持列表中是否包含 Mo62A |
| MoOS | 基于 Debian 的 Mo62A 系统，包含本板的启动文件、内核和 TI 组件 | Armbian 发行版或通用 ARM64 镜像 |
| Armbian OS | 上游已提供文档 | 经过验证的 Mo62A 镜像、板级配置或外设测试结果 |

#### 使用 Armbian Imager 写入 MoOS {#other-systems-armbian--write-moos-with-armbian-imager}

完整实测步骤和 Mo62A 镜像下载见 [安装操作系统](#getting-started-install-os)。选择已下载的 MoOS 文件作为自定义镜像，根据容量及设备标识确认目标存储卡，然后等待写入和校验完成。写入会清除所选卡上的数据，请先备份。

[![MoOS 安装指南中实际使用的 Armbian Imager 自定义镜像入口](images/mo62a-manual-af32bb451f3ab2bf.png)](images/mo62a-manual-af32bb451f3ab2bf.png)

已有安装截图展示 Armbian Imager 的 **Use Custom Image（使用自定义镜像）** 入口，未涉及 Armbian OS 启动测试。

上游在 [写入镜像](https://docs.armbian.com/getting-started/writing-the-image/) 中说明了对本地或自定义镜像的支持以及写入校验功能。这些工具功能并不提供 Mo62A 专用引导程序或驱动。

#### 识别当前运行的系统 {#other-systems-armbian--identify-the-running-system}

可在现有板卡上通过以下方式查看系统信息，无需更改存储内容。

```bash
cat /etc/os-release
uname -r
tr -d '\0' < /proc/device-tree/model
printf '\n'
```

[![Mo62A 终端显示 MoOS 系统和内核标识](images/mo62a-manual-9b8d199baa69d1ec.png)](images/mo62a-manual-9b8d199baa69d1ec.png)

这是 MoOS 指南中的实际系统检查结果，无法证明与 Armbian OS 兼容。

#### 评估 Armbian OS 镜像前的准备 {#other-systems-armbian--before-evaluating-an-armbian-os-image}

请获取明确列出 Mo62A、板卡版本及维护者的发行版。记录镜像网址、校验值、引导程序、内核及设备树。名称相似的 TI 开发板或通用 ARM64 根文件系统均无法代替这些信息。

请使用单独的测试卡，另行保留一张确认可用的 MoOS 卡。需要分别验证冷启动和恢复、存储、以太网、无线、显示、摄像头、GPIO 以及 TI 推理软件栈。由于尚未完成验证，此处不提供 Mo62A 的 Armbian 镜像或安装命令。

### Torizon {#other-systems-torizon}

#### 当前验证状态 {#other-systems-torizon--current-validation-status}

本次文档验证未在 Mo62A 上安装或启动测试 Torizon OS，也未测试 Torizon Connector、设备注册、远程访问或 OTA。现有 MoOS 的 Docker 测试无法证明这些功能可用。

| 路径 | 上游参考资料 | Mo62A 验证情况 |
| --- | --- | --- |
| Torizon OS 镜像 | 板卡专用镜像和受支持的硬件 | 尚无经过验证的 Mo62A 镜像或启动结果 |
| Torizon Connector | 与现有 Debian 或 Ubuntu 环境集成 | 未测试安装和云端注册 |
| MoOS 上的容器 | 板上已有的 Docker 环境 | 本地 Docker 和 Compose 示例已通过，未测试 Torizon |

#### 分别评估操作系统支持和云端集成 {#other-systems-torizon--os-support-and-cloud-integration-are-different}

Toradex 的 [TI 硬件支持页](https://developer.toradex.com/torizon/torizoncore/supported-hardware/supported-hardware-ti/) 列出了特定 TI 评估板及 BeagleY AI。仅凭处理器系列相同，无法据此认定 Mo62A 受支持。

Toradex 还提供了 [适用于 Debian 和 Ubuntu 的 Torizon Connector](https://developer.toradex.com/torizon/torizon-platform/torizon-connector/) 的文档。这是另一条集成路径，涉及软件安装和设备配置。它既不表示可用经过验证的 Torizon OS 镜像替换 MoOS，也不能证明支持操作系统更新或回滚。

[![用作现有系统基准的 Mo62A 实际 MoOS 系统信息](images/mo62a-manual-9b8d199baa69d1ec.png)](images/mo62a-manual-9b8d199baa69d1ec.png)

截图仅展示现有 MoOS 基准环境，未演示 Torizon 软件或云端配置。

#### 已在本地测试的内容 {#other-systems-torizon--what-has-been-tested-locally}

[容器指南](#application-deployment-containers) 记录了 MoOS 上的 Docker 版本、ARM64 hello-world 容器及 Compose Web 服务。如只需在本地部署应用、无需引入云管理服务，请参考该指南。

[![Mo62A 运行 MoOS 时执行 Docker hello-world 的实际结果](images/mo62a-manual-0373e4a9c27eae1b.png)](images/mo62a-manual-0373e4a9c27eae1b.png)

MoOS 上的 Docker 已运行成功，未验证 Torizon 认证、设备注册或 OTA。

#### 单独评估前的要求 {#other-systems-torizon--requirements-for-a-separate-evaluation}

安装代理或注册设备前，请先确定服务账户、设备归属、网络访问、凭据保存、数据处理及移除流程。以管理员权限运行上游安装程序前应先审核。不得将设备配置令牌复制到文档或截图中。

保留可恢复的 MoOS 镜像和独立的访问途径。评估记录应区分应用更新与操作系统更新，并测试断网、重启、更新失败、回滚和移除。容器内的摄像头及 NPU 访问需结合主机驱动和运行时版本单独验证。

本页未执行安装、开户或批量设备注册。请参考上游的 [支持的硬件文档](https://developer.toradex.com/torizon/torizoncore/supported-hardware/)，向维护方确认合适的集成方式。

## 配件 {#accessories}

在 [支持的配件](#accessories-supported-accessories) 中查找电源、散热、摄像头、存储和显示配件。清单区分了已测试的选型和仍在准备的项目。接线前请逐项确认板卡兼容性及接口引脚定义。

板卡接线见 [硬件接口](#hardware-development-hardware-interfaces)。

### 支持的配件 {#accessories-supported-accessories}

下列选型由映翰通维护。**已验证** 表示工程人员已确认所选配件兼容，但不代表所有工作模式、性能指标、认证或零售供应情况均已核实。**已选型** 表示已为该板卡选定配件，尚无兼容性测试记录。

| 配件 | 规格 | 状态 |
| --- | --- | --- |
| USB-C 电源 | 5 V / 5 A，可更换中规、美规、欧规或英规交流插头 | 已验证 |
| microSD 卡 | 闪迪 32 GB，Class 10 / U1 / A1 | 已验证 |
| 散热风扇 | 3007 调速鼓风机，银色 A 型，5 V PWM，4 针 | 已验证 |
| Wi-Fi 天线 | 外置 Wi-Fi 天线，55 mm 引线，U.FL 接头 | 已选型 |
| RTC 电池 | CR2032，2 针、间距 1.0 mm 的连接器，50 mm 引线 | 已验证 |
| TTL 调试线 | USB 转 3.3 V TTL UART，1 m | 已验证 |
| micro HDMI 线缆 | micro HDMI 转 HDMI，1 m | 已验证 |
| 摄像头模组 | 微雪 IMX219-160，视场角 160°，需配套 FPC 排线 | 已验证 |

电源适配器使用可更换的交流插头，请按目的地国家选择。USB-C 输出须满足 **5 V / 5 A**。仅凭较高的 USB-PD 总功率无法确定它能提供所需的输出。

Mo 62A 和 Mo 68A 选用相同的主动散热器。安装时请留出气流通道并确认风扇接口的引脚顺序。RTC 电池也要核对接头极性。

摄像头一项仅说明已选用的模组，并不保证适用于所有 IMX219 板卡、镜头或线缆。请核对 FPC 宽度、触点方向和板级配置。Mo 62A 使用 micro HDMI，请选用接口匹配的线缆。

购买及供货信息见 [映翰通商城](https://inhandgo.com/)。

### 40 针 HAT 扩展板兼容性 {#accessories-hat-compatibility}

Mo 62A 的 J6 是 40 针扩展排针，所有信号电平均为 3.3 V。本页说明 HAT 扩展板的安装条件、需要检查的引脚及排针功能的启用方法。

#### 安装尺寸 {#accessories-hat-compatibility--what-fits}

根据所提供的二维图纸，板卡尺寸为 85 × 56 mm，安装孔中心距为 58 × 49 mm，孔径为 2.5 mm。

自行设计 HAT 或外壳前，请先核对图纸和手头板卡的版本。下载链接及版本说明见 [机械结构](#hardware-development-mechanical) 页面。

即使安装尺寸相同，仍须检查电气和软件兼容性，才能确定 HAT 能否正常工作。

#### 需检查的引脚 {#accessories-hat-compatibility--pins-to-check}

物理引脚编号及信号名称见 [硬件接口](#hardware-development-hardware-interfaces) 页面。不同功能通过各自的启动项启用，详见 [设备树叠加](#system-configuration-device-tree-overlays)。

| 功能 | 物理引脚和信号 | 启动项 |
| --- | --- | --- |
| WKUP_I2C0 | 3 脚为 SDA，5 脚为 SCL | `microSD-i2c0` |
| UART5 | 8 脚为 TX，10 脚为 RX | `microSD-uart5` |
| SPI0 | 19 MOSI, 21 MISO, 23 CLK, 24 CS0, 26 CS1 | `microSD-spi0` |
| PWM (EHRPWM0) | 33 A, 32 B | `microSD-ehrpwm0` |
| WM8960 音频 | 12、35、38、40（I2S），3、5（I2C 控制） | `microSD-audio` |

引脚 27 和 28 用于摄像头 I2C，在所有启动配置下均为保留引脚，请勿连接其他设备。

#### 启用所需功能 {#accessories-hat-compatibility--turn-on-the-function}

各项排针功能都有对应的启动项。列出启动项后，切换到所需的选项。

```bash
bootcfg list
sudo bootcfg switch microSD-uart5
```

将 `microSD-uart5` 替换成所需功能的启动项。`bootcfg switch` 会请求确认，确认后立即重启板卡。

要恢复摄像头并将其余可用引脚切换回 GPIO，请选择默认启动项。

```bash
sudo bootcfg switch microSD-default
```

!!! warning "警告"
    切换到外设启动项会关闭 CSI 摄像头。若要同时使用摄像头和某项排针功能，请参考 [设备树叠加](#system-configuration-device-tree-overlays) 页面自行添加启动配置。

#### 扩展功能检查情况 {#accessories-hat-compatibility--add-ons-that-we-have-checked}

| 功能或扩展板 | 状态 |
| --- | --- |
| GPIO | 三对引脚均已完成双向测试 |
| UART5 | 115200 8N1 回环测试通过 |
| EHRPWM0 PWM | 引脚 33 实测为 50 Hz、占空比 25%，引脚 32 未测 |
| 外接 I2C 设备 | 未测试 |
| SPI0 | 未进行回环测试 |
| WM8960 音频 HAT 扩展板 | 有对应启动配置，需要匹配的 WM8960 硬件，暂无测试记录 |
| PoE HAT 扩展板 | 收到过一次成功上电的反馈，未记录型号、等级或功率，未做进一步测试 |
| 其他 HAT 扩展板 | 未测试 |

PoE HAT 上电反馈未注明型号、等级或功率，不能据此推荐任何具体的 PoE HAT。

#### 连接 HAT 前的检查 {#accessories-hat-compatibility--before-you-connect-a-hat}

1. 插拔 HAT 前请先关闭板卡电源。
2. 对照上表检查 HAT 占用的引脚，保持引脚 27 和 28 空闲。
3. HAT 手册常用 GPIO17 之类的 BCM 编号，这与 Linux GPIO 编号不同。请按实际引脚位置查阅 [硬件接口](#hardware-development-hardware-interfaces) 页面中的表格。
4. 请手动启用所需功能。目前没有证据表明系统会读取标识 EEPROM，请勿依赖自动识别 HAT。
5. 请在散热器及风扇上方预留安装空间和通风间隙，避免 HAT 遮挡风扇。

#### 相关页面 {#accessories-hat-compatibility--related-pages}

- [硬件接口](#hardware-development-hardware-interfaces) — 40 针排针定义和 GPIO 线号
- [设备树叠加](#system-configuration-device-tree-overlays) — 启动项和 `bootcfg`
- [GPIO 与外设](#application-development-gpio-and-peripherals) — 在程序中使用总线
- [机械结构](#hardware-development-mechanical) — 设计 HAT 及外壳所需的二维图纸和三维模型

## 常见问题 — Mo 62A {#faq}

### 支持哪些 AI 框架和模型格式？ {#faq--which-ai-frameworks-and-model-formats-are-supported}

TI TIDL 集成了 ONNX Runtime 和 TFLite，但模型算子、编译产物和目标运行时必须相互匹配。格式受支持并不能保证模型运行正确。请参阅该板卡专用的 [AI 开发](#application-development-ai) 指南及其中经过测试的兼容性基准。

### 如何选择模型或板卡？ {#faq--how-should-i-choose-a-model-or-board}

请根据输入分辨率、精度、延迟和视频流数量要求，参考实际测量的工作负载进行选择。TOPS 衡量硬件算力，不能保证应用帧率。Mo62A 指南覆盖了部分分类、检测和分割流程，未确认 OCR 支持情况，也未在 Mo68A 上验证相同工作负载。

### 能使用 40 针 HAT 和标准外壳吗？ {#faq--do-40-pin-hats-and-standard-cases-fit}

仅凭尺寸和排针相似无法确定机械或电气兼容性。请根据 [硬件兼容性指南](#accessories-hat-compatibility) 核对接口位置、安装孔、空间余量、信号电压、引脚映射、供电和驱动。Mo62A 的引脚 27 和 28 与摄像头共用控制总线。

### Mo 能运行映翰通的 DeviceLive 或 IEOS 吗？ {#faq--does-mo-run-inhand-devicelive-or-ieos}

文档所述的 Mo OS 流程使用 Debian 工具和 SSH，未验证 DeviceLive 或 IEOS 集成。

### 启动后屏幕一直黑屏 {#faq--the-screen-stays-blank-after-boot}

检查显示器电源、线缆和输入源，然后尝试按键或移动鼠标。已检查的 Mo62A 桌面启用了 DPMS，计时器设为 600 秒。不同安装环境下显示设置可能不同。请参考本板的 [首次开机](#getting-started-first-boot) 指南，无法判断启动进度时使用串口控制台。首次开机所需时间可能不同，也未必会自动重启。

### 未检测到摄像头 {#faq--the-camera-is-not-detected}

请按本板的 [摄像头指南](#application-development-camera-and-video) 检查启动项、传感器、媒体拓扑及设备节点。重新插拔排线前先断电。Mo62A 上经过测试的 IMX219 配置不能证明其他传感器或 Mo68A 配置可用。

### 板卡无法从 SD 卡启动 {#faq--the-board-does-not-boot-from-the-sd-card}

请对照 [准备工作](#getting-started-preparation) 和 [安装操作系统](#getting-started-install-os) 检查存储卡与镜像。通过串口控制台定位启动中断的位置。如果串口没有输出，请先核实供电和 UART 接线。

### Wi-Fi 通信距离很短（Mo62A） {#faq--wi-fi-range-is-very-short-mo62a}

确认外置天线已接好，网络和频段与 [已测试的网络配置](#mo-os-network) 一致。

### 知识库 {#faq-knowledge-base}

每条记录说明一个问题的现象、原因和处理方法。

#### 板卡刚进入休眠就唤醒 {#faq-knowledge-base--the-board-wakes-up-right-after-it-goes-to-sleep}

**适用范围** V1.1.3 及更新版本的镜像。

**现象** 执行 `sudo rtcwake -d rtc0 -m mem -s 60` 后，命令在预定唤醒时间之前很久就返回。

**原因** USB 键盘、鼠标和 USB 控制器默认都是唤醒源。按键或移动鼠标可能导致提前唤醒。使用开发内核测试深度休眠时，我们观察到接有 USB 键盘的板卡在刚进入休眠时就被 USB 唤醒。禁用 USB 唤醒源后，该现象不再出现。正式发布的镜像使用 suspend-to-idle，尚未单独测试通过 USB 设备唤醒。

**检查方法** 将上次结束休眠的中断号与 RTC 中断号进行比较。

```bash
cat /sys/power/pm_wakeup_irq
grep pcf85363 /proc/interrupts
```

如果第一条命令返回的数字与第二条命令输出首列中的数字相同，即为 RTC 闹钟唤醒。若不同，则为其他设备唤醒。

**解决方法** 按《休眠、唤醒与看门狗》页面的 [防止其他设备唤醒板卡](#system-configuration-sleep-and-wake--keep-other-devices-from-waking-the-board) 禁用 USB 唤醒源。设置只在本次启动期间有效，每次开机后都需重新设置。

#### 板卡自行重启，是否由看门狗引起？ {#faq-knowledge-base--the-board-restarted-by-itself-was-it-the-watchdog}

**适用范围** V1.1.3 及更新版本的镜像。从该版本起，PMIC 看门狗默认启用。

**现象** 板卡自行重启，期间没有掉电，也未执行重启命令。

**原因** 如果 systemd 持续 60 秒无响应，PMIC 就会复位板卡。这表示整个系统已卡住。只要 systemd 仍有响应，单个程序卡住就不会触发看门狗。板卡休眠期间看门狗暂停运行，因此长时间休眠不会导致复位。

**检查方法** 重启后执行以下命令。

```bash
sudo dmesg | grep tps6594-qa-wdt
```

如果输出中包含 `previous reset was caused by the PMIC watchdog`，表示板卡由看门狗复位。如果没有这一行，重启由其他原因引起。

**解决方法** 连接 [串口控制台](#low-level-development-serial-console)，记录重启前的最后一段输出以定位系统卡住的位置。调试期间可按《休眠、唤醒与看门狗》页面的 [PMIC 看门狗](#system-configuration-sleep-and-wake--pmic-watchdog) 一节关闭看门狗，让板卡保持故障状态以便检查。调试完毕后请重新启用看门狗。如需协助，请通过 [联系页面](https://developer.inhand.com/contact/) 提交日志。

## 资源下载 — Mo 62A {#resource-download}

### 硬件文件 {#resource-download--hardware-files}

| 资源 | 下载 |
| --- | --- |
| 规格书 | [Mo62A_datasheet_V1.6-20261218.pdf](https://developer.inhand.com/docs/downloads/hardware/mo62a/Mo62A_datasheet_V1.6-20261218.pdf) 2.2 MB |
| 用户手册（PDF） | [Mo62A_user_manual_V1.1.3-20261229.pdf](https://developer.inhand.com/docs/downloads/hardware/mo62a/Mo62A_user_manual_V1.1.3-20261229.pdf) 15.6 MB |
| 原理图 | [Mo62A_schematic_V1.1-20260504.pdf](https://developer.inhand.com/docs/downloads/hardware/mo62a/Mo62A_schematic_V1.1-20260504.pdf) 1.6 MB |
| 40 针排针引脚定义 | [Mo62A_pinout_V1.1-20261028.pdf](https://developer.inhand.com/docs/downloads/hardware/mo62a/Mo62A_pinout_V1.1-20261028.pdf) 78 KB<br>根据 Mo 62A 硬件接口指南及 V1.1 原理图第 17 页生成。 |
| 机械图（2D） | [Mo62A_mechanical_drawing_V1.0-20260409.pdf](https://developer.inhand.com/docs/downloads/hardware/mo62a/Mo62A_mechanical_drawing_V1.0-20260409.pdf) 410 KB |
| 机械图（DXF） | [Mo62A_2d_dxf_V1.1-20260504.zip](https://developer.inhand.com/docs/downloads/hardware/mo62a/Mo62A_2d_dxf_V1.1-20260504.zip) 110 KB<br>以毫米为单位的 PCB 顶层与底层布局（DXF R12），包含板框、焊盘、丝印、位号及钻孔。 |
| 3D模型（STEP） | [Mo62A_3d_model_V1.1-20261030.stp.zip](https://developer.inhand.com/docs/downloads/hardware/mo62a/Mo62A_3d_model_V1.1-20261030.stp.zip) 24.1 MB<br>ZIP 包内含 Mo_62A_P_MB_V11.stp（165,752,752 字节）。采用提供的 V1.1 装配模型，STEP 内容保持原样。 |
| 元件布局 | [Mo62A_component_placement_V1.1-20260504.pdf](https://developer.inhand.com/docs/downloads/hardware/mo62a/Mo62A_component_placement_V1.1-20260504.pdf) 251 KB |

各文件的 SHA-256 见 [SHA256SUMS.txt](https://developer.inhand.com/docs/downloads/hardware/mo62a/SHA256SUMS.txt)，可用 `sha256sum -c SHA256SUMS.txt --ignore-missing` 校验下载文件。已撤回的版本不再列出。

### 软件和源码 {#resource-download--software-and-source}

| 资源 | 下载 |
| --- | --- |
| 操作系统镜像 | [V1.1.3 →](https://developer.inhand.com/software/#os-images)<br>[mo62a-trixie-xfce-V1.1.3.img.xz](https://github.com/inhandnet/Mo62A/releases/download/V1.1.3/mo62a-trixie-xfce-V1.1.3.img.xz)<br>[SHA256SUMS](https://github.com/inhandnet/Mo62A/releases/download/V1.1.3/SHA256SUMS) · [发行说明和全部附件](https://github.com/inhandnet/Mo62A/releases/tag/V1.1.3) |
| mo-models | [板卡资源 →](https://developer.inhand.com/models/#mo-62a) |
| mo-tools | [板卡资源 →](https://developer.inhand.com/tools/#mo-62a) |
| mo-examples | [板卡资源 →](https://developer.inhand.com/examples/#mo-62a) |
| 源代码（SDK、BSP） | [github.com/inhandnet/Mo62A](https://github.com/inhandnet/Mo62A) |
| 认证 | [状态和文档 →](https://developer.inhand.com/hardware/#certifications) |

另见 [GitHub 上的发行说明](https://github.com/inhandnet/Mo62A/releases) 和 [版本对照表](#resource-download-version-map)。

CAD 预览以及图纸和模型用于生产时的限制见 [机械结构](#hardware-development-mechanical--downloads)。

### 发行说明 {#resource-download-release-notes}

请在 GitHub Releases 阅读 Mo62A 发行说明，并查看所选版本的附件。历史版本提供的附件可能不同，下载前请确认镜像与校验文件配套。本页提供上游发行说明链接。

- [GitHub 上的全部 Mo 62A 版本](https://github.com/inhandnet/Mo62A/releases) — 阅读发行说明并核对该版本提供的附件。
- [最新发行版](https://github.com/inhandnet/Mo62A/releases/tag/V1.1.3) — 本版网站收录的最新正式发行版。

### 版本对照表 {#resource-download-version-map}

本页是 Mo62A AI 教程的版本参考。模型编译器、板端 Python 环境、运行时库和固件均有各自的版本标识，版本号并不完全相同。

!!! warning "请勿跨无关版本拼装软件栈"
    完整部署必须遵循同一套经过验证的兼容性基准，包括 x86 TIDL 工具和运行时、模型计算图及编译产物、目标端运行时及执行提供程序库、C7x 固件，以及应用与视觉组件的集成。部分更新可能导致推理失败，即使每个软件包都能成功导入。请保留整套组件清单，仅列出顶层 Python 包版本并不够。参阅 [上游版本跟踪策略](#application-development-ai-toolchain--track-upstream-without-changing-the-deployment-baseline) 和 [受控升级顺序](#application-development-ai-toolchain--application-builds-and-upgrades)。

!!! info "检查范围"
    2026-10-21 的只读检查针对当时运行 V1.1.0 的开发环境。检查过程中没有重新刷板、安装软件包、运行 TI 目标端更新程序或重启远程处理器。该板已有开发改动，包括 [首个 NPU 演示](#getting-started-first-npu-demo--run-the-sample-video-no-camera-required) 中所述的视频解码器修复。因此这份清单与未经修改的 V1.1.0 发行镜像可能不同，也不保证后续所有镜像都兼容。

2026-10-23 的只读复查确认镜像构建字段、内核、Python 模块版本和执行提供程序、选用的 C7x 固件摘要均与前次一致。本次未重跑模型推理，六个文件与归档的对照仍沿用此前结果。

#### 目标端实测版本 {#resource-download-version-map--measured-target-versions}

| 组件 | 板上观察结果 | 依据与限制 |
| --- | --- | --- |
| 镜像标识 | V1.1.0 | `mo-version` 显示的构建字段为 `2026-08-19`，该字段不代表发行日期 |
| 操作系统与内核 | Debian 13 / Linux 6.12.35 | 取自正在运行的系统，使用的根文件系统不同于 TI EVM |
| 板端 Python | 3.13.5 | `python3 --version`，与 x86 编译器使用的 Python 3.10 不同 |
| TI ONNX Runtime（Python） | 1.23.0 | 导入的模块提供 TI 执行、编译及 CPU 执行提供程序 |
| TI ONNX Runtime（C/C++） | 1.23.0 | 通过 `OrtGetApiBase` 查询，应用实际解析到的库指向此构建版本 |
| TFLite Runtime（Python） | 2.12.1 | 取自已导入的模块，与 TI 主机配置中列出的 2.12.0 wheel 包不同 |
| TVM（Python） | 0.18.0 | 已验证导入，本次检查未新增 TVM 推理结果 |
| Neo-AI DLR（Python） | 1.13.0 | 已验证导入，该模块与 TVM 模块分别有独立版本 |
| 原生 TIDL-RT Python 包 | 未安装 | 未找到 `tidlruntime` 模块。即使目标端已有原生库，该包也不会自动安装 |
| NumPy | 2.2.4 | 取自已导入的模块，请勿在该系统上强制安装 TI 参考环境的 NumPy 版本 |
| OpenCV | 4.10.0 | Python 导入结果与 C++ 的 `pkg-config` 一致 |
| GStreamer | 1.26.2 | 可执行程序和开发包均报告此版本 |
| TI GStreamer 插件 | 0.7.0 | 该版本取自 `ti` 和 `tiovx` 的版本字段，与 Processor SDK 及 TIDL 的版本号无关 |
| V4L2 GStreamer 插件 | 1.26.2 | 包含开发补丁的构建版本，仅凭版本字符串无法判断是否包含解码器修复 |
| C7x 固件和目标端 TIDL 库 | 与 `11_02_17_00` 的 AM62A `edgeai/11_1` 一致 | 所选固件文件和五个库的 SHA-256 与 TI 对应归档内的文件一致，详见下文 |
| Vision Apps 库 | 文件名后缀为 `11.1.0` | 文件内容与该 TIDL 补丁中 AM62A 库归档的对应文件逐字节一致，11.1.0 并非 TIDL 发行版本号 |
| Edge AI 应用与 C++ SDK | 本地集成的应用和静态库 | 尚未建立完整且固定的源码版本清单，请勿根据安装程序默认值或库文件名推断 |

[![V1.1.0 板端实际导入结果为 Python 3.13.5、ONNX Runtime 1.23.0、TFLite 2.12.1、TVM 0.18.0、DLR 1.13.0，未找到 tidlruntime。C 库 API 也报告 1.23.0](images/mo62a-manual-64e38ad6a2aeee43.png)](images/mo62a-manual-64e38ad6a2aeee43.png)

当前 CMake SDK 文件中仍有一条旧注释提到 ONNX Runtime 1.15。实际解析到的库及其版本 API 均报告 1.23.0，旧注释无法作为运行时版本的依据。同样，应用安装脚本默认使用 `EDGEAI_APP_STACK_11_01_00_00`，但不能据此断言所有已安装的应用和插件都从该标签下未经修改的源码构建。SDK 的静态库及插件摘要保留在 [板端原始清单](https://developer.inhand.com/docs/downloads/ai/mo62a-v110-stack-inventory.json) 中。

#### 主机工具使用独立环境 {#resource-download-version-map--host-tools-are-a-separate-environment}

| 物品 | 锁定的主机版本或参考值 | 与 Mo62A 的关系 |
| --- | --- | --- |
| TI 基础兼容性 | AM62A SDK 11.01.07.05 | 这是兼容性基准，不能据此认定 Mo OS 使用未经修改的 SDK 镜像 |
| 模型编译器仓库 | `edgeai-tidl-tools` 的标签 `11_02_17_00` | 请锁定下方记录的仓库提交 |
| 编译器二进制发行版 | `11.02.17.00` | 适用于 AM62A 的 CPU 工具，`version.txt` 报告 `REL.TIDL.11.02.17.00` 和二进制文件对应的源码提交 |
| x86 配置所用的 Python | 3.10 | 锁定的配置脚本对主机的要求，请勿替换板端 Python 3.13.5 |
| TI 参考运行时 | ONNX Runtime 1.23.0, TFLite 2.12.0, TVM 0.18.0 | 这些版本与 Debian 板端安装包的实际清单并不完全相同 |

所查编译器仓库的提交为

```text
d2be7203e5680298d7f54bcbd38e299d1bc22bfd
```

上游为官方 [TI 仓库](https://github.com/TexasInstruments/edgeai-tidl-tools)。此处锁定了具体快照，不要求跟随最新版本。本次测量的 ONNX 流程采用 TIDL `11_02_17_00`、TI ONNX Runtime 1.23.0，以及同一 TIDL 发行版中的 AM62A `edgeai/11_1` 目标端固件和库。SDK 兼容性目录 `11_1` 和 Vision Apps 文件名 `11.1.0` 并不表明它们与 TIDL `11.02.17.00` 意外错配。请校验归档来源和摘要，切勿为了统一版本号而改名或替换组件。

TI 的 [指定版本的兼容性表](https://github.com/TexasInstruments/edgeai-tidl-tools/blob/11_02_17_00/docs/sdk_version_compatibility_table.md) 将 `11_02_17_00` 列为面向 AM62A SDK 11.01.07.05 的向后兼容补丁。[目标端配置脚本](https://github.com/TexasInstruments/edgeai-tidl-tools/blob/11_02_17_00/scripts/setup/update_target.sh) 选择 AM62A `edgeai/11_1` 固件、库及参考 OSRT 软件包。请勿用其中的 Python wheel 和 NumPy 安装步骤覆盖本板 Debian 与 Python 3.13 的集成环境。

TFLite 2.12.0 和 2.12.1 确有差异。主次版本号一致或模块成功导入都无法证明委托后端的 ABI 兼容性及模型正确性。判断 TFLite 流程可用前，请先验证具体模型。对 TVM 和 DLR，也应分开看待安装与推理验证。已发布的 [ONNX Python 和 C++ 冒烟测试](#application-development-ai-inference-apis) 仅覆盖其中注明的模型和流程。

#### 固件与库的来源 {#resource-download-version-map--firmware-and-library-provenance}

C7x 运行时使用的固件名为 `am62a-c71_0-fw`。在本安装环境中，`/lib/firmware/am62a-c71_0-fw` 实际指向 `/opt/ti/firmware/am62a-c71_0-fw`。仅检查其他位置名称相似的文件可能选错镜像。

[![实测的 GStreamer 和 TI 插件版本字段、C7x 运行状态、所选固件符号链接和完整 SHA-256 摘要](images/mo62a-manual-9ae31b901127ce24.png)](images/mo62a-manual-9ae31b901127ce24.png)

选定的 C7x 文件和以下五个已安装的库与 TI 的 [固件归档](https://software-dl.ti.com/jacinto7/esd/tidl-tools/11_02_17_00/FIRMWARES/AM62A/edgeai/11_1/firmware.tar.gz) 和 [目标端库归档](https://software-dl.ti.com/jacinto7/esd/tidl-tools/11_02_17_00/FIRMWARES/AM62A/edgeai/11_1/tidl_lib.tar.gz) 中对应的文件一致。

- `libtidl_onnxrt_EP.so.1.0`
- `libtidl_tfl_delegate.so.1.0`
- `libtidlrt_EP.so.1.0`
- `libvx_tidl_rt.so.1.0`
- `libtivision_apps.so.11.1.0`

下载 [六个文件的对照结果、来源网址及完整 SHA-256 摘要](https://developer.inhand.com/docs/downloads/ai/mo62a-v110-ti-binary-comparison.json)。归档在主机上检查，未安装到板端。该对照只确认了磁盘上所选文件的身份，未比对驻留内存中的固件字节，也未验证全部固件组件、驱动或模型。

#### 在自己的板上复查 {#resource-download-version-map--repeat-the-checks-on-your-board}

以下只读清单命令请在 Mo62A 上执行，勿在 x86 编译器环境中运行。

```bash
mo-version
uname -r
python3 --version
python3 - <<'PY'
import importlib
import importlib.util
for name in ('onnxruntime', 'tflite_runtime', 'tvm', 'dlr', 'cv2', 'numpy'):
    try:
        module = importlib.import_module(name)
        print(name, getattr(module, '__version__', 'unreported'), module.__file__)
    except Exception as error:
        print(name, type(error).__name__, str(error))
print('tidlruntime installed:', importlib.util.find_spec('tidlruntime') is not None)
import onnxruntime as ort
print('providers:', ort.get_available_providers())
PY
gst-launch-1.0 --version
gst-inspect-1.0 tiovx
gst-inspect-1.0 ti
readlink -f /lib/firmware/am62a-c71_0-fw
sha256sum /lib/firmware/am62a-c71_0-fw
ldd /usr/local/bin/app_edgeai
```

除版本外还要检查所导入模块的路径，虚拟环境或用户安装的 wheel 包可能优先于系统包加载。仅凭 Python 发行包元数据缺失无法断定厂商安装的模块不存在。同样，看到 `TIDLExecutionProvider` 也不能证明某个计算图已全部卸载到加速器。

请随部署记录保留确切的源码版本、镜像摘要、目标端库和固件摘要、模型包及应用配置。请勿仅为统一版本字符串而升级或降级板端软件。确需调整软件栈时，请按 [搭建工具链](#application-development-ai-toolchain) 操作，并重新验证正确性、精度和稳定性，再执行 [性能检查](#application-development-ai-benchmarks)。
