# Core67 快速入门 {#core67-document}

Core67 · Core67-EVM · 固件 V1.0.0 · 文档修订版 V1.0

[Core67 用户手册](../用户手册/Core67用户手册_V1.0.md)

## 快速入门 {#core67-getting-started}

本节介绍从拆开 Core67-EVK 包装到登录系统的全过程。先准备硬件，用 SD 卡将 Debian 13 安装到 eMMC，然后连接板卡，设置自己的密码，并通过串口控制台或 SSH 登录。下方各页按此顺序排列。

- [准备工作](#core67-getting-started-preparation)
- [安装操作系统](#core67-getting-started-install-os)
- [首次启动](#core67-getting-started-first-boot)
- [后续步骤](#core67-getting-started-next-steps)

## 准备工作 {#core67-getting-started-preparation}

本页列出设置 Core67-EVK 前需要准备的物品。套件中的 Core67 核心板已安装在 Core67-EVM 评估板上。

### 必备物品 {#core67-getting-started-preparation--required-items}

| 物品 | 说明 |
| --- | --- |
| Core67-EVK | 装有 Core67 核心板的 Core67-EVM 评估板 |
| 12 V 直流电源 | 接到直流电源插座 J1，中心触点为正极。原理图规定的电源规格为 12 V、1.5 A。 |
| USB 转串口适配器 | 信号电平为 3.3 V，用于连接调试串口 J4 |
| 3 根跳线 | 用于连接串口控制台 |
| 网线 | 还需准备一个能通过 DHCP 分配地址的网络 |
| 计算机 | 配有串口终端和 SSH 客户端 |
| microSD 卡 | 仅在安装或恢复操作系统时需要，容量至少为 1 GB。请参阅[选择存储卡](#core67-getting-started-preparation--choosing-a-card)。 |

### 连接与访问 {#core67-getting-started-preparation--connections-and-access}

系统在首次启动时自动完成初始化，无需连接串口控制台，也无需重启。初始账号为 `debian`，密码见[首次登录说明](https://developer.inhand.com/docs/core67/getting-started/first-boot/#set-the-first-password)。首次登录时，系统会要求设置新密码。请参阅[首次启动](#core67-getting-started-first-boot)。

| 方式 | 适用情况 | 说明 |
| --- | --- | --- |
| 串口控制台 | 推荐使用，可查看安装程序和启动信息。通过 SSH 登录时无需连接串口控制台。 | 将 USB 转串口适配器接到 3 针排针 J4。串口参数为 115200 波特、8 个数据位、无校验、1 个停止位（8N1），关闭流控。接线方法见[首次启动](#core67-getting-started-first-boot)。 |
| SSH | 首次登录即可使用。请用初始密码登录，并按提示修改密码。 | 用户名为 `debian`。第一个以太网接口（J8）通过 DHCP 获取地址。请在串口控制台上使用 `ip -br address` 查看地址，具体步骤见[首次启动](#core67-getting-started-first-boot)。核心板的第二个以太网接口连接一台带 5 个 RJ45 插座（J9、J10）的交换机，固定地址为 `192.168.4.100`，可用网线直连计算机。 |

### 可选配件 {#core67-getting-started-preparation--optional-accessories}

仅在需要使用相应功能时准备以下配件。

| 配件 | 说明 |
| --- | --- |
| 显示屏 | LVDS 屏接到 40 针 FPC 连接器 J5 或 J6，MIPI DSI 屏接到 JP1。默认软件驱动接在 J5 上的 1024 × 600 显示屏。请参阅[显示与音频](https://developer.inhand.com/docs/core67/core-os/display-and-audio/)。 |
| 摄像头 | MIPI CSI-2 摄像头接到 JP2 至 JP5 中的一个 22 针 FPC 连接器 |
| 耳麦 | 接到 3.5 mm 耳麦插孔 J7 |
| USB 设备 | 接到 USB 3.0 Type-A 主机接口 USB1 |
| Wi-Fi 天线 | 接到 EVM 上的 SMA 连接器 CON1 |
| 蜂窝通信模块和 SIM 卡 | 4G 模块插入 Mini PCIe 插槽 U51。该插槽仅连接 USB 2.0 和 SIM 信号，不支持 PCI Express 卡。SIM 卡插入 Micro SIM 卡槽 U52。请参阅[网络](https://developer.inhand.com/docs/core67/core-os/network/)。 |
| NVMe 硬盘 | 插入 M.2 Key M 插槽 U50 |

!!! note "说明"

    EVM 上的实时时钟没有备用电池。断电后，板卡会以固件构建时间作为启动时的系统时间，联网后再通过网络校时。


### 选择存储卡 {#core67-getting-started-preparation--choosing-a-card}

只有按[安装操作系统](#core67-getting-started-install-os)中的步骤安装或恢复操作系统时，才需要 microSD 卡。请将卡插入 EVM 的 microSD 卡槽 U11。安装镜像要求卡的容量至少为 1 GB。

写入安装镜像会擦除整张存储卡，包括此前存放的所有文件。请先备份需要保留的数据。无需格式化存储卡，写入操作会替换卡上的全部内容。

## 安装操作系统 {#core67-getting-started-install-os}

Core67 将系统存储在 8 GB eMMC 上。安装或恢复系统时，请先将 SDFLASH 安装程序写入 microSD 卡，再插卡启动板卡。安装程序会核验板卡、写入目标和待写入的数据，随后将 Debian 13 镜像写入 eMMC，写入过程中会自动擦除 eMMC 用户区。

!!! warning "警告"

    写入镜像会擦除整张 microSD 卡。每次插着 SDFLASH 卡启动板卡时，安装程序还会直接擦除 eMMC 用户区，不会提示确认。请先备份数据，并妥善保管制作好的安装卡。


### 下载镜像 {#core67-getting-started-install-os--download-the-image}

请下载 `Core67-SDFLASH-V1.0.0-20261225.img.xz`，文件可在[资源下载页](https://developer.inhand.com/docs/core67/resource-download/)获取。通过 SD 卡安装系统只需这一个文件。校验值见同一页面的 `SHA256SUMS` 文件，[GitHub](https://github.com/inhandnet/Core67/releases) 上的发行说明也列出了这些校验值。固件、SDK 和镜像的版本对应关系见[版本对照表](https://developer.inhand.com/docs/core67/resource-download/version-map/)。如果还需要单独的 eMMC 镜像 `Core67-BURN-V1.0.0-20261225.img.xz`，请在资源下载页点击 **Release notes and all assets**（发行说明和全部文件），然后从 GitHub V1.0.0 发行页的 Assets 区域下载。

发布的镜像使用 TI 公开的 `custMpk` 开发密钥签名，供评估和开发使用。产品出货前，请使用自己的签名密钥构建镜像，具体步骤见[安全启动与签名密钥](https://developer.inhand.com/docs/core67/low-level-development/secure-boot/)。

### 校验下载的文件 {#core67-getting-started-install-os--check-the-download}

**1.** 打开所下载版本的发行页，查找镜像的 SHA-256 校验值，也可以查看 `SHA256SUMS` 文件。
**2.** 在计算机上计算校验值。Linux 或 macOS 用户请执行以下命令。

```bash
sha256sum Core67-SDFLASH-V1.0.0-20261225.img.xz
```

Windows 用户请在 PowerShell 或命令提示符中执行以下命令。

```bash
certutil -hashfile Core67-SDFLASH-V1.0.0-20261225.img.xz SHA256
```

**3.** 比较两个校验值。如果不一致，请重新下载镜像。

### 使用 Armbian Imager 写入镜像 {#core67-getting-started-install-os--write-the-image-with-armbian-imager}

推荐使用此方法。请从 [imager.armbian.com](https://imager.armbian.com/) 下载并安装 Armbian Imager。计算机还需要配备 microSD 读卡器。

**1.** 打开 Armbian Imager，点击左下角的 **Use Custom Image**（使用自定义镜像）。选择下载的镜像文件，然后点击 **Open**（打开）。

![在 Armbian Imager 中点击 Use Custom Image 并选择镜像文件](images/armbian-imager-1-select-the-image-3a95.webp)

**2.** 在存储设备列表中选择 microSD 卡。核对设备名称和容量，以免误擦其他驱动器。

![在 Armbian Imager 中选择 microSD 卡](images/armbian-imager-2-select-the-card-d43a.webp)

**3.** 核对 **Confirm Selection**（确认选择）下方的摘要，然后点击 **Erase & Flash**（擦除并写入）。写入和校验镜像期间，请保持卡片连接。出现 **Flash complete!**（写入完成）后，点击 **Done**（完成）。

![使用 Armbian Imager 写入镜像并等待完成](images/armbian-imager-3-write-the-card-94fb.webp)

**4.** 从读卡器中取出卡片。

### 在 Linux 命令行中写入镜像 {#core67-getting-started-install-os--write-the-image-from-the-linux-command-line}

也可以在 Linux 终端中写卡。写入操作会擦除整张卡。

**1.** 插入卡片并确认设备名。对比插卡前后以下命令的输出。

```bash
lsblk -o NAME,SIZE,MODEL,TRAN,MOUNTPOINTS
```

**2.** 卸载卡片。将 `/dev/sdX` 替换为整张卡的设备名，请勿使用分区名。如果卡片尚未挂载，`umount` 会报错，可以忽略。

```bash
sudo umount /dev/sdX?*
```

**3.** 写入镜像。

```bash
xz -dc Core67-SDFLASH-V1.0.0-20261225.img.xz | sudo dd of=/dev/sdX bs=4M conv=fsync status=progress
sync
```

**4.** 取出卡片。

### 可选操作：修改卡上的设置 {#core67-getting-started-install-os--optional-change-the-settings-on-the-card}

完成写入后，重新插入卡片，在计算机上打开 `SDFLASH` 驱动器。用文本编辑器打开并修改已有的 `sysconfig.txt` 文件。该文件包含用户名、密码、SSH 公钥、主机名和时区。保留原文件名，然后安全弹出卡片。

安装程序会将此文件复制到新系统。首次启动后，系统会删除该文件。卡上仍有一份副本，因此在存放或转交卡片前，请删除卡上的密码。

如果文件中存在错误，系统会使用默认设置。错误信息只会显示在串口控制台上。

### 在板卡上安装系统 {#core67-getting-started-install-os--install-on-the-board}

按[首次启动](#core67-getting-started-first-boot)中的说明连接串口控制台，保持连接以查看安装进度。请先按上文所述完成写卡和校验。根据 eMMC 的状态，板卡可能只能从这张卡启动。

**1.** 断开 12 V 电源。
**2.** 将 SDFLASH 卡插入 microSD 卡槽 U11。
**3.** 重新接通电源。板卡会以下列三种方式之一启动安装程序。

| 情况 | 板卡行为 | 串口控制台输出 |
| --- | --- | --- |
| eMMC 中已有 A/B 引导程序 | U-Boot 检测到卡片，检查并验证 `flasher.itb`，然后启动烧录程序。 | `startup: boot medium eMMC (mmc0)`、`startup: checking SD for flasher.itb`、`startup: SDFLASH card; starting the flasher` |
| eMMC 为空 | 启动 ROM 通过备用启动模式从 SD 卡启动。 | `Trying to boot from MMC2`、`startup: boot medium SD card (mmc1)`、`startup: SDFLASH card; starting the flasher` |
| 强制从 SD 卡启动 | 当 eMMC 中的引导程序不检查 SD 卡时，需要使用此方式。请按相应板卡版本的硬件说明短接启动触点，并在板卡恢复正常启动前解除短接。串口控制台显示的 SD 卡启动信息与 eMMC 为空时相同。 | `Trying to boot from MMC2`、`startup: boot medium SD card (mmc1)` |

接下来，串口控制台会显示安装程序的运行过程。

**输出示例**

```text
SDFLASH [1s]: V1.0.0: started; feeding the watchdog
SDFLASH [1s]: checking Core67-BURN-V1.0.0-20261225.img.xz
SDFLASH [16s]: erasing the eMMC (discard and sanitize)
SDFLASH [17s]: writing 432 MiB to the eMMC, the first 16 MiB last
SDFLASH [25s]: written 80 / 432 MiB
SDFLASH [36s]: written 144 / 432 MiB
SDFLASH [47s]: written 208 / 432 MiB
SDFLASH [57s]: written 272 / 432 MiB
SDFLASH [63s]: written 336 / 432 MiB
SDFLASH [65s]: written 400 / 432 MiB
SDFLASH [66s]: written 432 / 432 MiB
SDFLASH [67s]: verifying
SDFLASH [79s]: writing the first 16 MiB (makes the eMMC bootable)
SDFLASH [80s]: settings from sysconfig.txt copied
SDFLASH [80s]: done: V1.0.0 written to the eMMC; remove the SD card to restart
SDFLASH [110s]: waiting for the SD card to be removed
SDFLASH [140s]: waiting for the SD card to be removed
SDFLASH [170s]: waiting for the SD card to be removed
SDFLASH [200s]: waiting for the SD card to be removed
SDFLASH [230s]: waiting for the SD card to be removed
SDFLASH [260s]: waiting for the SD card to be removed
SDFLASH [290s]: waiting for the SD card to be removed
SDFLASH [321s]: waiting for the SD card to be removed
SDFLASH [351s]: waiting for the SD card to be removed
SDFLASH [381s]: waiting for the SD card to be removed
SDFLASH [411s]: waiting for the SD card to be removed
SDFLASH [441s]: waiting for the SD card to be removed
SDFLASH [471s]: waiting for the SD card to be removed
SDFLASH [501s]: waiting for the SD card to be removed
SDFLASH [531s]: waiting for the SD card to be removed
SDFLASH [562s]: waiting for the SD card to be removed
SDFLASH [577s]: SD card removed; restarting from the eMMC
```

**4.** 保持供电，直到出现含有 `done:` 的这一行，即 `SDFLASH [80s]: done: V1.0.0 written to the eMMC; remove the SD card to restart`。在我们的板卡上，写入 432 MiB 镜像约需 80 秒。
**5.** 取出卡片。板卡会等待卡片移除，然后自动从 eMMC 重新启动。串口控制台会显示 `SD card removed; restarting from the eMMC`。

如果仍在输出 `SDFLASH ...` 消息，请勿断电。

!!! warning "警告"

    如果 eMMC 中的引导程序在检查 SD 卡之前就停止运行，即使已经插卡，串口控制台也可能没有任何输出。此时请勿执行任何擦除操作。请核对核心板的硬件版本，并联系技术支持获取适用于该版本的 SD 卡恢复步骤。


安装程序只使用核心板上的硬件，因此显示的型号是 `InHand Core67 (core only)`。安装完成后，系统显示的型号为 `InHand Core67 on Core67-EVM`。

### 检查安装结果 {#core67-getting-started-install-os--check-the-result}

重新启动后，等待出现登录提示，然后按[首次启动](#core67-getting-started-first-boot)中的说明登录。板卡从 eMMC 启动时，串口控制台会显示 `startup: boot medium eMMC (mmc0)`。接着检查核心板和底板的型号。

**在开发板上执行**

```bash
cat /proc/device-tree/model
```

**输出示例**

```text
InHand Core67 on Core67-EVM
```

检查已安装的版本。

**在开发板上执行**

```bash
cat /etc/som-release
```

完成本次安装后，该文件会列出 `SOM_VERSION=V1.0.0`、构建时间和 `SOM_LAYOUT=ab1`。

然后检查板卡是否正在运行 A/B 布局中的 A 槽。

**在开发板上执行**

```bash
rauc status
```

全新安装后，可以看到 `Booted from: rootfs.0 (A)`，其中 A 槽位于 `boot status: good`。首次更新前，B 槽保持为空。完整输出及其含义见[系统更新](https://developer.inhand.com/docs/core67/system-configuration/system-updates/#check-the-active-version)。

### 安装失败时的排查方法 {#core67-getting-started-install-os--if-the-installation-fails}

| 现象 | 处理方法 |
| --- | --- |
| 板卡启动了旧系统，始终没有出现烧录程序的相关信息 | 如果板卡已在运行此 A/B 系统，请检查卡片是否插到位，并确认已用下载的文件将 SDFLASH 镜像写入卡中。在串口输出中查找 `startup: SDFLASH card; starting the flasher`。如果 eMMC 中运行的是其他固件，且其引导程序不检查 SD 卡，请按[在板卡上安装系统](#core67-getting-started-install-os--install-on-the-board)中的说明强制从 SD 卡启动。 |
| 串口输出中出现 `SDFLASH card not used` | 安装程序签名未通过验证，板卡继续从 eMMC 启动。请用下载的镜像重新写卡。 |
| 安装过程中板卡自动重启 | 如果板卡从 SD 卡启动，但烧录程序未能启动，U-Boot 会等待 30 秒后重启板卡。请检查卡中是否已写入下载的镜像，然后从[在板卡上安装系统](#core67-getting-started-install-os--install-on-the-board)开始重新操作。 |
| 安装在出现 `done:` 所在行之前停止 | 如果仍在输出 `SDFLASH ...` 消息，请保持供电，不要拔卡。如果板卡曾经断电，请从[在板卡上安装系统](#core67-getting-started-install-os--install-on-the-board)开始重新操作。 |
| 串口控制台没有输出 | 检查 12 V 电源、RX 和 TX 是否交叉连接、GND 是否接好，以及串口参数是否为 115200、8N1。如果 eMMC 中的引导程序在检查 SD 卡前就停止运行，即使插卡，控制台也可能没有输出。请参阅[在板卡上安装系统](#core67-getting-started-install-os--install-on-the-board)中的注意事项，并联系技术支持获取 SD 卡恢复步骤。 |
| 重启后新系统没有启动 | 确认 SDFLASH 卡已从卡槽中取出，再将板卡断电后重新上电。如果安装卡仍插在卡槽中，下次启动时会擦除 eMMC。 |

## 首次启动 {#core67-getting-started-first-boot}

本页介绍如何首次启动 Core67-EVK，包括连接板卡、首次登录和设置自己的密码。请备齐[准备工作](#core67-getting-started-preparation)中列出的物品，包括套件、12 V 电源、带跳线的 USB 转串口适配器、网线和计算机。如果板卡尚未安装系统，请先按[安装操作系统](#core67-getting-started-install-os)中的步骤操作。

### 连接板卡 {#core67-getting-started-first-boot--connect-the-board}

保持电源断开。将适配器接到 EVM 的 3 针排针 J4。排针上标有 RX、TX 和 GND。两根数据线需要交叉连接，具体接法见下表。

| 板上 J4 | 适配器 |
| --- | --- |
| RX（引脚 1） | TX |
| TX（引脚 2） | RX |
| GND（引脚 3） | GND |

![将 3.3 V USB-UART 适配器连接到 Core67-EVM 的调试串口 J4](images/core67-j4-crossed-d0af.webp)


打开串口终端，选择适配器对应的串口，将波特率设为 115200，数据格式设为 8N1，关闭流控。系统控制台为 `ttyS2`。终端程序的安装和使用方法见[串口控制台](https://developer.inhand.com/docs/core67/low-level-development/serial-console/#open-a-terminal)。

将网线接到千兆 RJ45 网口 J8。Linux 将该网口命名为 `end0`，通过 DHCP 获取地址。核心板的第二个以太网接口连接一台带 5 个 RJ45 插座（J9、J10）的交换机，固定地址为 `192.168.4.100`，可用网线直连计算机。

### 上电 {#core67-getting-started-first-boot--power-on}

接通电源前，请先取出 SDFLASH 安装卡。

!!! warning "警告"

    如果启动板卡时插着 SDFLASH 卡，安装程序会擦除 eMMC。


将 12 V 电源接到直流电源插座 J1。串口终端会显示启动信息。

系统会在启动时自动完成初始化。串口控制台会显示初始化进度和 SSH 主机密钥的生成过程，最后显示以下内容。

```text
You will be asked for a new password at the first login.
256 <fingerprint> root@core67 (ED25519)

Setup complete. Starting the system. Log in as debian on this console or over SSH.
```

记下 ED25519 密钥的指纹，首次通过 SSH 连接时需要核对。

等待登录提示出现。内核消息有时会和登录提示出现在同一行，如果看不清提示，请按回车键。

```text
core67 login:
```

### 首次设置密码 {#core67-getting-started-first-boot--set-the-first-password}

初始账号为 `debian`，初始密码见[首次登录说明](https://developer.inhand.com/docs/core67/getting-started/first-boot/#set-the-first-password)。首次通过串口控制台或 SSH 登录时，系统会要求设置新密码。改完密码后才能进入 shell。

**1.** 在登录提示符后输入 `debian`。
**2.** 输入初始密码（见[首次登录说明](https://developer.inhand.com/docs/core67/getting-started/first-boot/#set-the-first-password)）。系统会再次要求输入当前密码。
**3.** 再输入一次初始密码。
**4.** 输入新密码。密码至少需要 12 个字符，并且至少涵盖小写字母、大写字母、数字和符号中的三类。输入时屏幕不会显示字符。
**5.** 再输入一次新密码。

如果通过 SSH 登录，修改密码后连接会断开。请用新密码重新连接。下图展示了串口控制台上的完整操作过程。

![首次通过串口控制台登录，按要求修改密码，然后用新密码再次登录](images/core67-first-login-password-9fa1.webp)

!!! warning "警告"

    初始密码是公开的，首个登录的人可以设置新密码。请在直连或可信网络环境下完成首次登录，也可以在安装前通过 `sysconfig.txt` 中设置自己的密码，具体步骤见[安装操作系统](#core67-getting-started-install-os)。


### 登录 {#core67-getting-started-first-boot--log-in}

#### 通过串口控制台登录 {#core67-getting-started-first-boot--on-the-serial-console}

在 `core67 login:` 提示符后输入 `debian` 和密码，即可以 `debian@core67` 身份进入 shell。首次登录时，须先按上文所述修改密码。

#### 通过 SSH 登录 {#core67-getting-started-first-boot--with-ssh}

在计算机上执行以下命令，将 `BOARD_IP` 替换为 `end0` 的 IP 地址。

```bash
ssh debian@BOARD_IP
```

要查看该地址，请在串口控制台执行以下命令。

**在开发板上执行**

```bash
ip -br address
```

`end0` 所在行显示 IP 地址和子网掩码。首次连接时，请将主机密钥指纹与串口控制台上显示的指纹核对，确认一致后输入 `yes`。首次登录时，系统会要求先修改密码才能进入 shell。如果通过 SSH 登录，修改密码后连接会断开，请用新密码重新登录。

#### 没有路由器时登录 {#core67-getting-started-first-boot--without-a-router}

用网线将第二个以太网接口（J9 或 J10）直接连接到计算机。为计算机设置一个与 `192.168.4.100` 同网段且未被占用的地址，然后执行以下命令。

```bash
ssh debian@192.168.4.100
```

### 检查配置 {#core67-getting-started-first-boot--check-your-setup}

查看系统当前运行在哪款核心板和底板上。

**在开发板上执行**

```bash
cat /proc/device-tree/model
```

**输出示例**

```text
InHand Core67 on Core67-EVM
```

查看网络设备。

**在开发板上执行**

```bash
nmcli device status
```

**输出示例**

```text
DEVICE   TYPE      STATE                   CONNECTION
end0     ethernet  connected               primary
end1     ethernet  connected               direct
ttyUSB5  gsm       connected               cellular
lo       loopback  connected (externally)  lo
ppp0     ppp       disconnected            --
wlan0    wifi      disconnected            --
can0     can       unmanaged               --
can1     can       unmanaged               --
can2     can       unmanaged               --
can3     can       unmanaged               --
can4     can       unmanaged               --
can5     can       unmanaged               --
```

### 故障排查 {#core67-getting-started-first-boot--if-something-goes-wrong}

| 现象 | 处理方法 |
| --- | --- |
| 串口终端没有任何输出 | 检查 12 V 电源、RX 和 TX 是否交叉连接、GND 是否接好，以及串口参数是否为 115200、8N1。 |
| 能看到输出，但无法输入 | 将适配器的 TX 接到板卡的 RX，并关闭流控。 |
| 系统再次要求输入当前密码 | 再输入一次初始密码（见[首次登录说明](https://developer.inhand.com/docs/core67/getting-started/first-boot/#set-the-first-password)），然后设置新密码。 |
| 新密码被拒绝 | 密码至少需要 12 个字符，并且至少涵盖小写字母、大写字母、数字和符号中的三类。 |
| 修改密码后 SSH 立即断开 | 这是正常现象。请重新连接并用新密码登录。 |
| SSH 完全无法连接 | 检查 `end0` 的 IP 地址，或使用第二个以太网接口的固定地址 `192.168.4.100`。 |
| 启动信息中出现 `RTC lost power, using firmware build time until synchronized` | 断电后，请等待系统通过网络校时。EVM 的实时时钟没有备用电池。 |

## 后续步骤 {#core67-getting-started-next-steps}

现在，Core67-EVK 已能启动 Debian 13，你也可以登录系统了。请根据项目需要选择下一步要做的事。

### 选择下一项任务 {#core67-getting-started-next-steps--choose-your-next-task}

| 任务 | 从这里开始 |
| --- | --- |
| 配置以太网、Wi-Fi 或蜂窝网络 | [网络](https://developer.inhand.com/docs/core67/core-os/network/)介绍网络配置。第一个以太网接口默认使用 DHCP，第二个接口（J9 和 J10 所接的交换机）的固定地址为 192.168.4.100/24。 |
| 使用显示屏、摄像头或耳麦 | [显示与音频](https://developer.inhand.com/docs/core67/core-os/display-and-audio/)介绍相关配置。默认软件驱动接在 LVDS 接口 J5 上的 1024 × 600 显示屏。 |
| 在容器中运行应用 | 参阅[容器](https://developer.inhand.com/docs/core67/application-deployment/containers/)。系统预装了 Docker。 |
| 使用 CAN、RS-485、GPIO 等接口 | 参阅 [GPIO 与外设](https://developer.inhand.com/docs/core67/application-development/gpio-and-peripherals/)。接线前请核对接口位置和引脚定义。 |
| 查阅完整的核心板规格 | [概述与规格](https://developer.inhand.com/docs/core67/hardware-development/overview/)介绍 Core67 核心板的处理器、内存、接口和连接器详情。 |
| 使用 SDK 构建固件 | [从源码构建](https://developer.inhand.com/docs/core67/low-level-development/build-from-source/)介绍如何构建启动固件、Linux 内核和系统镜像。 |
| 在实时核上运行固件 | 参阅[实时核](https://developer.inhand.com/docs/core67/real-time-cores/overview/)。AM6734 有三个 Cortex-R5F 内核，其中两个可运行用户固件。 |
| 为核心板设计底板 | 请从[硬件开发](https://developer.inhand.com/docs/core67/hardware-development/)的概述开始，然后阅读接口和机械结构页面。 |

### 核对当前版本 {#core67-getting-started-next-steps--check-the-version-you-run}

在规划更新或构建前，请先确认板卡当前运行的版本。`cat /etc/som-release` 会显示固件版本和分区布局。对照[版本对照表](https://developer.inhand.com/docs/core67/resource-download/version-map/)即可确定固件、SDK 和镜像的版本对应关系。

### 获取帮助 {#core67-getting-started-next-steps--get-help}

- 常见问题请见[常见问题解答](https://developer.inhand.com/docs/core67/faq/)。
- 查看某次发布所对应的固件、SDK 和镜像版本，请参阅[版本对照表](https://developer.inhand.com/docs/core67/resource-download/version-map/)。
- 联系技术支持时，请提供固件版本、操作步骤、预期结果和相关的串口控制台输出。分享前请删除密码和内部网络的详细信息。
