# Core67 用户手册 {#core67-document}

Core67 · Core67-EVM · 固件 V1.0.0 · 文档修订版 V1.0

## Core67 {#core67}

本文档介绍 Core67 核心板（SOM）和 Core67-EVM 评估板。请从[快速入门](#core67-getting-started)开始，准备套件、安装操作系统并首次登录。其他章节分别介绍 Core OS、系统配置、应用部署、应用开发、实时核、硬件开发和合规事项。下载文件和发行说明请见[资源下载页](#core67-resource-download)。

- [快速入门](#core67-getting-started)
- [Core OS](#core67-core-os)
- [系统配置](#core67-system-configuration)
- [应用部署](#core67-application-deployment)
- [应用开发](#core67-application-development)
- [实时核](#core67-real-time-cores)
- [硬件开发](#core67-hardware-development)
- [合规](#core67-compliance)
- [底层开发](#core67-low-level-development)
- [配件](#core67-accessories)
- [常见问题解答](#core67-faq)
- [资源下载](#core67-resource-download)

## 快速入门 {#core67-getting-started}

本节介绍从拆开 Core67-EVK 包装到登录系统的全过程。先准备硬件，用 SD 卡将 Debian 13 安装到 eMMC，然后连接板卡，设置自己的密码，并通过串口控制台或 SSH 登录。下方各页按此顺序排列。

- [准备工作](#core67-getting-started-preparation)
- [安装操作系统](#core67-getting-started-install-os)
- [首次启动](#core67-getting-started-first-boot)
- [后续步骤](#core67-getting-started-next-steps)

### 准备工作 {#core67-getting-started-preparation}

本页列出设置 Core67-EVK 前需要准备的物品。套件中的 Core67 核心板已安装在 Core67-EVM 评估板上。

#### 必备物品 {#core67-getting-started-preparation--required-items}

| 物品 | 说明 |
| --- | --- |
| Core67-EVK | 装有 Core67 核心板的 Core67-EVM 评估板 |
| 12 V 直流电源 | 接到直流电源插座 J1，中心触点为正极。原理图规定的电源规格为 12 V、1.5 A。 |
| USB 转串口适配器 | 信号电平为 3.3 V，用于连接调试串口 J4 |
| 3 根跳线 | 用于连接串口控制台 |
| 网线 | 还需准备一个能通过 DHCP 分配地址的网络 |
| 计算机 | 配有串口终端和 SSH 客户端 |
| microSD 卡 | 仅在安装或恢复操作系统时需要，容量至少为 1 GB。请参阅[选择存储卡](#core67-getting-started-preparation--choosing-a-card)。 |

#### 连接与访问 {#core67-getting-started-preparation--connections-and-access}

系统在首次启动时自动完成初始化，无需连接串口控制台，也无需重启。初始账号为 `debian`，密码见[首次登录说明](https://developer.inhand.com/docs/core67/getting-started/first-boot/#set-the-first-password)。首次登录时，系统会要求设置新密码。请参阅[首次启动](#core67-getting-started-first-boot)。

| 方式 | 适用情况 | 说明 |
| --- | --- | --- |
| 串口控制台 | 推荐使用，可查看安装程序和启动信息。通过 SSH 登录时无需连接串口控制台。 | 将 USB 转串口适配器接到 3 针排针 J4。串口参数为 115200 波特、8 个数据位、无校验、1 个停止位（8N1），关闭流控。接线方法见[首次启动](#core67-getting-started-first-boot)。 |
| SSH | 首次登录即可使用。请用初始密码登录，并按提示修改密码。 | 用户名为 `debian`。第一个以太网接口（J8）通过 DHCP 获取地址。请在串口控制台上使用 `ip -br address` 查看地址，具体步骤见[首次启动](#core67-getting-started-first-boot)。核心板的第二个以太网接口连接一台带 5 个 RJ45 插座（J9、J10）的交换机，固定地址为 `192.168.4.100`，可用网线直连计算机。 |

#### 可选配件 {#core67-getting-started-preparation--optional-accessories}

仅在需要使用相应功能时准备以下配件。

| 配件 | 说明 |
| --- | --- |
| 显示屏 | LVDS 屏接到 40 针 FPC 连接器 J5 或 J6，MIPI DSI 屏接到 JP1。默认软件驱动接在 J5 上的 1024 × 600 显示屏。请参阅[显示与音频](#core67-core-os-display-and-audio)。 |
| 摄像头 | MIPI CSI-2 摄像头接到 JP2 至 JP5 中的一个 22 针 FPC 连接器 |
| 耳麦 | 接到 3.5 mm 耳麦插孔 J7 |
| USB 设备 | 接到 USB 3.0 Type-A 主机接口 USB1 |
| Wi-Fi 天线 | 接到 EVM 上的 SMA 连接器 CON1 |
| 蜂窝通信模块和 SIM 卡 | 4G 模块插入 Mini PCIe 插槽 U51。该插槽仅连接 USB 2.0 和 SIM 信号，不支持 PCI Express 卡。SIM 卡插入 Micro SIM 卡槽 U52。请参阅[网络](#core67-core-os-network)。 |
| NVMe 硬盘 | 插入 M.2 Key M 插槽 U50 |

!!! note "说明"

    EVM 上的实时时钟没有备用电池。断电后，板卡会以固件构建时间作为启动时的系统时间，联网后再通过网络校时。


#### 选择存储卡 {#core67-getting-started-preparation--choosing-a-card}

只有按[安装操作系统](#core67-getting-started-install-os)中的步骤安装或恢复操作系统时，才需要 microSD 卡。请将卡插入 EVM 的 microSD 卡槽 U11。安装镜像要求卡的容量至少为 1 GB。

写入安装镜像会擦除整张存储卡，包括此前存放的所有文件。请先备份需要保留的数据。无需格式化存储卡，写入操作会替换卡上的全部内容。

### 安装操作系统 {#core67-getting-started-install-os}

Core67 将系统存储在 8 GB eMMC 上。安装或恢复系统时，请先将 SDFLASH 安装程序写入 microSD 卡，再插卡启动板卡。安装程序会核验板卡、写入目标和待写入的数据，随后将 Debian 13 镜像写入 eMMC，写入过程中会自动擦除 eMMC 用户区。

!!! warning "警告"

    写入镜像会擦除整张 microSD 卡。每次插着 SDFLASH 卡启动板卡时，安装程序还会直接擦除 eMMC 用户区，不会提示确认。请先备份数据，并妥善保管制作好的安装卡。


#### 下载镜像 {#core67-getting-started-install-os--download-the-image}

请下载 `Core67-SDFLASH-V1.0.0-20261225.img.xz`，文件可在[资源下载页](#core67-resource-download)获取。通过 SD 卡安装系统只需这一个文件。校验值见同一页面的 `SHA256SUMS` 文件，[GitHub](https://github.com/inhandnet/Core67/releases) 上的发行说明也列出了这些校验值。固件、SDK 和镜像的版本对应关系见[版本对照表](#core67-resource-download-version-map)。如果还需要单独的 eMMC 镜像 `Core67-BURN-V1.0.0-20261225.img.xz`，请在资源下载页点击 **Release notes and all assets**（发行说明和全部文件），然后从 GitHub V1.0.0 发行页的 Assets 区域下载。

发布的镜像使用 TI 公开的 `custMpk` 开发密钥签名，供评估和开发使用。产品出货前，请使用自己的签名密钥构建镜像，具体步骤见[安全启动与签名密钥](#core67-low-level-development-secure-boot)。

#### 校验下载的文件 {#core67-getting-started-install-os--check-the-download}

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

#### 使用 Armbian Imager 写入镜像 {#core67-getting-started-install-os--write-the-image-with-armbian-imager}

推荐使用此方法。请从 [imager.armbian.com](https://imager.armbian.com/) 下载并安装 Armbian Imager。计算机还需要配备 microSD 读卡器。

**1.** 打开 Armbian Imager，点击左下角的 **Use Custom Image**（使用自定义镜像）。选择下载的镜像文件，然后点击 **Open**（打开）。

![在 Armbian Imager 中点击 Use Custom Image 并选择镜像文件](images/armbian-imager-1-select-the-image-3a95.webp)

**2.** 在存储设备列表中选择 microSD 卡。核对设备名称和容量，以免误擦其他驱动器。

![在 Armbian Imager 中选择 microSD 卡](images/armbian-imager-2-select-the-card-d43a.webp)

**3.** 核对 **Confirm Selection**（确认选择）下方的摘要，然后点击 **Erase & Flash**（擦除并写入）。写入和校验镜像期间，请保持卡片连接。出现 **Flash complete!**（写入完成）后，点击 **Done**（完成）。

![使用 Armbian Imager 写入镜像并等待完成](images/armbian-imager-3-write-the-card-94fb.webp)

**4.** 从读卡器中取出卡片。

#### 在 Linux 命令行中写入镜像 {#core67-getting-started-install-os--write-the-image-from-the-linux-command-line}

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

#### 可选操作：修改卡上的设置 {#core67-getting-started-install-os--optional-change-the-settings-on-the-card}

完成写入后，重新插入卡片，在计算机上打开 `SDFLASH` 驱动器。用文本编辑器打开并修改已有的 `sysconfig.txt` 文件。该文件包含用户名、密码、SSH 公钥、主机名和时区。保留原文件名，然后安全弹出卡片。

安装程序会将此文件复制到新系统。首次启动后，系统会删除该文件。卡上仍有一份副本，因此在存放或转交卡片前，请删除卡上的密码。

如果文件中存在错误，系统会使用默认设置。错误信息只会显示在串口控制台上。

#### 在板卡上安装系统 {#core67-getting-started-install-os--install-on-the-board}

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

#### 检查安装结果 {#core67-getting-started-install-os--check-the-result}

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

全新安装后，可以看到 `Booted from: rootfs.0 (A)`，其中 A 槽位于 `boot status: good`。首次更新前，B 槽保持为空。完整输出及其含义见[系统更新](#core67-system-configuration-system-updates--check-the-active-version)。

#### 安装失败时的排查方法 {#core67-getting-started-install-os--if-the-installation-fails}

| 现象 | 处理方法 |
| --- | --- |
| 板卡启动了旧系统，始终没有出现烧录程序的相关信息 | 如果板卡已在运行此 A/B 系统，请检查卡片是否插到位，并确认已用下载的文件将 SDFLASH 镜像写入卡中。在串口输出中查找 `startup: SDFLASH card; starting the flasher`。如果 eMMC 中运行的是其他固件，且其引导程序不检查 SD 卡，请按[在板卡上安装系统](#core67-getting-started-install-os--install-on-the-board)中的说明强制从 SD 卡启动。 |
| 串口输出中出现 `SDFLASH card not used` | 安装程序签名未通过验证，板卡继续从 eMMC 启动。请用下载的镜像重新写卡。 |
| 安装过程中板卡自动重启 | 如果板卡从 SD 卡启动，但烧录程序未能启动，U-Boot 会等待 30 秒后重启板卡。请检查卡中是否已写入下载的镜像，然后从[在板卡上安装系统](#core67-getting-started-install-os--install-on-the-board)开始重新操作。 |
| 安装在出现 `done:` 所在行之前停止 | 如果仍在输出 `SDFLASH ...` 消息，请保持供电，不要拔卡。如果板卡曾经断电，请从[在板卡上安装系统](#core67-getting-started-install-os--install-on-the-board)开始重新操作。 |
| 串口控制台没有输出 | 检查 12 V 电源、RX 和 TX 是否交叉连接、GND 是否接好，以及串口参数是否为 115200、8N1。如果 eMMC 中的引导程序在检查 SD 卡前就停止运行，即使插卡，控制台也可能没有输出。请参阅[在板卡上安装系统](#core67-getting-started-install-os--install-on-the-board)中的注意事项，并联系技术支持获取 SD 卡恢复步骤。 |
| 重启后新系统没有启动 | 确认 SDFLASH 卡已从卡槽中取出，再将板卡断电后重新上电。如果安装卡仍插在卡槽中，下次启动时会擦除 eMMC。 |

### 首次启动 {#core67-getting-started-first-boot}

本页介绍如何首次启动 Core67-EVK，包括连接板卡、首次登录和设置自己的密码。请备齐[准备工作](#core67-getting-started-preparation)中列出的物品，包括套件、12 V 电源、带跳线的 USB 转串口适配器、网线和计算机。如果板卡尚未安装系统，请先按[安装操作系统](#core67-getting-started-install-os)中的步骤操作。

#### 连接板卡 {#core67-getting-started-first-boot--connect-the-board}

保持电源断开。将适配器接到 EVM 的 3 针排针 J4。排针上标有 RX、TX 和 GND。两根数据线需要交叉连接，具体接法见下表。

| 板上 J4 | 适配器 |
| --- | --- |
| RX（引脚 1） | TX |
| TX（引脚 2） | RX |
| GND（引脚 3） | GND |

![将 3.3 V USB-UART 适配器连接到 Core67-EVM 的调试串口 J4](images/core67-j4-crossed-d0af.webp)


打开串口终端，选择适配器对应的串口，将波特率设为 115200，数据格式设为 8N1，关闭流控。系统控制台为 `ttyS2`。终端程序的安装和使用方法见[串口控制台](#core67-low-level-development-serial-console--open-a-terminal)。

将网线接到千兆 RJ45 网口 J8。Linux 将该网口命名为 `end0`，通过 DHCP 获取地址。核心板的第二个以太网接口连接一台带 5 个 RJ45 插座（J9、J10）的交换机，固定地址为 `192.168.4.100`，可用网线直连计算机。

#### 上电 {#core67-getting-started-first-boot--power-on}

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

#### 首次设置密码 {#core67-getting-started-first-boot--set-the-first-password}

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


#### 登录 {#core67-getting-started-first-boot--log-in}

##### 通过串口控制台登录 {#core67-getting-started-first-boot--on-the-serial-console}

在 `core67 login:` 提示符后输入 `debian` 和密码，即可以 `debian@core67` 身份进入 shell。首次登录时，须先按上文所述修改密码。

##### 通过 SSH 登录 {#core67-getting-started-first-boot--with-ssh}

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

##### 没有路由器时登录 {#core67-getting-started-first-boot--without-a-router}

用网线将第二个以太网接口（J9 或 J10）直接连接到计算机。为计算机设置一个与 `192.168.4.100` 同网段且未被占用的地址，然后执行以下命令。

```bash
ssh debian@192.168.4.100
```

#### 检查配置 {#core67-getting-started-first-boot--check-your-setup}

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

#### 故障排查 {#core67-getting-started-first-boot--if-something-goes-wrong}

| 现象 | 处理方法 |
| --- | --- |
| 串口终端没有任何输出 | 检查 12 V 电源、RX 和 TX 是否交叉连接、GND 是否接好，以及串口参数是否为 115200、8N1。 |
| 能看到输出，但无法输入 | 将适配器的 TX 接到板卡的 RX，并关闭流控。 |
| 系统再次要求输入当前密码 | 再输入一次初始密码（见[首次登录说明](https://developer.inhand.com/docs/core67/getting-started/first-boot/#set-the-first-password)），然后设置新密码。 |
| 新密码被拒绝 | 密码至少需要 12 个字符，并且至少涵盖小写字母、大写字母、数字和符号中的三类。 |
| 修改密码后 SSH 立即断开 | 这是正常现象。请重新连接并用新密码登录。 |
| SSH 完全无法连接 | 检查 `end0` 的 IP 地址，或使用第二个以太网接口的固定地址 `192.168.4.100`。 |
| 启动信息中出现 `RTC lost power, using firmware build time until synchronized` | 断电后，请等待系统通过网络校时。EVM 的实时时钟没有备用电池。 |

### 后续步骤 {#core67-getting-started-next-steps}

现在，Core67-EVK 已能启动 Debian 13，你也可以登录系统了。请根据项目需要选择下一步要做的事。

#### 选择下一项任务 {#core67-getting-started-next-steps--choose-your-next-task}

| 任务 | 从这里开始 |
| --- | --- |
| 配置以太网、Wi-Fi 或蜂窝网络 | [网络](#core67-core-os-network)介绍网络配置。第一个以太网接口默认使用 DHCP，第二个接口（J9 和 J10 所接的交换机）的固定地址为 192.168.4.100/24。 |
| 使用显示屏、摄像头或耳麦 | [显示与音频](#core67-core-os-display-and-audio)介绍相关配置。默认软件驱动接在 LVDS 接口 J5 上的 1024 × 600 显示屏。 |
| 在容器中运行应用 | 参阅[容器](#core67-application-deployment-containers)。系统预装了 Docker。 |
| 使用 CAN、RS-485、GPIO 等接口 | 参阅 [GPIO 与外设](#core67-application-development-gpio-and-peripherals)。接线前请核对接口位置和引脚定义。 |
| 查阅完整的核心板规格 | [概述与规格](#core67-hardware-development-overview)介绍 Core67 核心板的处理器、内存、接口和连接器详情。 |
| 使用 SDK 构建固件 | [从源码构建](#core67-low-level-development-build-from-source)介绍如何构建启动固件、Linux 内核和系统镜像。 |
| 在实时核上运行固件 | 参阅[实时核](#core67-real-time-cores-overview)。AM6734 有三个 Cortex-R5F 内核，其中两个可运行用户固件。 |
| 为核心板设计底板 | 请从[硬件开发](#core67-hardware-development)的概述开始，然后阅读接口和机械结构页面。 |

#### 核对当前版本 {#core67-getting-started-next-steps--check-the-version-you-run}

在规划更新或构建前，请先确认板卡当前运行的版本。`cat /etc/som-release` 会显示固件版本和分区布局。对照[版本对照表](#core67-resource-download-version-map)即可确定固件、SDK 和镜像的版本对应关系。

#### 获取帮助 {#core67-getting-started-next-steps--get-help}

- 常见问题请见[常见问题解答](#core67-faq)。
- 查看某次发布所对应的固件、SDK 和镜像版本，请参阅[版本对照表](#core67-resource-download-version-map)。
- 联系技术支持时，请提供固件版本、操作步骤、预期结果和相关的串口控制台输出。分享前请删除密码和内部网络的详细信息。

## Core OS {#core67-core-os}

Core67 上的 Core OS 基于 Debian 13（arm64），采用 Linux 6.12.57 内核并启用实时抢占。本章介绍日常使用方法，包括检查版本、管理文件和存储、配置网络、使用显示和音频、远程访问以及管理账户和安全设置。

- [使用 Core OS](#core67-core-os-using-core-os)
- [网络](#core67-core-os-network)
- [显示与音频](#core67-core-os-display-and-audio)
- [远程访问](#core67-core-os-remote-access)
- [用户与安全设置](#core67-core-os-users-and-security)

### 使用 Core OS {#core67-core-os-using-core-os}

Core OS 基于 Debian 13（arm64），采用 Linux 6.12.57 内核并启用实时抢占。根文件系统为只读，由 dm-verity 保护。用户数据存储在可写层和独立分区中。系统没有图形桌面，请使用串口控制台或 SSH。

#### 查看软件信息 {#core67-core-os-using-core-os--identify-the-software}

排查问题或寻求支持前，请记录各项版本信息。

**在开发板上执行**

```bash
cat /etc/som-release
grep PRETTY_NAME /etc/os-release
cat /proc/device-tree/model
```

`SOM_VERSION` 是 `/etc/som-release` 中的固件版本。V1.0.0 版本显示 `V1.0.0`。`SOM_BUILD_TIME` 显示已安装镜像的构建时间，本次发布的构建时间为 `2026-12-25T07:04:24Z`。`SOM_LAYOUT` 显示已安装系统的 A/B 更新布局。`PRETTY_NAME` 显示 Debian 发行版本 `Debian GNU/Linux 13 (trixie)`。在 Core67-EVK 上，读取型号文件会输出 `InHand Core67 on Core67-EVM`。

串口控制台的登录提示信息会显示内核版本，例如 `Linux core67 6.12.57-core67`。

`sudo somctl status` 同时显示固件版本和 RAUC A/B 槽位状态。

使用 `free -h` 和 `df -h` 检查内存和存储空间。

#### 管理文件与存储 {#core67-core-os-using-core-os--work-with-files-and-storage}

请将自己的文件保存在 `/userdata` 下。eMMC 的布局如下。

| 路径 | 用途 | 更新后是否保留 |
| --- | --- | --- |
| `/` | 只读系统，可写层位于 `/userdata` | 保留可写层中的更改 |
| `/userdata` | 用户数据和系统可写层，ext4 | 是 |
| `/persist` | 持久化系统数据，ext4 | 是 |
| `/audit` | 审计日志分区，ext4 | 是 |
| `/tmp` | 使用内存的 tmpfs | 否，重启时清空 |

记录系统文件更改的可写层也使用 `/userdata`，因此用户文件和安装的文件共用存储空间。使用 `df -h /userdata` 查看剩余空间。

使用以下命令列出存储设备。

**在开发板上执行**

```bash
lsblk -o NAME,SIZE,TYPE,FSTYPE,MOUNTPOINT
```

**输出示例**

```text
NAME           SIZE TYPE FSTYPE MOUNTPOINT
sda          114.6G disk
`-sda1       114.6G part exfat
mtdblock0        4M disk
mmcblk0        7.3G disk
|-mmcblk0p1     15M part vfat
|-mmcblk0p2     32M part
|-mmcblk0p3    384M part erofs
| `-rootfs   272.5M dm          /run/som/lower
|-mmcblk0p4     32M part
|-mmcblk0p5    384M part
|-mmcblk0p6     32M part ext4   /audit
|-mmcblk0p7     32M part ext4   /persist
`-mmcblk0p8    6.4G part ext4   /userdata
mmcblk0boot0     4M disk
mmcblk0boot1     4M disk
```

本例中的 `sda` 是已连接的 U 盘。eMMC 上的 `mmcblk0p1` 存放引导程序，`p2` 至 `p5` 是 A、B 两组启动分区和根文件系统分区，`p6` 至 `p8` 是共享分区。完整的分区布局见[存储与启动](#core67-system-configuration-storage-and-boot)。

系统使用 RAUC A/B 槽位更新。更新时写入非活动槽位，`/userdata`、`/persist` 和 `/audit` 不会回滚。详见[系统更新](#core67-system-configuration-system-updates)。

`/userdata` 下的新目录归 `root` 所有。请先创建目录并将所有权转给自己的用户，再将文件放入该目录。

**在开发板上执行**

```bash
sudo install -d -o debian -g debian /userdata/YOUR_DIR
```

#### 安装 Debian 软件包 {#core67-core-os-using-core-os--install-debian-packages}

使用 `apt` 安装软件包。先刷新软件包索引，再执行安装。

**在开发板上执行**

```bash
sudo apt-get update
sudo apt-get install PACKAGE_NAME
```

安装的文件与用户文件一起存放在 `/userdata` 上的可写层中。系统更新时不会回滚 `/userdata`，因此已安装的软件包会保留。使用 `df -h /userdata` 查看剩余空间。

用于产品时，建议使用 SDK 将所需软件包预先集成到自定义镜像中，省去逐板安装的步骤。详见[定制 SDK](#core67-low-level-development-customize)。

#### 运行管理命令 {#core67-core-os-using-core-os--run-administrative-commands}

首个用户为 `debian`。命令需要管理员权限时，请在命令前加上 `sudo`。

**在开发板上执行**

```bash
sudo somctl status
```

按提示输入密码。输入时不显示字符。

`debian` 用户无需 sudo 即可读取日志并使用串口、GPIO、I2C 和 SPI 设备。该用户未加入 `docker` 组，管理 Docker 需要使用 sudo。账户和密码设置见[用户与安全设置](#core67-core-os-users-and-security)。

`somctl` 是板载工具，用于查看状态、管理安全设置和更新系统。

| 命令 | 功能 |
| --- | --- |
| `sudo somctl status` | 显示固件版本和 RAUC A/B 槽位状态 |
| `sudo somctl security` | 显示安全策略 |
| `sudo somctl audit` | 显示审计记录 |
| `sudo somctl update FILE` | 安装 `.raucb` 更新包，并将结果写入审计日志 |

#### 管理服务与日志 {#core67-core-os-using-core-os--manage-services-and-logs}

开发板运行 systemd。使用以下命令列出运行失败的服务。

**在开发板上执行**

```bash
systemctl --failed --no-pager
```

开发板正常运行时，输出如下。

**输出示例**

```text
0 loaded units listed.
```

检查某个服务并查看本次启动以来的日志。

**在开发板上执行**

```bash
systemctl status SERVICE_NAME --no-pager
sudo journalctl -u SERVICE_NAME -b -n 100 --no-pager
```

如果正在跟踪新消息，按 Ctrl+C 可停止 `journalctl -f`。

访问事件同时写入系统日志和 `/audit/som.log`，详见[审计日志](#core67-core-os-users-and-security--audit-log)。

系统已安装 Docker 和 Docker Compose。Docker 会在首次使用时启动。如果已有容器，Docker 会在系统启动后运行。

**在开发板上执行**

```bash
docker --version
docker compose version
```

**输出示例**

```text
Docker version 26.1.5+dfsg1, build a72d7cd
Docker Compose version 2.26.1-4
```

容器部署方法见[容器](#core67-application-deployment-containers)。

#### 设置时间和时区 {#core67-core-os-using-core-os--set-the-time-and-time-zone}

开发板使用兼容 PCF8563 的实时时钟（`rtc0`）计时，并通过 chrony 进行网络对时。使用以下命令检查时钟。

**在开发板上执行**

```bash
timedatectl
chronyc tracking
```

开发板完成时间同步后，`timedatectl` 的输出如下。

**输出示例**

```text
               Local time: Thu 2026-12-24 09:37:37 UTC
           Universal time: Thu 2026-12-24 09:37:37 UTC
                 RTC time: Thu 2026-12-24 09:37:37
                Time zone: Etc/UTC (UTC, +0000)
System clock synchronized: yes
              NTP service: active
          RTC in local TZ: no
```

!!! warning "警告"

    评估板没有 RTC 备用电池，断电后时钟无法保持时间。断电重启后，系统以固件构建时间为起点，等待网络对时。完成同步后，chrony 会在保持同步期间将时间写回 `rtc0`。如果应用对时间敏感，请确保开发板能访问网络。


新板初始时区为 UTC。如需设置其他时区，请将 `Region/City` 替换为列表中的值。

**在开发板上执行**

```bash
timedatectl list-timezones
sudo timedatectl set-timezone Region/City
```

如果启动信息中出现 `RTC lost power, using firmware build time until synchronized`，请在断电重启后等待网络对时。如果时间同步和写回后时钟仍反复丢失时间，请检查底板上的 RTC 供电。

#### 重启与关机 {#core67-core-os-using-core-os--restart-and-power-off}

请先保存正在进行的工作。在终端中运行以下命令重启。

**在开发板上执行**

```bash
sudo reboot
```

如需关机，请运行以下命令。

**在开发板上执行**

```bash
sudo systemctl poweroff
```

等待系统完成关机后，再断开评估板的 12 V 电源。

#### 故障排查 {#core67-core-os-using-core-os--troubleshooting}

| 现象 | 处理方法 |
| --- | --- |
| 找不到命令 | 检查拼写，确认当前镜像版本中有该命令。 |
| `/userdata` 已满 | 使用 `df -h` 和 `du` 查找大文件。系统可写层和已安装的软件包共用此分区。 |
| 系统更新后，修改过的系统文件遮盖了新版同名文件 | 将自己的修改移到系统路径之外，再从可写层中移除该文件。 |
| 每次启动都出现 `RTC lost power, using firmware build time until synchronized` | 检查底板上的 RTC 供电。 |
| 服务无法启动 | 运行 `systemctl status SERVICE_NAME --no-pager` 和 `sudo journalctl -u SERVICE_NAME -b --no-pager`，然后修复出现的第一个错误。 |
| 关机后开发板没有重新启动 | 断开电源，等待几秒钟，然后重新接通 12 V 电源。 |
| 开发板在出现登录提示前卡住 | SoC 看门狗启动时的运行超时设置为 60 秒。如果在看门狗启动前卡住，可能需要断电重启。 |

### 网络 {#core67-core-os-network}

Core67-EVM 配有一个 10/100/1000 Mbps 以太网端口、五个接入交换机的 10/100 Mbps 端口、Wi-Fi，以及一个用于蜂窝通信模块的 Mini PCIe 插槽。网络接口由 NetworkManager 管理。本页介绍默认配置及其检查和修改方法。连接器位置见[硬件接口](#core67-hardware-development-hardware-interfaces) 中的接口示意图。

#### 以太网 {#core67-core-os-network--ethernet}

Linux 将 RGMII 端口命名为 `end0`，将五口交换机命名为 `end1`。`end0` 对应 RJ45 连接器 J8。`end1` 对应连接器 J9 和 J10 后面的交换机，因此这五个 RJ45 端口共用一个网络接口。使用 `ip link` 检查接口名称。默认配置如下。

| 接口 | 端口 | 默认配置 |
| --- | --- | --- |
| `end0` | J8，10/100/1000 Mbps | IPv4 DHCP |
| `end1` | J9 和 J10，共五个 10/100 Mbps 端口 | 静态地址 `192.168.4.100/24`，无默认路由 |

将 `end0` 连接到通过 DHCP 分配地址的路由器。如需为 `end0` 设置静态地址，请将以下所有地址替换为适合本地网络的值。

**在开发板上执行**

```bash
sudo nmcli connection modify primary ipv4.method manual ipv4.addresses YOUR_ADDRESS/PREFIX ipv4.gateway YOUR_GATEWAY ipv4.dns YOUR_DNS
sudo nmcli connection up primary
```

!!! note "说明"

    修改当前 SSH 会话所用端口的连接配置可能导致会话中断。请尽量通过串口控制台修改地址。


无需路由器，即可通过交换机端口的固定地址 `192.168.4.100` 从计算机直连开发板。请给计算机分配同一子网中尚未使用的地址。

#### Wi-Fi {#core67-core-os-network--wi-fi}

板载 RTL8821CS Wi-Fi 模块通过 SDIO 连接。Linux 将此接口命名为 `wlan0`。

将 Wi-Fi 天线连接到评估板的 SMA 连接器 CON1。连接或移动天线线缆前，请先断电。

运行以下命令连接网络。

**在开发板上执行**

```bash
sudo nmcli radio wifi on
sudo nmcli --ask device wifi connect "YOUR_WIFI_SSID" ifname wlan0
```

按提示输入 Wi-Fi 密码。输入时不显示字符。

!!! note "说明"

    此版本的发布测试覆盖了 Wi-Fi 扫描，未测试网络连接。请在完成配置后验证自己的网络连接。


#### 蓝牙 {#core67-core-os-network--bluetooth}

Wi-Fi 模块的蓝牙部分与评估板的调试控制台共用 UART0，因此未启用。设计应用时请勿依赖蓝牙功能。

#### 蜂窝网络 {#core67-core-os-network--cellular}

Mini PCIe 插槽 U51 可安装 Mini PCIe 外形的 USB 蜂窝通信模块，不支持 PCI Express 卡。系统支持 EC200M、EC200S 和 EC200G USB 通信模块。Micro SIM 卡插入按压式自弹卡座 U52。

按以下步骤安装通信模块和 SIM 卡。

**1.** 断开 12 V 电源。
**2.** 将通信模块插入 Mini PCIe 插槽 U51 并固定。
**3.** 将 Micro SIM 卡插入 SIM 卡座 U52。
**4.** 重新接通电源。

使用以下命令列出检测到的通信模块。

**在开发板上执行**

```bash
mmcli -L
```

安装受支持的通信模块和 SIM 卡后，系统会自动拨号。APN 根据 SIM 卡运营商设置，网络连接优先使用以太网，其次使用蜂窝网络。

!!! warning "警告"

    使用蜂窝数据可能产生费用。要停止自动拨号，请运行以下命令。

**在开发板上执行**

```bash
sudo nmcli connection modify cellular connection.autoconnect no
```


要手动设置 APN，请运行以下命令。

**在开发板上执行**

```bash
sudo nmcli connection modify cellular gsm.auto-config no gsm.apn YOUR_APN
```

#### 检查连接 {#core67-core-os-network--check-the-connection}

在开发板上运行 `ip -br address` 和 `nmcli device status`，列出网络接口和 NetworkManager 已激活的设备。完整的设备状态输出见“首次启动”中的[检查配置](#core67-getting-started-first-boot--check-your-setup)。

`end0` 行显示 DHCP 服务器分配的地址及 IPv6 链路本地地址。`end1` 始终显示 `192.168.4.100/24`。在设备状态中，蜂窝通信模块拨号成功后，`ttyUSB5` 将其显示为 `connected`。`can*` 接口不由 NetworkManager 管理。CAN 的使用方法见 [GPIO 与外设](#core67-application-development-gpio-and-peripherals)。仅凭链路状态无法确认能否访问互联网，请使用 `ip route` 检查路由。

#### 故障排查 {#core67-core-os-network--troubleshooting}

| 现象 | 处理方法 |
| --- | --- |
| `end0` 没有地址 | 检查网线是否接好，并确认路由器提供 DHCP 服务。 |
| 无法访问 `192.168.4.100` | 为计算机分配同一子网中尚未使用的地址，并将网线接到 J9 或 J10 上的端口。 |
| `wlan0` 显示 `disconnected` | 检查 Wi-Fi 天线是否已连接到 CON1，然后运行 `sudo nmcli radio wifi on` 并使用 `sudo nmcli --ask device wifi connect` 连接。 |
| 检测不到通信模块 | 运行 `mmcli -L`。检查模块型号是否受支持、模块是否已插紧在 U51 中，以及 SIM 卡是否已插入 U52。重启开发板。 |
| 启动信息中出现 `Use random MAC address` | 开发板没有有效的身份记录。运行 `ip link` 确认各接口分配到的地址。 |
| 开发板的 IP 地址发生变化 | `end0` 使用 DHCP。请按上文所述设置静态地址，或使用地址为 `192.168.4.100` 的交换机端口。 |

### 显示与音频 {#core67-core-os-display-and-audio}

本页介绍 Core67-EVM 评估板上的显示和音频功能。自定义底板使用 Core67 核心板接口的方式可能有所不同。默认软件驱动一块 1024 × 600 的 LVDS 屏幕。软件尚未启用 MIPI DSI 显示、摄像头和第二路 LVDS 输出。

#### 连接显示屏 {#core67-core-os-display-and-audio--connect-a-display}

将 LVDS 屏幕连接到 40 针 FPC 连接器 J5。屏幕必须符合系统支持的 1024 × 600 LVDS 时序。评估板还配有第二个 LVDS 连接器 J6 和用于 MIPI DSI 屏幕的 22 针 FPC 连接器 JP1，但软件只启用了 J5 上的 LVDS 屏幕。

更换其他型号的屏幕时，需要修改设备树。请按[定制 SDK](#core67-low-level-development-customize) 中的说明，编辑评估板设备树中的屏幕节点并重新构建镜像。

连接 FPC 排线时请保持断电。将排线平直插入连接器并锁紧，然后再为 J1 接通 12 V 电源。

#### 检查显示功能 {#core67-core-os-display-and-audio--check-the-display}

启动后，检查显示驱动是否已加载。

**在开发板上执行**

```bash
grep -Hs . /sys/class/drm/*/status
```

在运行正式版固件的 Core67-EVM 上，输出如下。

**输出示例**

```text
/sys/class/drm/card0-LVDS-1/status:connected
```

该输出表明显示驱动已加载。屏幕是否有画面需要直接观察屏幕确认。内核启动时画面会出现。

!!! note "说明"

    此版本的发布测试未连接 LVDS 屏幕或触摸屏，也未测试音频播放。请在自己的设备上验证屏幕和音频设备。


#### 声音 {#core67-core-os-display-and-audio--sound}

评估板的 3.5 mm 耳麦插孔 J7 连接到 TLV320AIC3106 音频编解码器。该编解码器支持耳机播放和麦克风录音。请检查系统是否识别到声卡。

**在开发板上执行**

```bash
cat /proc/asound/cards
```

**输出示例**

```text
 0 [Core67EVM      ]: simple-card - Core67-EVM
                      Core67-EVM
```

0 号声卡是板载编解码器。

系统未预装 `alsa-utils`，但已预装 ALSA 库 `libasound2`。可以在应用中通过 ALSA 库播放和录音，也可以自行安装命令行工具。

**在开发板上执行**

```bash
sudo apt-get install alsa-utils
```

然后使用耳麦的麦克风录音，再通过耳麦插孔播放录音文件。

**在开发板上执行**

```bash
arecord -d 5 -f cd RECORDING.wav
aplay RECORDING.wav
```

#### 触摸 {#core67-core-os-display-and-audio--touch}

显示屏可选配 I2C 触摸屏。内核会将已连接的触摸控制器注册为输入设备，应用可按读取其他 Linux 输入设备的方式读取它。

如果没有触摸输入，请检查屏幕组件是否选配了 I2C 触摸功能，以及 FPC 排线是否已在 J5 插紧。

#### 故障排查 {#core67-core-os-display-and-audio--troubleshooting}

| 现象 | 处理方法 |
| --- | --- |
| 屏幕没有画面 | 断电，重新插紧 J5 上的 FPC 排线，然后再次通电。检查屏幕是否符合系统支持的 1024 × 600 时序。 |
| 检测不到 DSI 屏幕或摄像头 | 软件尚未启用 MIPI DSI 显示、摄像头和第二路 LVDS 输出。请使用 J5 上的 LVDS 屏幕，或修改设备树并重新构建镜像。 |
| `/proc/asound/cards` 中没有声卡 | 请确认底板是 Core67-EVM。编解码器位于评估板上。 |
| 找不到 `aplay` 或 `arecord` | 安装 `alsa-utils`，使用的命令为 `sudo apt-get install alsa-utils`。 |
| 没有触摸输入 | 检查屏幕组件是否选配了 I2C 触摸功能，然后断电并重新插紧 J5 上的 FPC 排线。 |

### 远程访问 {#core67-core-os-remote-access}

可以从同一网络中的另一台计算机通过 SSH 登录 Core OS。开发板运行 OpenSSH 服务器，从首次启动起就接受密码登录。新板首次用初始密码登录后，系统会立即要求更改密码。首次登录过程见[用户与安全设置](#core67-core-os-users-and-security--accounts-created-at-first-boot)。Core OS 不提供远程桌面。

#### 通过 SSH 登录 {#core67-core-os-remote-access--log-in-with-ssh}

**1.** 使用网线将开发板连接到网络。
**2.** 在串口控制台运行 `ip -br -4 addr show end0` 查看开发板地址。如果用网线直连交换机端口，请使用固定地址 `192.168.4.100`，详见[网络](#core67-core-os-network--ethernet)。
**3.** 在计算机上运行以下命令。

```bash
ssh debian@BOARD_IP
```

**4.** 首次连接时，SSH 会显示开发板的主机密钥指纹。每块开发板在首次启动配置期间都会生成自己的 SSH 主机密钥，串口控制台会同时打印 ED25519 密钥指纹。核对两个指纹后，输入 `yes`。
**5.** 输入 `debian` 的密码。输入时不显示字符。新板的初始密码见[首次登录说明](https://developer.inhand.com/docs/core67/getting-started/first-boot/#set-the-first-password)。系统会要求先设置新密码，之后才能进入命令行。通过 SSH 更改密码后，连接会关闭，请使用新密码重新登录。

`root` 账户已锁定，无法通过 SSH 登录。

输入 `exit` 或按 Ctrl+D 关闭会话。

!!! warning "警告"

    由于初始密码公开，首次登录必须使用直连方式或可信网络。原因见[首次启动](#core67-getting-started-first-boot)。[安装操作系统](#core67-getting-started-install-os) 介绍了如何在安装前将自定密码写入 `sysconfig.txt`。


如果重新安装了系统，开发板会生成新的主机密钥，SSH 将拒绝连接并显示 `REMOTE HOST IDENTIFICATION HAS CHANGED` 警告。仅移除旧条目，然后重新连接并核对新指纹。

```bash
ssh-keygen -R BOARD_IP
```

密钥意外变更可能表示连接到了另一台设备。

#### 使用 SSH 密钥 {#core67-core-os-remote-access--use-ssh-keys}

使用密钥登录可以避免发送账户密码。请在计算机上运行以下命令。

**1.** 检查 `~/.ssh/id_ed25519.pub` 中是否已有密钥。可以复用合适的密钥，或创建新密钥。

```bash
ssh-keygen -t ed25519
```

**2.** 将公钥复制到开发板。最后一次输入开发板账户密码。

```bash
ssh-copy-id debian@BOARD_IP
```

**3.** 重新登录。SSH 不会再要求输入开发板账户密码。

确认所有需要远程访问的账户均可用密钥登录后，可以在 SSH 策略中关闭密码登录。详见[用户与安全设置](#core67-core-os-users-and-security--ssh-policy)。更改 SSH 设置期间请保持串口控制台可用。

#### 传输文件 {#core67-core-os-remote-access--transfer-files}

开发板已安装 SFTP 服务器和 `rsync`。请在计算机上运行以下命令。

将一个文件复制到开发板，再从开发板复制一个文件回来。

```bash
scp LOCAL_FILE debian@BOARD_IP:~/
scp debian@BOARD_IP:/etc/som-release ./som-release
```

同步目录时，`rsync` 仅传输有变化的文件。

```bash
rsync -av --progress project/ debian@BOARD_IP:~/project/
```

末尾的 `/` 表示复制 `project/` 的目录内容。一次性递归复制可使用 `scp -r`，也可使用 `sftp debian@BOARD_IP` 启动交互式会话，并在会话中使用 `put`、`get` 和 `ls`。图形化 SFTP 客户端也可以通过端口 22 和开发板账户连接。

#### 故障排查 {#core67-core-os-remote-access--troubleshooting}

| 现象 | 处理方法 |
| --- | --- |
| `Connection timed out` 或 `No route to host` | 检查开发板是否已通电并接入网络，计算机是否在同一网络。请使用串口控制台显示的地址。 |
| `Connection refused` | 检查开发板是否已完成启动，地址是否正确。在串口控制台使用 `systemctl status ssh --no-pager` 检查 SSH 服务。 |
| 使用密钥登录时仍提示输入密码 | 在计算机上运行 `ssh -v debian@BOARD_IP` 查看客户端使用的私钥。在开发板上检查 `~/.ssh` 的权限是否为 700，`~/.ssh/authorized_keys` 的权限是否为 600，并确认后者包含所用账户对应的密钥。 |
| `REMOTE HOST IDENTIFICATION HAS CHANGED` | 如已重装系统，使用 `ssh-keygen -R BOARD_IP` 移除旧条目。否则请检查是否连接到了正确的设备。 |
| 密码被拒绝 | 密码在首次启动时设置。如果忘记密码，请使用 SD 卡安装程序重置系统。此操作会擦除 eMMC。 |

### 用户与安全设置 {#core67-core-os-users-and-security}

本页介绍 Core OS 的账户、密码和 SSH 访问设置。Core67 出厂时提供一个账户 `debian`，初始密码见[首次登录说明](https://developer.inhand.com/docs/core67/getting-started/first-boot/#set-the-first-password)。系统其余部分保持受限状态。`root` 已锁定，密码、SSH 和审计日志均由安全策略控制。

#### 首次启动时创建的账户 {#core67-core-os-users-and-security--accounts-created-at-first-boot}

首次启动时系统会自动完成配置，无需连接串口控制台或重启。控制台会显示 `som-enroll.service` 正在注册首个本地管理员，以及开发板正在生成自己的 SSH 主机密钥，随后打印以下信息。

```text
Setup complete. Starting the system. Log in as debian on this console or over SSH.
```

初始账户为 `debian`，初始密码见[首次登录说明](https://developer.inhand.com/docs/core67/getting-started/first-boot/#set-the-first-password)。更改密码前，无法用初始密码进入命令行、执行命令或传输文件。首次登录步骤见[首次启动](#core67-getting-started-first-boot--set-the-first-password)。

`root` 账户保持锁定。每块开发板都会生成自己的 SSH 主机密钥。`debian` 用户无需 sudo 即可读取日志并使用串口、GPIO、I2C 和 SPI 设备。该用户未加入 `docker` 组，管理 Docker 需要使用 sudo。

#### 密码规则与登录锁定 {#core67-core-os-users-and-security--password-rules-and-lockout}

密码长度至少为 12 个字符，且须包含以下四类字符中的至少三类，即小写字母、大写字母、数字和符号。

首次登录及以后更改密码时，系统均会拒绝不符合规则的密码。登录失败 5 次后，系统会锁定登录 600 秒（10 分钟）。请等待 10 分钟后重试。

这些设置位于安全策略的 `[account]` 小节中。安全策略（`security.toml`）作为系统 initramfs 的一部分参与签名。如需更改这些设置，请使用 SDK 构建自定义镜像，直接编辑开发板上的文件无法完成此项修改。详见[定制 SDK](#core67-low-level-development-customize)。使用 `sudo somctl security` 可查看开发板当前生效的策略。

#### 更改密码 {#core67-core-os-users-and-security--change-your-password}

以需要更改密码的用户身份运行 `passwd`。输入一次当前密码，再输入两次新密码。输入时不显示字符。

**在开发板上执行**

```bash
passwd
```

新密码同样须符合上述规则。如果密码被拒绝，请增加密码长度或使用更多种类的字符。

#### 添加用户 {#core67-core-os-users-and-security--add-a-user}

创建用户，并设置符合上述规则的密码。

**在开发板上执行**

```bash
sudo adduser --gecos '' --disabled-password USERNAME
sudo passwd USERNAME
```

新用户可以通过串口控制台和 SSH 登录，但没有首个用户具备的设备访问权限。将新用户加入相应用户组可授予所需权限，更改在下次登录时生效。

#### SSH 策略 {#core67-core-os-users-and-security--ssh-policy}

SSH 默认允许密码登录，此设置由安全策略的 `[ssh]` 小节控制。安全策略文件 `security.toml` 经过签名并包含在系统 initramfs 中。请先按[远程访问](#core67-core-os-remote-access--use-ssh-keys) 中的说明设置密钥登录，确认每个账户均可用密钥登录后，再禁用密码登录。更改 SSH 设置期间请保持串口控制台可用。

#### 防火墙 {#core67-core-os-users-and-security--firewall}

Core OS 提供 `nftables` 和 `iptables`，可用于自定义数据包过滤规则。使用以下命令查看开发板当前生效的规则。

**在开发板上执行**

```bash
sudo nft list ruleset
```

#### 审计日志 {#core67-core-os-users-and-security--audit-log}

访问事件同时写入系统日志和 `/audit/som.log`。日志文件达到 1 MiB 时轮转，共保留 16 个文件。日志中不记录 sudo 命令的参数。

使用 `sudo somctl audit` 查看审计记录，使用 `sudo somctl security` 查看安全策略。

**在开发板上执行**

```bash
sudo somctl audit
sudo somctl security
```

#### 故障排查 {#core67-core-os-users-and-security--troubleshooting}

| 现象 | 处理方法 |
| --- | --- |
| 新密码被拒绝 | 密码长度至少为 12 个字符，且须包含小写字母、大写字母、数字和符号中的至少三类。 |
| 登录被锁定 | 登录失败 5 次会锁定登录 10 分钟。请等待 10 分钟后重试。 |
| 通过 SSH 登录后立即提示更改密码 | 尚未更改密码的开发板会出现此提示，属于正常现象。请完成密码更改。SSH 连接随后会关闭，请使用新密码重新登录。 |
| 不使用 sudo 就无法运行 Docker 命令 | 这是预期行为。首个用户未加入 `docker` 组。 |
| 登录被锁定且忘记了密码 | 使用 SD 卡安装程序重新安装系统。此操作会擦除 eMMC。 |

## 系统配置 {#core67-system-configuration}

本节介绍 Core67 的数据存储方式和启动过程、设备运行时可修改的设置、签名 A/B 系统更新的工作原理，以及看门狗和实时时钟的运行方式。

### 本节内容 {#core67-system-configuration--about-these-pages}

配置存储、修改设备设置、安装系统更新，或在产品中使用看门狗和实时时钟时，可查阅本节。请先阅读[存储与启动](#core67-system-configuration-storage-and-boot)，了解数据存放位置和 A/B 槽位的工作方式。


- [存储与启动](#core67-system-configuration-storage-and-boot)
- [系统设置](#core67-system-configuration-system-settings)
- [系统更新](#core67-system-configuration-system-updates)
- [看门狗与 RTC](#core67-system-configuration-watchdog-and-rtc)

### 存储与启动 {#core67-system-configuration-storage-and-boot}

Core67 从板载 8 GB eMMC 启动。启动 ROM、U-Boot SPL 和 U-Boot 在运行镜像前对其进行验证。内核使用受 dm-verity 保护的只读根文件系统运行。本页介绍启动顺序、eMMC 布局、数据存放位置，以及板卡如何从 SD 卡安装程序启动。制作安装卡的方法见[安装操作系统](#core67-getting-started-install-os)。

#### 启动顺序 {#core67-system-configuration-storage-and-boot--boot-sequence}

将[串口控制台](#core67-low-level-development-serial-console)设为 115200 8N1，观察启动过程。

| 阶段 | 执行过程 | 串口控制台输出 |
| --- | --- | --- |
| 启动 ROM 和第一阶段 SPL | 启动 ROM 从 eMMC 启动 Cortex-R5F SPL。SPL 加载 TI 系统固件，并暂停 PMIC 看门狗。 | `PMIC watchdog: on hold`、`Trying to boot from MMC1` |
| TF-A（BL31） | Trusted Firmware-A 2.13 在 Cortex-A53 上启动。 | `NOTICE:  BL31: v2.13.0(release):11.02.02.05` |
| U-Boot | U-Boot SPL 和 U-Boot 2025.01 从 eMMC 的 `loader` 分区（`mmc0`）加载。它们使用 RSA-4096 签名验证每个镜像，打印启动介质和当前槽位，并检查 SD 卡上是否有安装程序。 | `U-Boot 2025.01-core67-1.0.0`、`startup: boot medium eMMC (mmc0)`、`startup: mmc0 slot A` |
| 内核 FIT | U-Boot 加载包含 Linux 6.12.57 的签名 FIT 并启动内核。 | `Verifying Hash Integrity ... sha512,rsa4096:custMpk+ OK`、`Starting kernel ...` |
| Linux | 内核挂载当前槽位的只读根文件系统（分区 3）。initramfs 使用 dm-verity 验证该文件系统，并将可写层放在 `/userdata` 上。 | `Linux version 6.12.57-core67`、`som-init: slot A rootfs verified` |
| 登录提示 | Debian 13 完成启动，控制台显示登录提示。 | `Debian GNU/Linux 13 core67 ttyS2`、`core67 login:` |

#### 完整启动日志 {#core67-system-configuration-storage-and-boot--full-boot-log}

以下日志记录了一次正常启动的全过程，从上电一直到显示登录提示。日志采集自安装 V1.0.0 固件后首次启动的 Core67-EVM，因此也包含初始设置过程。较长的哈希值已省略。

**输出示例**

```text
U-Boot SPL 2025.01-core67-1.0.0 (Dec 25 2026 - 07:04:24 +0000)
SYSFW ABI: 4.0 (firmware rev 0x000b '11.2.14--v11.02.14 (Fancy Rat)')
SPL initial stack usage: 17048 bytes
PMIC watchdog: on hold
Trying to boot from MMC1
Authentication passed
Authentication passed
Authentication passed
Authentication passed
Authentication passed
Starting ATF on ARM64 core...

NOTICE:  BL31: v2.13.0(release):11.02.02.05
NOTICE:  BL31: Built : 00:00:00, Jan  1 2026

U-Boot SPL 2025.01-core67-1.0.0 (Dec 25 2026 - 07:04:24 +0000)
SYSFW ABI: 4.0 (firmware rev 0x000b '11.2.14--v11.02.14 (Fancy Rat)')
DM ABI: 3.0 (firmware ver 0x000b 'MSDK.11.02.02.01--v11.02.14' patch_ver: 14)
Trying to boot from MMC1
## Checking hash(es) for config conf-0 ... sha512,rsa4096:custMpk+ OK
## Checking hash(es) for Image uboot ... sha512+ OK
Authentication passed
## Checking hash(es) for Image fdt-0 ... sha512+ OK
Authentication passed


U-Boot 2025.01-core67-1.0.0 (Dec 25 2026 - 07:04:24 +0000)

SoC:   J722S SR1.0 HS-FS
Model: InHand Core67
DRAM:  1 GiB
Core:  43 devices, 21 uclasses, devicetree: separate
MMC:   mmc@fa10000: 0, mmc@fa00000: 1
In:    nulldev
Out:   serial
Err:   serial
startup: boot medium eMMC (mmc0)
startup: creating complete GPT on mmc0
Loading Environment from MMC... Reading from MMC(0)... OK
startup: mmc0 slot A
## Loading kernel from FIT Image at 85000000 ...
   Using 'conf-evm' configuration
   Verifying Hash Integrity ... sha512,rsa4096:custMpk+ OK
   Trying 'kernel' kernel subimage
     Description:  Linux
     Type:         Kernel Image
     Compression:  lz4 compressed
     Data Start:   0x850000b4
     Data Size:    9599120 Bytes = 9.2 MiB
     Architecture: AArch64
     OS:           Linux
     Load Address: 0x82400000
     Entry Point:  0x82400000
     Hash algo:    sha512
     Hash value:   [removed]
   Verifying Hash Integrity ... sha512+ OK
## Loading ramdisk from FIT Image at 85000000 ...
   Using 'conf-evm' configuration
   Verifying Hash Integrity ... sha512,rsa4096:custMpk+ OK
   Trying 'ramdisk' ramdisk subimage
     Description:  initramfs
     Type:         RAMDisk Image
     Compression:  uncompressed
     Data Start:   0x85927a54
     Data Size:    4455865 Bytes = 4.2 MiB
     Architecture: AArch64
     OS:           Linux
     Load Address: 0x84000000
     Entry Point:  unavailable
     Hash algo:    sha512
     Hash value:   [removed]
   Verifying Hash Integrity ... sha512+ OK
   Loading ramdisk from 0x85927a54 to 0x84000000
## Loading fdt from FIT Image at 85000000 ...
   Using 'conf-evm' configuration
   Verifying Hash Integrity ... sha512,rsa4096:custMpk+ OK
   Trying 'fdt-evm' fdt subimage
     Description:  Core67 evm
     Type:         Flat Device Tree
     Compression:  uncompressed
     Data Start:   0x85d67914
     Data Size:    84787 Bytes = 82.8 KiB
     Architecture: AArch64
     Load Address: 0x84f00000
     Hash algo:    sha512
     Hash value:   [removed]
   Verifying Hash Integrity ... sha512+ OK
   Loading fdt from 0x85d67914 to 0x84f00000
   Booting using the fdt blob at 0x84f00000
Working FDT set to 84f00000
   Uncompressing Kernel Image to 82400000
   Loading Ramdisk to bcb16000, end bcf55db9 ... OK
   Loading Device Tree to 00000000bcafe000, end 00000000bcb15b32 ... OK
Working FDT set to bcafe000

Starting kernel ...

[    0.000000] Booting Linux on physical CPU 0x0000000000 [0x410fd034]
[    0.000000] Linux version 6.12.57-core67 (builder@example) (aarch64-none-linux-gnu-gcc (Arm GNU Toolchain 13.3.Rel1 (Build arm-13.24)) 13.3.1 20240614, GNU ld (Arm GNU Toolchain 13.3.Rel1 (Build arm-13.24)) 2.42.0.20240614) #1 SMP PREEMPT_RT Fri Dec 25 07:04:24 UTC 2026
[    0.000000] KASLR enabled
[    0.000000] Machine model: InHand Core67 on Core67-EVM
[    0.000000] efi: UEFI not found.
[    0.000000] Reserved memory: created CMA memory pool at 0x00000000aca00000, size 256 MiB
[    0.000000] OF: reserved mem: initialized node linux,cma, compatible id shared-dma-pool
[    0.000000] OF: reserved mem: 0x00000000aca00000..0x00000000bc9fffff (262144 KiB) map reusable linux,cma
[    0.000000] OF: reserved mem: 0x000000009e800000..0x000000009fffffff (24576 KiB) nomap non-reusable optee@9e800000
[    0.000000] OF: reserved mem: 0x0000000080000000..0x000000008007ffff (512 KiB) nomap non-reusable tfa@80000000
[    0.000000] Reserved memory: created DMA memory pool at 0x00000000a0000000, size 1 MiB
[    0.000000] OF: reserved mem: initialized node memory@a0000000, compatible id shared-dma-pool
[    0.000000] OF: reserved mem: 0x00000000a0000000..0x00000000a00fffff (1024 KiB) nomap non-reusable memory@a0000000
[    0.000000] Reserved memory: created DMA memory pool at 0x00000000a0100000, size 15 MiB
[    0.000000] OF: reserved mem: initialized node memory@a0100000, compatible id shared-dma-pool
[    0.000000] OF: reserved mem: 0x00000000a0100000..0x00000000a0ffffff (15360 KiB) nomap non-reusable memory@a0100000
[    0.000000] OF: reserved mem: 0x00000000a13f0000..0x00000000a13fffff (64 KiB) nomap non-reusable memory@a13f0000
[    0.000000] Reserved memory: created DMA memory pool at 0x00000000a1000000, size 1 MiB
[    0.000000] OF: reserved mem: initialized node memory@a1000000, compatible id shared-dma-pool
[    0.000000] OF: reserved mem: 0x00000000a1000000..0x00000000a10fffff (1024 KiB) nomap non-reusable memory@a1000000
[    0.000000] Reserved memory: created DMA memory pool at 0x00000000a1100000, size 2 MiB
[    0.000000] OF: reserved mem: initialized node memory@a1100000, compatible id shared-dma-pool
[    0.000000] OF: reserved mem: 0x00000000a1100000..0x00000000a13effff (3008 KiB) nomap non-reusable memory@a1100000
[    0.000000] Reserved memory: created DMA memory pool at 0x00000000a1400000, size 12 MiB
[    0.000000] OF: reserved mem: initialized node memory@a1400000, compatible id shared-dma-pool
[    0.000000] OF: reserved mem: 0x00000000a1400000..0x00000000a1ffffff (12288 KiB) nomap non-reusable memory@a1400000
[    0.000000] Reserved memory: created DMA memory pool at 0x00000000a2000000, size 1 MiB
[    0.000000] OF: reserved mem: initialized node memory@a2000000, compatible id shared-dma-pool
[    0.000000] OF: reserved mem: 0x00000000a2000000..0x00000000a20fffff (1024 KiB) nomap non-reusable memory@a2000000
[    0.000000] Reserved memory: created DMA memory pool at 0x00000000a2100000, size 15 MiB
[    0.000000] OF: reserved mem: initialized node memory@a2100000, compatible id shared-dma-pool
[    0.000000] OF: reserved mem: 0x00000000a2100000..0x00000000a2ffffff (15360 KiB) nomap non-reusable memory@a2100000
[    0.000000] OF: reserved mem: 0x00000000a5000000..0x00000000a6bfffff (28672 KiB) nomap non-reusable memory@a5000000
[    0.000000] Zone ranges:
[    0.000000]   DMA      [mem 0x0000000080000000-0x00000000bfffffff]
[    0.000000]   DMA32    empty
[    0.000000]   Normal   empty
[    0.000000] Movable zone start for each node
[    0.000000] Early memory node ranges
[    0.000000]   node   0: [mem 0x0000000080000000-0x000000008007ffff]
[    0.000000]   node   0: [mem 0x0000000080080000-0x000000009e7fffff]
[    0.000000]   node   0: [mem 0x000000009e800000-0x00000000a2ffffff]
[    0.000000]   node   0: [mem 0x00000000a3000000-0x00000000a4ffffff]
[    0.000000]   node   0: [mem 0x00000000a5000000-0x00000000a6bfffff]
[    0.000000]   node   0: [mem 0x00000000a6c00000-0x00000000bfffffff]
[    0.000000] Initmem setup node 0 [mem 0x0000000080000000-0x00000000bfffffff]
[    0.000000] psci: probing for conduit method from DT.
[    0.000000] psci: PSCIv1.1 detected in firmware.
[    0.000000] psci: Using standard PSCI v0.2 function IDs
[    0.000000] psci: Trusted OS migration not required
[    0.000000] psci: SMC Calling Convention v1.5
[    0.000000] percpu: Embedded 21 pages/cpu s48176 r8192 d29648 u86016
[    0.000000] Detected VIPT I-cache on CPU0
[    0.000000] CPU features: detected: GIC system register CPU interface
[    0.000000] CPU features: kernel page table isolation disabled by kernel configuration
[    0.000000] CPU features: detected: ARM erratum 845719
[    0.000000] alternatives: applying boot alternatives
[    0.000000] Kernel command line: console=ttyS2,115200n8 rauc.slot=A som.bootdev=mmc0 som.device_type=HS-FS gpt som.gpt=created
[    0.000000] Dentry cache hash table entries: 131072 (order: 8, 1048576 bytes, linear)
[    0.000000] Inode-cache hash table entries: 65536 (order: 7, 524288 bytes, linear)
[    0.000000] Built 1 zonelists, mobility grouping on.  Total pages: 262144
[    0.000000] mem auto-init: stack:all(zero), heap alloc:off, heap free:off
[    0.000000] software IO TLB: SWIOTLB bounce buffer size adjusted to 1MB
[    0.000000] software IO TLB: area num 4.
[    0.000000] software IO TLB: mapped [mem 0x00000000bec80000-0x00000000bed80000] (1MB)
[    0.000000] SLUB: HWalign=64, Order=0-3, MinObjects=0, CPUs=4, Nodes=1
[    0.000000] rcu: Preemptible hierarchical RCU implementation.
[    0.000000] rcu: 	RCU restricting CPUs from NR_CPUS=512 to nr_cpu_ids=4.
[    0.000000] rcu: 	RCU_SOFTIRQ processing moved to rcuc kthreads.
[    0.000000] 	No expedited grace period (rcu_normal_after_boot).
[    0.000000] 	Trampoline variant of Tasks RCU enabled.
[    0.000000] 	Tracing variant of Tasks RCU enabled.
[    0.000000] rcu: RCU calculated value of scheduler-enlistment delay is 100 jiffies.
[    0.000000] rcu: Adjusting geometry for rcu_fanout_leaf=16, nr_cpu_ids=4
[    0.000000] RCU Tasks: Setting shift to 2 and lim to 1 rcu_task_cb_adjust=1 rcu_task_cpu_ids=4.
[    0.000000] RCU Tasks Trace: Setting shift to 2 and lim to 1 rcu_task_cb_adjust=1 rcu_task_cpu_ids=4.
[    0.000000] NR_IRQS: 64, nr_irqs: 64, preallocated irqs: 0
[    0.000000] GICv3: GIC: Using split EOI/Deactivate mode
[    0.000000] GICv3: 256 SPIs implemented
[    0.000000] GICv3: 0 Extended SPIs implemented
[    0.000000] Root IRQ handler: gic_handle_irq
[    0.000000] GICv3: GICv3 features: 16 PPIs
[    0.000000] GICv3: GICD_CTRL.DS=0, SCR_EL3.FIQ=1
[    0.000000] GICv3: CPU0: found redistributor 0 region 0:0x0000000001880000
[    0.000000] ITS [mem 0x01820000-0x0182ffff]
[    0.000000] GIC: enabling workaround for ITS: Socionext Synquacer pre-ITS
[    0.000000] ITS@0x0000000001820000: Devices Table too large, reduce ids 20->19
[    0.000000] ITS@0x0000000001820000: allocated 524288 Devices @80c00000 (flat, esz 8, psz 64K, shr 0)
[    0.000000] ITS: using cache flushing for cmd queue
[    0.000000] GICv3: using LPI property table @0x0000000080450000
[    0.000000] GIC: using cache flushing for LPI property table
[    0.000000] GICv3: CPU0: using allocated LPI pending table @0x0000000080460000
[    0.000000] rcu: srcu_init: Setting srcu_struct sizes based on contention.
[    0.000000] arch_timer: cp15 timer(s) running at 200.00MHz (phys).
[    0.000000] clocksource: arch_sys_counter: mask: 0x3ffffffffffffff max_cycles: 0x2e2049d3e8, max_idle_ns: 440795210634 ns
[    0.000000] sched_clock: 58 bits at 200MHz, resolution 5ns, wraps every 4398046511102ns
[    0.000436] Console: colour dummy device 80x25
[    0.000495] Calibrating delay loop (skipped), value calculated using timer frequency.. 400.00 BogoMIPS (lpj=200000)
[    0.000505] pid_max: default: 32768 minimum: 301
[    0.000591] LSM: initializing lsm=capability
[    0.000710] Mount-cache hash table entries: 2048 (order: 2, 16384 bytes, linear)
[    0.000719] Mountpoint-cache hash table entries: 2048 (order: 2, 16384 bytes, linear)
[    0.002799] rcu: Hierarchical SRCU implementation.
[    0.002810] rcu: 	Max phase no-delay instances is 400.
[    0.003072] Timer migration: 1 hierarchy levels; 8 children per group; 1 crossnode level
[    0.003245] EFI services will not be available.
[    0.003436] smp: Bringing up secondary CPUs ...
[    0.004271] Detected VIPT I-cache on CPU1
[    0.004347] GICv3: CPU1: found redistributor 1 region 0:0x00000000018a0000
[    0.004362] GICv3: CPU1: using allocated LPI pending table @0x0000000080470000
[    0.004410] CPU1: Booted secondary processor 0x0000000001 [0x410fd034]
[    0.005307] Detected VIPT I-cache on CPU2
[    0.005366] GICv3: CPU2: found redistributor 2 region 0:0x00000000018c0000
[    0.005378] GICv3: CPU2: using allocated LPI pending table @0x0000000080480000
[    0.005413] CPU2: Booted secondary processor 0x0000000002 [0x410fd034]
[    0.006242] Detected VIPT I-cache on CPU3
[    0.006303] GICv3: CPU3: found redistributor 3 region 0:0x00000000018e0000
[    0.006315] GICv3: CPU3: using allocated LPI pending table @0x0000000080490000
[    0.006346] CPU3: Booted secondary processor 0x0000000003 [0x410fd034]
[    0.006471] smp: Brought up 1 node, 4 CPUs
[    0.006477] SMP: Total of 4 processors activated.
[    0.006479] CPU: All CPU(s) started at EL2
[    0.006483] CPU features: detected: 32-bit EL0 Support
[    0.006487] CPU features: detected: CRC32 instructions
[    0.006520] alternatives: applying system-wide alternatives
[    0.006893] Memory: 631512K/1048576K available (11648K kernel code, 1210K rwdata, 3708K rodata, 2368K init, 618K bss, 146904K reserved, 262144K cma-reserved)
[    0.007673] devtmpfs: initialized
[    0.021288] clocksource: jiffies: mask: 0xffffffff max_cycles: 0xffffffff, max_idle_ns: 1911260446275000 ns
[    0.021311] futex hash table entries: 1024 (order: 4, 65536 bytes, linear)
[    0.028754] 2G module region forced by RANDOMIZE_MODULE_REGION_FULL
[    0.028786] 0 pages in range for non-PLT usage
[    0.028791] 519344 pages in range for PLT usage
[    0.029046] pinctrl core: initialized pinctrl subsystem
[    0.029638] DMI not present or invalid.
[    0.030229] NET: Registered PF_NETLINK/PF_ROUTE protocol family
[    0.031283] DMA: preallocated 128 KiB GFP_KERNEL pool for atomic allocations
[    0.031658] DMA: preallocated 128 KiB GFP_KERNEL|GFP_DMA pool for atomic allocations
[    0.032044] DMA: preallocated 128 KiB GFP_KERNEL|GFP_DMA32 pool for atomic allocations
[    0.032119] audit: initializing netlink subsys (disabled)
[    0.032375] audit: type=2000 audit(0.032:1): state=initialized audit_enabled=0 res=1
[    0.032878] thermal_sys: Registered thermal governor 'step_wise'
[    0.033076] ASID allocator initialised with 65536 entries
[    0.040397] /bus@f0000/interrupt-controller@1800000: Fixed dependency cycle(s) with /bus@f0000/interrupt-controller@1800000
[    0.040677] /bus@f0000/dss@30200000: Fixed dependency cycle(s) with /bus@f0000/dss@30200000/oldi-transmitters/oldi@0
[    0.040695] /bus@f0000/dss@30200000/oldi-transmitters/oldi@0: Fixed dependency cycle(s) with /bus@f0000/dss@30200000
[    0.051080] /bus@f0000/dss@30200000: Fixed dependency cycle(s) with /bus@f0000/dss@30200000/oldi-transmitters/oldi@0
[    0.051119] /bus@f0000/dss@30200000/oldi-transmitters/oldi@0: Fixed dependency cycle(s) with /bus@f0000/dss@30200000
[    0.053526] /bus@f0000/dss@30200000/oldi-transmitters/oldi@0: Fixed dependency cycle(s) with /panel
[    0.053598] /panel: Fixed dependency cycle(s) with /bus@f0000/dss@30200000/oldi-transmitters/oldi@0
[    0.054914] HugeTLB: registered 1.00 GiB page size, pre-allocated 0 pages
[    0.054924] HugeTLB: 0 KiB vmemmap can be freed for a 1.00 GiB page
[    0.054928] HugeTLB: registered 32.0 MiB page size, pre-allocated 0 pages
[    0.054931] HugeTLB: 0 KiB vmemmap can be freed for a 32.0 MiB page
[    0.054935] HugeTLB: registered 2.00 MiB page size, pre-allocated 0 pages
[    0.054938] HugeTLB: 0 KiB vmemmap can be freed for a 2.00 MiB page
[    0.054942] HugeTLB: registered 64.0 KiB page size, pre-allocated 0 pages
[    0.054944] HugeTLB: 0 KiB vmemmap can be freed for a 64.0 KiB page
[    0.056576] k3-chipinfo 43000014.chipid: Family:J722S rev:SR1.0 JTAGID[0x0bba002f] Detected
[    0.057552] iommu: Default domain type: Translated
[    0.057562] iommu: DMA domain TLB invalidation policy: strict mode
[    0.058193] SCSI subsystem initialized
[    0.058636] usbcore: registered new interface driver usbfs
[    0.058676] usbcore: registered new interface driver hub
[    0.058709] usbcore: registered new device driver usb
[    0.059314] pps_core: LinuxPPS API ver. 1 registered
[    0.059318] pps_core: Software ver. 5.3.6 - Copyright 2005-2007 Rodolfo Giometti <giometti@linux.it>
[    0.059332] PTP clock support registered
[    0.059364] EDAC MC: Ver: 3.0.0
[    0.059734] scmi_core: SCMI protocol bus registered
[    0.060041] FPGA manager framework
[    0.060142] Advanced Linux Sound Architecture Driver Initialized.
[    0.061749] vgaarb: loaded
[    0.062086] clocksource: Switched to clocksource arch_sys_counter
[    0.062345] VFS: Disk quotas dquot_6.6.0
[    0.062366] VFS: Dquot-cache hash table entries: 512 (order 0, 4096 bytes)
[    0.069599] NET: Registered PF_INET protocol family
[    0.069745] IP idents hash table entries: 16384 (order: 5, 131072 bytes, linear)
[    0.070677] tcp_listen_portaddr_hash hash table entries: 512 (order: 2, 20480 bytes, linear)
[    0.070703] Table-perturb hash table entries: 65536 (order: 6, 262144 bytes, linear)
[    0.070715] TCP established hash table entries: 8192 (order: 4, 65536 bytes, linear)
[    0.070872] TCP bind hash table entries: 8192 (order: 7, 655360 bytes, linear)
[    0.071409] TCP: Hash tables configured (established 8192 bind 8192)
[    0.071565] UDP hash table entries: 512 (order: 3, 49152 bytes, linear)
[    0.071628] UDP-Lite hash table entries: 512 (order: 3, 49152 bytes, linear)
[    0.071865] NET: Registered PF_UNIX/PF_LOCAL protocol family
[    0.072435] RPC: Registered named UNIX socket transport module.
[    0.072441] RPC: Registered udp transport module.
[    0.072444] RPC: Registered tcp transport module.
[    0.072446] RPC: Registered tcp-with-tls transport module.
[    0.072448] RPC: Registered tcp NFSv4.1 backchannel transport module.
[    0.072462] PCI: CLS 0 bytes, default 64
[    0.072716] Unpacking initramfs...
[    0.076377] Initialise system trusted keyrings
[    0.076743] workingset: timestamp_bits=46 max_order=18 bucket_order=0
[    0.077255] squashfs: version 4.0 (2009/01/31) Phillip Lougher
[    0.077667] NFS: Registering the id_resolver key type
[    0.077702] Key type id_resolver registered
[    0.077706] Key type id_legacy registered
[    0.077731] nfs4filelayout_init: NFSv4 File Layout Driver Registering...
[    0.077745] nfs4flexfilelayout_init: NFSv4 Flexfile Layout Driver Registering...
[    0.125274] Freeing initrd memory: 4348K
[    0.126945] Key type asymmetric registered
[    0.126952] Asymmetric key parser 'x509' registered
[    0.127105] Block layer SCSI generic (bsg) driver version 0.4 loaded (major 244)
[    0.127110] io scheduler mq-deadline registered
[    0.127114] io scheduler kyber registered
[    0.127144] io scheduler bfq registered
[    0.130588] pinctrl-single 4084000.pinctrl: 34 pins, size 136
[    0.131890] pinctrl-single f4000.pinctrl: 172 pins, size 688
[    0.141229] Serial: 8250/16550 driver, 12 ports, IRQ sharing enabled
[    0.153356] loop: module loaded
[    0.154430] megasas: 07.727.03.00-rc1
[    0.159373] tun: Universal TUN/TAP device driver, 1.6
[    0.160473] VFIO - User Level meta-driver version: 0.3
[    0.161948] usbcore: registered new interface driver usb-storage
[    0.162720] i2c_dev: i2c /dev entries driver
[    0.163785] device-mapper: ioctl: 4.48.0-ioctl (2023-03-01) initialised: dm-devel@lists.linux.dev
[    0.164333] sdhci: Secure Digital Host Controller Interface driver
[    0.164337] sdhci: Copyright(c) Pierre Ossman
[    0.164602] sdhci-pltfm: SDHCI platform and OF driver helper
[    0.166389] usbcore: registered new interface driver usbhid
[    0.166393] usbhid: USB HID core driver
[    0.167362] optee: probing for conduit method.
[    0.167396] optee: revision 4.7
[    0.167750] optee: dynamic shared memory is enabled
[    0.168424] optee: initialized driver
[    0.168524] random: crng init done
[    0.170592] NET: Registered PF_PACKET protocol family
[    0.170674] Key type dns_resolver registered
[    0.181337] Loading compiled-in X.509 certificates
[    0.198464] ti-sci 44043000.system-controller: ABI: 4.0 (firmware rev 0x000b '11.2.14--v11.02.14 (Fancy Rat)')
[    0.258806] omap_i2c 4900000.i2c: bus 0 rev0.12 at 400 kHz
[    0.260351] omap_i2c 2b200000.i2c: bus 1 rev0.12 at 400 kHz
[    0.273474] i2c i2c-2: Added multiplexed i2c bus 3
[    0.274013] i2c i2c-2: Added multiplexed i2c bus 4
[    0.274248] i2c i2c-2: Added multiplexed i2c bus 5
[    0.274444] i2c i2c-2: Added multiplexed i2c bus 6
[    0.274617] i2c i2c-2: Added multiplexed i2c bus 7
[    0.274789] i2c i2c-2: Added multiplexed i2c bus 8
[    0.274959] i2c i2c-2: Added multiplexed i2c bus 9
[    0.275150] i2c i2c-2: Added multiplexed i2c bus 10
[    0.275159] pca954x 2-0070: registered 8 multiplexed busses for I2C switch pca9548
[    0.275386] omap_i2c 20000000.i2c: bus 2 rev0.12 at 400 kHz
[    0.277059] omap_i2c 20010000.i2c: bus 11 rev0.12 at 100 kHz
[    0.277617] ti-sci-intr 4210000.interrupt-controller: Interrupt Router 5 domain created
[    0.277761] ti-sci-intr bus@f0000:interrupt-controller@a00000: Interrupt Router 3 domain created
[    0.278011] ti-sci-inta 48000000.interrupt-controller: Interrupt Aggregator domain 28 created
[    0.278350] ti-sci-inta 4e400000.interrupt-controller: Interrupt Aggregator domain 200 created
[    0.280298] 2b300000.serial: ttyS0 at MMIO 0x2b300000 (irq = 24, base_baud = 3000000) is a 8250
[    0.282209] ti-udma 485c0100.dma-controller: Number of rings: 82
[    0.285039] ti-udma 485c0100.dma-controller: Channels: 44 (bchan: 16, tchan: 12, rchan: 16)
[    0.287977] ti-udma 485c0000.dma-controller: Number of rings: 150
[    0.293650] ti-udma 485c0000.dma-controller: Channels: 35 (tchan: 20, rchan: 15)
[    0.296098] ti-udma 4e230000.dma-controller: Number of rings: 40
[    0.299345] ti-udma 4e230000.dma-controller: Channels: 40 (bchan: 0, tchan: 8, rchan: 32)
[    0.303252] 4a00000.serial: ttyS1 at MMIO 0x4a00000 (irq = 309, base_baud = 3000000) is a 8250
[    0.304887] 2800000.serial: ttyS2 at MMIO 0x2800000 (irq = 310, base_baud = 3000000) is a 8250
[    0.304967] printk: legacy console [ttyS2] enabled
[    0.313135] 2810000.serial: ttyS3 at MMIO 0x2810000 (irq = 311, base_baud = 3000000) is a 8250
[    0.314746] 2820000.serial: ttyS4 at MMIO 0x2820000 (irq = 312, base_baud = 3000000) is a 8250
[    0.316302] 2830000.serial: ttyS5 at MMIO 0x2830000 (irq = 313, base_baud = 3000000) is a 8250
[    0.317779] 2840000.serial: ttyS6 at MMIO 0x2840000 (irq = 314, base_baud = 3000000) is a 8250
[    0.319336] 2850000.serial: ttyS7 at MMIO 0x2850000 (irq = 315, base_baud = 3000000) is a 8250
[    0.320858] 2860000.serial: ttyS8 at MMIO 0x2860000 (irq = 316, base_baud = 3000000) is a 8250
[    0.321711] am65-cpsw-nuss 8000000.ethernet: initializing am65 cpsw nuss version 0x6BA01903, cpsw version 0x6BA81903 Ports: 3 quirks:00000006
[    0.355102] davinci_mdio 8000f00.mdio: davinci mdio revision 17.7, bus freq 1000000
[    0.356167] am65-cpsw-nuss 8000000.ethernet: initialized cpsw ale version 1.5
[    0.356178] am65-cpsw-nuss 8000000.ethernet: ALE Table size 512, Policers 32
[    0.356896] am65-cpsw-nuss 8000000.ethernet: CPTS ver 0x4e8a010d, freq:500000000, add_val:1 pps:0
[    0.509575] am65-cpsw-nuss 8000000.ethernet: set new flow-id-base 19
[    0.515794] xhci-hcd xhci-hcd.0.auto: xHCI Host Controller
[    0.515827] xhci-hcd xhci-hcd.0.auto: new USB bus registered, assigned bus number 1
[    0.515960] xhci-hcd xhci-hcd.0.auto: USB3 root hub has no ports
[    0.515967] xhci-hcd xhci-hcd.0.auto: hcc params 0x0258fe6d hci version 0x110 quirks 0x0000808020000010
[    0.516196] xhci-hcd xhci-hcd.0.auto: irq 327, io mem 0x31000000
[    0.516996] hub 1-0:1.0: USB hub found
[    0.517027] hub 1-0:1.0: 1 port detected
[    0.519055] rtc-ti-k3 2b1f0000.rtc: registered as rtc1
[    0.522527] mmc0: CQHCI version 5.10
[    0.547148] rtc-pcf8563 0-0051: registered as rtc0
[    0.547492] rtc-pcf8563 0-0051: setting system clock to 2026-12-25T08:38:20 UTC (1798187900)
[    0.566504] mmc0: SDHCI controller on fa10000.mmc [fa10000.mmc] using ADMA 64-bit
[    0.582099] davinci_mdio 8000f00.mdio: davinci mdio revision 17.7, bus freq 1000000
[    0.587452] davinci_mdio 8000f00.mdio: phy[15]: device 8000f00.mdio:0f, driver TI DP83867
[    0.589063] sdhci-am654 fa00000.mmc: Got CD GPIO
[    0.589458] sdhci-am654 fa20000.mmc: allocated mmc-pwrseq
[    0.589655] mmc2: CQHCI version 5.10
[    0.589696] mmc1: CQHCI version 5.10
[    0.589884] input: gpio-keys as /devices/platform/gpio-keys/input/input0
[    0.590881] clk: Disabling unused clocks
[    0.597502] PM: genpd: Disabling unused power domains
[    0.597693] ALSA device list:
[    0.597698]   No soundcards found.
[    0.641462] mmc0: Command Queue Engine enabled
[    0.641481] mmc0: new HS200 MMC card at address 0001
[    0.642274] mmcblk0: mmc0:0001 8GTF4R 7.28 GiB
[    0.642478] mmc1: SDHCI controller on fa00000.mmc [fa00000.mmc] using ADMA 64-bit
[    0.645214]  mmcblk0: p1 p2 p3 p4 p5 p6 p7 p8
[    0.646532] mmcblk0boot0: mmc0:0001 8GTF4R 4.00 MiB
[    0.647661] mmcblk0boot1: mmc0:0001 8GTF4R 4.00 MiB
[    0.648989] mmcblk0rpmb: mmc0:0001 8GTF4R 512 KiB, chardev (239:0)
[    0.691660] mmc2: SDHCI controller on fa20000.mmc [fa20000.mmc] using ADMA 64-bit
[    0.697138] sdhci-am654 fa20000.mmc: card claims to support voltages below defined range
[    0.725153] mmc2: new ultra high speed DDR50 SDIO card at address 0001
[    1.738100] usb 1-1: new high-speed USB device number 2 using xhci-hcd
[    2.250440] Freeing unused kernel memory: 2368K
[    2.250540] Run /init as init process
[    2.300207] device-mapper: verity: sha256 using shash "sha256-ce"
[    2.314200] erofs: (device dm-0): mounted with root inode @ nid 37.
[    2.314857] som-init: slot A rootfs verified (/dev/mmcblk0p3)
[    2.410017] som-init: userdata: blank, creating ext4
[    2.466869] usb 1-1: USB disconnect, device number 2
[    2.641539] EXT4-fs (mmcblk0p8): mounted filesystem 00000000-0000-4000-8000-000000000001 r/w with ordered data mode. Quota mode: none.
[    2.727510] som-init: persist: blank, creating ext4
[    2.763163] usb 1-1: new high-speed USB device number 3 using xhci-hcd
[    2.785646] EXT4-fs (mmcblk0p7): mounted filesystem 00000000-0000-4000-8000-000000000002 r/w with ordered data mode. Quota mode: none.
[    2.863335] som-init: audit: blank, creating ext4
[    2.887482] usb 1-1: config 1 has an invalid interface number: 8 but max is 7
[    2.887504] usb 1-1: config 1 has no interface number 6
[    2.887517] usb 1-1: config 1 interface 0 altsetting 0 endpoint 0x81 has an invalid bInterval 32, changing to 9
[    2.917941] EXT4-fs (mmcblk0p6): mounted filesystem 00000000-0000-4000-8000-000000000003 r/w with ordered data mode. Quota mode: none.
[    3.200266] NET: Registered PF_INET6 protocol family
[    3.201304] Segment Routing with IPv6
[    3.201336] In-situ OAM (IOAM) with IPv6

Welcome to Debian GNU/Linux 13 (trixie)!

[  OK  ] Reached target swap.target - Swaps.
[  OK  ] Listening on systemd-journald-dev-…socket - Journal Socket (/dev/log).
[  OK  ] Listening on systemd-journald.socket - Journal Sockets.
[  OK  ] Listening on systemd-udevd-control.socket - udev Control Socket.
[  OK  ] Listening on systemd-udevd-kernel.socket - udev Kernel Socket.
         Mounting dev-hugepages.mount - Huge Pages File System...
         Mounting dev-mqueue.mount - POSIX Message Queue File System...
         Mounting run-lock.mount - Legacy Locks Directory /run/lock...
         Mounting sys-kernel-debug.mount - Kernel Debug File System...
         Mounting tmp.mount - Temporary Directory /tmp...
         Starting kmod-static-nodes.service…eate List of Static Device Nodes...
         Starting systemd-journald.service - Journal Service...
         Starting systemd-modules-load.service - Load Kernel Modules...
         Starting systemd-remount-fs.servic…unt Root and Kernel File Systems...
         Starting systemd-udev-load-credent…Load udev Rules from Credentials...
         Starting systemd-udev-trigger.service - Coldplug All udev Devices...
[  OK  ] Mounted dev-hugepages.mount - Huge Pages File System.
[  OK  ] Mounted dev-mqueue.mount - POSIX Message Queue File System.
[  OK  ] Mounted run-lock.mount - Legacy Locks Directory /run/lock.
[  OK  ] Mounted sys-kernel-debug.mount - Kernel Debug File System.
[  OK  ] Mounted tmp.mount - Temporary Directory /tmp.
[  OK  ] Finished kmod-static-nodes.service…Create List of Static Device Nodes.
[  OK  ] Finished systemd-modules-load.service - Load Kernel Modules.
[  OK  ] Finished systemd-remount-fs.servic…mount Root and Kernel File Systems.
[  OK  ] Finished systemd-udev-load-credent[    4.369418] systemd-journald[281]: Collecting audit messages is disabled.
- Load udev Rules from Credentials.
         Starting systemd-random-seed.service - Load/Save OS Random Seed...
         Starting systemd-sysctl.service - Apply Kernel Variables...
         Starting systemd-tmpfiles-setup-de… Device Nodes in /dev gracefully...
[  OK  ] Started systemd-journald.service - Journal Service.
         Starting systemd-journal-flush.ser…sh Journal to Persistent Storage...
[  OK  ] Finished systemd-random-seed.service - Load/Save OS Random Seed.
[  OK  ] Finished systemd-tmpfiles-setup-de…ic Device Nodes in /dev gracefully.
[  OK  ] Finished systemd-sysctl.service - Apply Kernel Variables.
         Starting systemd-sysusers.service - Create[    4.618230] systemd-journald[281]: Received client request to flush runtime journal.
 System Users...
[  OK  ] Finished systemd-journal-flush.ser…lush Journal to Persistent Storage.
[  OK  ] Finished systemd-sysusers.service - Create System Users.
         Starting systemd-tmpfiles-setup-de…eate Static Device Nodes in /dev...
[  OK  ] Finished systemd-tmpfiles-setup-de…Create Static Device Nodes in /dev.
[  OK  ] Reached target local-fs-pre.target…Preparation for Local File Systems.
[  OK  ] Reached target local-fs.target - Local File Systems.
         Starting systemd-tmpfiles-setup.se…ate System Files and Directories...
         Starting systemd-udevd.service - R…ager for Device Events and Files...
[  OK  ] Finished systemd-tmpfiles-setup.se…reate System Files and Directories.
         Starting ldconfig.service - Rebuild Dynamic Linker Cache...
         Starting som-enroll.service - Enroll the first local administrator...
         Starting systemd-journal-catalog-u…ervice - Rebuild Journal Catalog...
[  OK  ] Finished systemd-udev-trigger.service - Coldplug All udev Devices.
[  OK  ] Started som-enroll.service - Enroll the first local administrator.
[  OK  ] Reached target som-enroll.target -…ccount setup on the serial console.
[  OK  ] Finished systemd-journal-catalog-u….service - Rebuild Journal Catalog.
[  OK  ] Started systemd-udevd.service - Ru…anager for Device Events and Files.
[    5.676872] am65-cpsw-nuss 8000000.ethernet end0: renamed from eth0
[    5.729346] am65-cpsw-nuss 8000000.ethernet end1: renamed from eth1
[  OK  ] Finished ldconfig.service - Rebuild Dynamic Linker Cache.
         Starting systemd-update-done.service - Update is Completed...
[  OK  ] Finished systemd-update-done.service - Update is Completed.
[  OK  ] Reached target sysinit.target - System Initialization.
ssh-keygen: generating new host keys: RSA [    6.779844] CAN device driver interface
[    6.801435] m_can_platform 4e08000.can: m_can device registered (irq=531, version=32)
[    6.814543] m_can_platform 4e18000.can: m_can device registered (irq=532, version=32)
[    6.819038] m_can_platform 20701000.can: m_can device registered (irq=533, version=32)
[    6.839622] m_can_platform 20711000.can: m_can device registered (irq=534, version=32)
[    6.875881] omap-mailbox 29000000.mailbox: omap mailbox rev 0x66fca100
[    6.877508] omap-mailbox 29010000.mailbox: omap mailbox rev 0x66fca100
[    6.877799] omap-mailbox 29030000.mailbox: omap mailbox rev 0x66fca100
[    7.299545] platform 79000000.r5f: configured R5F for remoteproc mode
[    7.300311] platform 79000000.r5f: assigned reserved memory node memory@a1000000
[    7.301300] remoteproc remoteproc0: 79000000.r5f is available
[    7.320215] platform 78000000.r5f: R5F core may have been powered on by a different host, programmed state (0) != actual state (1)
[    7.321291] platform 78000000.r5f: configured R5F for IPC-only mode
[    7.321465] platform 78000000.r5f: assigned reserved memory node memory@a0000000
[    7.373965] remoteproc remoteproc1: 78000000.r5f is available
[    7.374055] remoteproc remoteproc1: attaching to 78000000.r5f
[    7.393138] rproc-virtio rproc-virtio.2.auto: assigned reserved memory node memory@a0000000
[    7.408936] virtio_rpmsg_bus virtio0: rpmsg host is online
[    7.408987] rproc-virtio rproc-virtio.2.auto: registered virtio0 (type 7)
[    7.408995] remoteproc remoteproc1: remote processor 78000000.r5f is now attached
[    7.409620] virtio_rpmsg_bus virtio0: creating channel rpmsg-client-sample addr 0xd
[    7.409830] virtio_rpmsg_bus virtio0: creating channel rpmsg_chrdev addr 0xe
[    7.440115] platform 78400000.r5f: configured R5F for remoteproc mode
[    7.440645] platform 78400000.r5f: assigned reserved memory node memory@a2000000
[    7.447439] remoteproc remoteproc2: 78400000.r5f is available
[    7.475178] tidss 30200000.dss: WA for erratum i2097: OVR layer disable uses non-visible area
[    7.637959] tidss 30200000.dss: WA for erratum i2097: OVR layer disable uses non-visible area
[    7.660365] tidss 30200000.dss: WA for erratum i2097: OVR layer disable uses non-visible area
[    7.666646] tidss 30200000.dss: WA for erratum i2097: OVR layer disable uses non-visible area
[    7.672429] tidss 30200000.dss: WA for erratum i2097: OVR layer disable uses non-visible area
[    7.718322] usbcore: registered new interface driver option
[    7.718440] usbserial: USB Serial support registered for GSM modem (1-port)
[    7.718681] option 1-1:1.2: GSM modem (1-port) converter detected
[    7.738901] usb 1-1: GSM modem (1-port) converter now attached to ttyUSB0
[    7.744889] option 1-1:1.3: GSM modem (1-port) converter detected
[    7.751390] usb 1-1: GSM modem (1-port) converter now attached to ttyUSB1
[    7.751618] option 1-1:1.4: GSM modem (1-port) converter detected
[    7.752135] usb 1-1: GSM modem (1-port) converter now attached to ttyUSB2
[    7.752328] option 1-1:1.5: GSM modem (1-port) converter detected
[    7.752677] usb 1-1: GSM modem (1-port) converter now attached to ttyUSB3
[    7.752823] option 1-1:1.7: GSM modem (1-port) converter detected
[    7.753248] usb 1-1: GSM modem (1-port) converter now attached to ttyUSB4
[    7.753422] option 1-1:1.8: GSM modem (1-port) converter detected
[    7.753724] usb 1-1: GSM modem (1-port) converter now attached to ttyUSB5
[    7.759160] tidss 30200000.dss: WA for erratum i2097: OVR layer disable uses non-visible area
[    7.774461] [drm] Initialized tidss 1.0.0 for 30200000.dss on minor 0
[    7.805399] cfg80211: Loading compiled-in X.509 certificates for regulatory database
[    7.832798] Loaded X.509 cert 'sforshee: 00b28ddf47aef9cea7'
[    7.834713] Loaded X.509 cert 'wens: [removed]'
[    7.859233] Console: switching to colour frame buffer device 128x37
[    7.870047] tidss 30200000.dss: [drm] fb0: tidssdrmfb frame buffer device
[    8.057737] rtw_8821cs mmc2:0001:1: Firmware version 24.11.0, H2C version 12
[    8.177701] spi_master spi0: will run message pump with realtime priority
[    8.186434] mcp251xfd spi0.0 can4: MCP2518FD rev0.0 (-RX_INT -PLL -MAB_NO_WARN +CRC_REG +CRC_RX +CRC_TX +ECC -HD o:20.00MHz c:20.00MHz m:10.00MHz rs:8.50MHz es:0.00MHz rf:8.50MHz ef:0.00MHz) successfully initialized.
[    8.189812] spi_master spi2: will run message pump with realtime priority
[    8.197202] mcp251xfd spi2.0 can5: MCP2518FD rev0.0 (-RX_INT -PLL -MAB_NO_WARN +CRC_REG +CRC_RX +CRC_TX +ECC -HD o:20.00MHz c:20.00MHz m:10.00MHz rs:8.50MHz es:0.00MHz rf:8.50MHz ef:0.00MHz) successfully initialized.
[    8.546643] j721e-pcie f102000.pcie: host bridge /bus@f0000/pcie@f102000 ranges:
[    8.546698] j721e-pcie f102000.pcie:       IO 0x0600001000..0x0600100fff -> 0x0000001000
[    8.546719] j721e-pcie f102000.pcie:      MEM 0x0600101000..0x06ffffffff -> 0x0000101000
[    8.546736] j721e-pcie f102000.pcie:   IB MEM 0x0000000000..0xffffffffffff -> 0x0000000000
[    8.632178] xhci-hcd xhci-hcd.7.auto: xHCI Host Controller
[    8.632271] xhci-hcd xhci-hcd.7.auto: new USB bus registered, assigned bus number 2
[    8.632750] xhci-hcd xhci-hcd.7.auto: hcc params 0x200073c9 hci version 0x100 quirks 0x0000002000008010
[    8.633223] xhci-hcd xhci-hcd.7.auto: irq 594, io mem 0x31210000
[    8.633483] xhci-hcd xhci-hcd.7.auto: xHCI Host Controller
[    8.633501] xhci-hcd xhci-hcd.7.auto: new USB bus registered, assigned bus number 3
[    8.633520] xhci-hcd xhci-hcd.7.auto: Host supports USB 3.0 SuperSpeed
[    8.635635] hub 2-0:1.0: USB hub found
[    8.636200] hub 2-0:1.0: 1 port detected
[    8.638643] usb usb3: We don't know the algorithms for LPM for this host, disabling LPM.
[    8.645396] hub 3-0:1.0: USB hub found
[    8.648150] hub 3-0:1.0: 1 port detected
[    9.163189] usb 3-1: new SuperSpeed USB device number 2 using xhci-hcd
[    9.176404] usb-storage 3-1:1.0: USB Mass Storage device detected
[    9.176933] scsi host0: usb-storage 3-1:1.0
[    9.659314] j721e-pcie f102000.pcie: PCI host bridge to bus 0000:00
[    9.659339] pci_bus 0000:00: root bus resource [bus 00-ff]
[    9.659350] pci_bus 0000:00: root bus resource [io  0x0000-0xfffff] (bus address [0x1000-0x100fff])
[    9.659357] pci_bus 0000:00: root bus resource [mem 0x600101000-0x6ffffffff] (bus address [0x00101000-0xffffffff])
[    9.659397] pci 0000:00:00.0: [104c:b010] type 01 class 0x060400 PCIe Root Port
[    9.659418] pci 0000:00:00.0: PCI bridge to [bus 00]
[    9.659427] pci 0000:00:00.0:   bridge window [io  0x0000-0x0fff]
[    9.659433] pci 0000:00:00.0:   bridge window [mem 0x00000000-0x000fffff]
[    9.659442] pci 0000:00:00.0:   bridge window [mem 0x00000000-0x000fffff 64bit pref]
[    9.659506] pci 0000:00:00.0: supports D1
[    9.659511] pci 0000:00:00.0: PME# supported from D0 D1 D3hot
[    9.662594] pci 0000:00:00.0: bridge configuration invalid ([bus 00-00]), reconfiguring
[    9.662952] pci_bus 0000:01: busn_res: [bus 01-ff] end is updated to 01
[    9.662982] pci 0000:00:00.0: PCI bridge to [bus 01]
[    9.662995] pci_bus 0000:00: resource 4 [io  0x0000-0xfffff]
[    9.663002] pci_bus 0000:00: resource 5 [mem 0x600101000-0x6ffffffff]
[    9.673494] pcieport 0000:00:00.0: PME: Signaling with IRQ 597
[    9.674172] pcieport 0000:00:00.0: AER: enabled with IRQ 597
[   10.211489] scsi 0:0:0:0: Direct-Access      USB      SanDisk 3.2Gen1 1.00 PQ: 0 ANSI: 7
[   10.236204] sd 0:0:0:0: [sda] 240328704 512-byte logical blocks: (123 GB/115 GiB)
[   10.237434] sd 0:0:0:0: [sda] Write Protect is off
[   10.237841] sd 0:0:0:0: [sda] Write cache: disabled, read cache: enabled, doesn't support DPO or FUA
[   10.253390]  sda: sda1
[   10.253794] sd 0:0:0:0: [sda] Attached SCSI removable disk
ECDSA ED25519
You will be asked for a new password at the first login.
256 [removed] root@core67 (ED25519)
Removed '/etc/systemd/system/default.target'.
Created symlink '/etc/systemd/system/default.target' -> '/usr/lib/systemd/system/multi-user.target'.

Setup complete. Starting the system. Log in as debian on this console or over SSH.
[   14.223566] NET: Registered PF_QIPCRTR protocol family

Debian GNU/Linux 13 core67 ttyS2

core67 login: [   14.526601] am65-cpsw-nuss 8000000.ethernet end0: PHY [8000f00.mdio:0f] driver [TI DP83867] (irq=POLL)
[   14.526629] am65-cpsw-nuss 8000000.ethernet end0: configuring for phy/rgmii-rxid link mode
[   14.569146] am65-cpsw-nuss 8000000.ethernet end1: configuring for fixed/rmii link mode
[   14.569241] am65-cpsw-nuss 8000000.ethernet end1: Link is Up - 100Mbps/Full - flow control off

core67 login: debian
Password [hidden]
[   18.661616] am65-cpsw-nuss 8000000.ethernet end0: Link is Up - 1Gbps/Full - flow control rx/tx
You are required to change your password immediately (administrator enforced).
Changing password for debian.
Current password [hidden]
New password [hidden]
Retype new password [hidden]
Linux core67 6.12.57-core67 #1 SMP PREEMPT_RT Fri Dec 25 07:04:24 UTC 2026 aarch64

The programs included with the Debian GNU/Linux system are free software;
the exact distribution terms for each program are described in the
individual files in /usr/share/doc/*/copyright.

Debian GNU/Linux comes with ABSOLUTELY NO WARRANTY, to the extent
permitted by applicable law.
debian@core67:~$ exit
```

#### 分区布局 {#core67-system-configuration-storage-and-boot--partition-layout}

eMMC 布局在 SDK 的 `layout.toml` 中定义：

| 分区 | 起始位置 | 大小 | 内容 |
| --- | ---: | ---: | --- |
| `loader` | 1 MiB | 15 MiB | `tiboot3.bin`、`tispl.bin`、`u-boot.img` |
| `boot_a` | 16 MiB | 32 MiB | A 槽签名 FIT |
| `rootfs_a` | 48 MiB | 384 MiB | A 槽只读 EROFS 和 dm-verity 数据 |
| `boot_b` | 432 MiB | 32 MiB | B 槽签名 FIT |
| `rootfs_b` | 464 MiB | 384 MiB | B 槽只读 EROFS 和 dm-verity 数据 |
| `audit` | 848 MiB | 32 MiB | 审计日志 |
| `persist` | 880 MiB | 32 MiB | 持久化系统数据 |
| `userdata` | 912 MiB | 剩余空间 | 系统可写层和用户数据 |

在设备上，各分区按表中顺序显示为 `mmcblk0p1` 到 `mmcblk0p8`，eMMC 对应 `mmcblk0`。刚写入的镜像在分区表中只列出 `loader`。首次启动时，U-Boot 会创建完整的分区表并输出 `startup: creating complete GPT on mmc0`。初始状态下，A 槽为已确认的系统，B 槽为空。在板卡上使用 `lsblk` 检查分区布局：

**在开发板上执行**

```bash
lsblk -o NAME,SIZE,TYPE,FSTYPE,MOUNTPOINT
```

`lsblk` 的完整输出见[使用 Core OS](#core67-core-os-using-core-os--work-with-files-and-storage)，关键行如下：

**输出示例**

```text
mmcblk0        7.3G disk
`-mmcblk0p8    6.4G part ext4   /userdata
```

#### 数据存放位置 {#core67-system-configuration-storage-and-boot--where-data-is-kept}

根文件系统为只读。写入内容保存在其上方的可写层，重启和系统更新后仍会保留。

| 路径 | 存储内容 |
| --- | --- |
| `/userdata` | 系统可写层和你的数据。 |
| `/persist` | 持久化系统数据。 |
| `/audit` | 审计日志。达到 1 MiB 时轮转，保留 16 个文件。 |
| 根文件系统 | 只读 EROFS，受 dm-verity 保护。仅在系统更新时更改。 |

使用 `df -h` 检查剩余空间和挂载情况。可写层为 `overlay`，挂载在 `/` 上，底层存储为 `/dev/mmcblk0p8`。在实测设备的全新系统中，`/userdata` 总容量为 6.2G，可用空间为 5.9G。

#### 从其他设备启动 {#core67-system-configuration-storage-and-boot--boot-from-another-device}

板卡可以通过以下三种方式从 SD 卡启动：

| 情况 | 板卡行为 | 串口控制台输出 |
| --- | --- | --- |
| eMMC 为空 | 启动 ROM 通过备用启动模式从 SD 卡启动。 | `Trying to boot from MMC2`、`startup: boot medium SD card (mmc1)` |
| eMMC 已安装 A/B 引导程序 | 每次启动时，U-Boot 都会检查 SD 卡上是否有安装程序。如果找到有效的 SDFLASH 卡，就会检查并验证 `flasher.itb`，然后启动安装程序。如果安装程序签名未通过验证，U-Boot 会输出 `SDFLASH card not used` 并继续从 eMMC 启动，因此空卡槽或数据卡不会影响 eMMC 启动。 | `startup: checking SD for flasher.itb`、`startup: SDFLASH card; starting the flasher` |
| 强制从 SD 卡启动 | 当 eMMC 中的引导程序不检查 SD 卡时，需要采用这种方式。按照对应板卡版本的硬件说明短接启动触点，并在板卡恢复正常启动前解除短接。 | `Trying to boot from MMC2`、`startup: boot medium SD card (mmc1)` |

制作安装卡和烧写 eMMC 的步骤见[安装操作系统](#core67-getting-started-install-os)。

!!! warning "警告"

    插入通过验证的 SDFLASH 卡并启动板卡会擦除 eMMC 用户区，包括你在 `/userdata` 中的数据。详见[安装操作系统](#core67-getting-started-install-os)。


如果 eMMC 引导程序在检查 SD 卡之前就已停止，即使插入卡，串口控制台也可能没有输出。请联系技术支持，获取使用 SD 卡恢复系统的操作步骤。

### 系统设置 {#core67-system-configuration-system-settings}

Core67 系统采用带有可写层的只读镜像。设备运行期间可以修改主机名、时区、网络设置和自己的密码，这些修改在重启和更新后仍会保留。只有内核、设备树和安全策略固定在镜像中，修改后需要重新构建。

#### 主机名 {#core67-system-configuration-system-settings--host-name}

安装后的主机名为 `core67`。查看当前主机名：

**在开发板上执行**

```bash
hostnamectl
```

设置新的主机名：

**在开发板上执行**

```bash
sudo hostnamectl set-hostname core67-01
```

重新登录或运行 `hostnamectl`，确认新的主机名。重启后此设置仍会保留。

也可以在安装前设置主机名。请编辑已写好的安装卡上的 `sysconfig.txt`，详见[安装操作系统](#core67-getting-started-install-os)。

#### 时区 {#core67-system-configuration-system-settings--time-zone}

板卡的出厂时区为 `Etc/UTC`。查看当前设置：

**在开发板上执行**

```bash
timedatectl
```

**输出示例**

```text
                Time zone: Etc/UTC (UTC, +0000)
```

`timedatectl` 的完整输出（包括 RTC 相关行）见[设置时间和时区](#core67-core-os-using-core-os--set-the-time-and-time-zone)。

设置其他时区：

**在开发板上执行**

```bash
sudo timedatectl set-timezone Europe/Berlin
```

再次运行 `timedatectl` 并查看 `Time zone` 行，确认设置。请让 RTC 保持使用 UTC，`RTC in local TZ: no` 行显示了推荐设置。

#### 网络连接配置 {#core67-system-configuration-system-settings--network-profiles}

| 端口 | 默认配置 |
| --- | --- |
| 第一个以太网口（`end0`） | 通过 DHCP 获取 IPv4 地址。 |
| 第二个以太网口（`end1`，五端口交换机） | 静态地址 `192.168.4.100/24`，无默认路由。 |
| 蜂窝通信模块 | 接入受支持的模块并插入 SIM 卡后自动拨号。APN 根据 SIM 卡运营商设置。优先使用以太网。 |

使用 `nmcli device status` 查看当前状态。实测板卡上，`end0` 和 `end1` 已连接，调制解调器接口 `ttyUSB5` 显示蜂窝网络连接。

`end0` 从所在网络的 DHCP 服务器获取地址，因此不同现场的地址会有所不同。要查看各端口的地址，请在板卡上或串口控制台中执行：

**在开发板上执行**

```bash
ip -br address
```

[网络](#core67-core-os-network)一节介绍如何使用 `nmcli` 修改连接配置、停止蜂窝网络自动拨号以及设置 APN。更改网络设置可能需要 sudo。

#### 其他设置 {#core67-system-configuration-system-settings--other-settings}

- **个人密码**：运行 `passwd` 修改密码。密码长度至少为 12 个字符，且须包含小写字母、大写字母、数字和符号四类中的至少三类。详见[用户与安全设置](#core67-core-os-users-and-security)。
- **审计日志**：设备会记录访问事件。日志写入位置和轮转方式见[审计日志](#core67-core-os-users-and-security--audit-log)。
- **系统服务**：在设备上使用 `systemctl` 启用和禁用服务。使用 `systemctl --failed` 检查失败的单元。实测板卡报告 `0 loaded units listed`。
- **设备**：首个用户无需 sudo 即可读取日志，并使用串口、GPIO、I2C 和 SPI 设备。该用户未加入 `docker` 组。

#### 需要重新生成镜像的设置 {#core67-system-configuration-system-settings--settings-that-need-a-new-image}

在设备上修改的文件保存在可写层中，重启和更新后仍会保留，详见[存储与启动](#core67-system-configuration-storage-and-boot)。以下内容固定在镜像中，只能使用 SDK 修改：

- 内核配置，位于 `hardware.config` 和 `runtime.config` 两个配置片段中。
- 设备树。
- `security.toml` 中的安全策略，包括 SSH 密码登录、密码规则、登录锁定以及 `[ota]` 中的更新降级策略。

使用 SDK 构建新镜像，再以签名更新包的形式安装。详见[系统更新](#core67-system-configuration-system-updates)。

### 系统更新 {#core67-system-configuration-system-updates}

Core67 使用 RAUC 执行带签名的 A/B 更新。系统保持运行，更新包写入非活动槽位。重启后，新槽位成为活动槽位。如果启动失败，板卡会自动切回原槽位。

!!! note "说明"

    V1.0.0 发布前的板上测试已通过 A/B 更新和回滚验证。


#### 开始前的准备 {#core67-system-configuration-system-updates--before-you-start}

**1.** 检查当前运行的版本：

**在开发板上执行**

```bash
cat /etc/som-release
```

该文件显示产品信息，`SOM_VERSION` 字段显示版本，`SOM_BUILD_TIME` 字段显示构建时间。请对照[版本对照表](#core67-resource-download-version-map)确认所用的发行版本。

**2.** 获取 Core67 更新包，文件名格式为 `Core67-<version>.raucb`，例如 `Core67-V1.0.0.raucb`。同时下载配套的 `SHA256SUMS` 文件，并用它校验更新包。
**3.** 将更新包复制到板卡。把 `BOARD_IP` 替换为板卡地址，可在板卡上用 `ip -br address` 查询该地址：

```bash
scp Core67-V1.0.0.raucb debian@BOARD_IP:/tmp/
```

**4.** 确保板卡在更新和随后的重启过程中供电稳定。

更新只写入非活动槽位，因此 `rauc install` 运行期间不会修改正在运行的系统。无论使用下面哪一条命令，RAUC 都会检查每个更新包的签名、产品和版本。

#### 安装更新 {#core67-system-configuration-system-updates--install-an-update}

**在开发板上执行**

```bash
sudo rauc install /tmp/Core67-V1.0.0.raucb
sudo reboot
```

`rauc install` 将更新包写入非活动槽位并报告结果。新版本在重启后才会运行。

也可运行 `sudo somctl update /tmp/Core67-V1.0.0.raucb`。该命令执行与 `rauc install` 相同的操作，还会将结果写入审计日志。

#### 检查当前运行的版本 {#core67-system-configuration-system-updates--check-the-active-version}

重启后，检查槽位：

**在开发板上执行**

```bash
sudo rauc status
```

在首次更新之前，板卡上的输出如下：

**输出示例**

```text
=== System Info ===
Compatible:  Core67
Variant:
Booted from: rootfs.0 (A)

=== Bootloader ===
Activated: rootfs.0 (A)

=== Slot States ===
o [rootfs.1] (/dev/mmcblk0p5, raw, inactive)
      bootname: B
      boot status: bad
    [boot.1] (/dev/mmcblk0p4, raw, inactive)

x [rootfs.0] (/dev/mmcblk0p3, raw, booted)
      bootname: A
      boot status: good
    [boot.0] (/dev/mmcblk0p2, raw, active)

  [loader.0] (/dev/mmcblk0p1, vfat, inactive)
```

`Booted from` 表示板卡当前运行的槽位，Bootloader 下的 `Activated` 表示引导程序选择的槽位。Slot States 下的每个槽位都有一个 `boot status`：

- 全新安装后，板卡从 A 槽（`Booted from: rootfs.0 (A)`）运行。B 槽在首次更新前为空，因此显示 `boot status: bad`。
- 更新后，`Booted from` 表示新槽位，其 `boot status` 必须为 `good`。

只有在初始化完成、挂载正常且 dm-verity 状态良好时，新槽位才会被确认。连续三次尝试启动都未获确认后，下次启动会返回原槽位。

`sudo somctl status` 会同时显示固件版本和 RAUC 状态。

#### 回滚 {#core67-system-configuration-system-updates--rollback}

回滚会自动执行。如果新槽位连续三次尝试启动都未获确认，下次启动会返回原槽位。无需手动执行命令。

共享引导程序和用户数据不会回滚。更新时保留的数据见[数据存放位置](#core67-system-configuration-storage-and-boot--where-data-is-kept)。

#### 更新时保留的内容 {#core67-system-configuration-system-updates--what-is-kept}

| 数据 | 更新后的状态 |
| --- | --- |
| `/userdata`，包括你的文件和系统可写层 | 保留 |
| `/persist` | 保留 |
| `/audit` | 保留 |
| 非活动槽位的根文件系统 | 由更新包替换 |
| 共享引导程序（`loader` 分区） | 仅当更新包的 `LOADER_VERSION` 更高时才替换 |

#### 更新被拒绝时的处理方法 {#core67-system-configuration-system-updates--if-the-update-is-rejected}

| 现象 | 处理方法 |
| --- | --- |
| 更新包版本低于当前运行版本 | 默认策略拒绝降级。请改用 SDFLASH 安装卡安装旧版本，详见[降级](#core67-system-configuration-system-updates--downgrade)。 |
| 更新包适用于其他产品 | 请使用为 Core67 构建的更新包。RAUC 会比对更新包中的产品信息与板卡信息。 |
| 更新包签名不受信任 | 更新包的签名密钥与板卡上的密钥不匹配。请使用由板卡信任的密钥签名的更新包。 |

#### 降级 {#core67-system-configuration-system-updates--downgrade}

默认策略拒绝安装低于当前运行版本的固件。`rauc install` 和 `somctl update` 均执行此限制，SDFLASH 不受此限制。

!!! warning "警告"

    如需安装旧版本，请用 SDFLASH 安装卡将其写入板卡。使用验证通过的安装卡启动板卡会擦除 eMMC 用户区。请先备份数据，详见[存储与启动](#core67-system-configuration-storage-and-boot)。


降级策略是镜像中已签名的 `security.toml` 的一部分（`[ota]` 的取值为 `current`、`minimum` 或 `none`），需要使用 SDK 修改，无法在设备上直接修改。

仅当更新包的 `LOADER_VERSION` 更高时才会替换共享引导程序。若要替换版本后缀相同的旧引导程序，请备份数据，然后用 SDFLASH 重新安装。

### 看门狗与 RTC {#core67-system-configuration-watchdog-and-rtc}

Core67 的 PMIC 和 SoC 各有一个看门狗，同时配有两个实时时钟。评估板上的实时时钟没有备用电池，断电后会丢失时间。本页介绍看门狗和实时时钟的工作方式、检查方法以及启动时时钟相关消息的含义。

#### 看门狗 {#core67-system-configuration-watchdog-and-rtc--watchdog}

启动固件会暂停 PMIC 看门狗，避免中断早期启动过程。第一阶段 SPL 会在[串口控制台](#core67-low-level-development-serial-console)输出：

```text
PMIC watchdog: on hold
```

内核启动后，Linux 启用 SoC 看门狗，运行时超时设为 60 秒。如果系统在 Linux 启用看门狗之前卡死，板卡不会自动重启，可能需要断电再上电。

可从启动输出中确认看门狗所处阶段。`PMIC watchdog: on hold` 这一行出现在“存储与启动”页的[完整启动日志](#core67-system-configuration-storage-and-boot)中。V1.0.0 发布前的板上测试已通过看门狗验证。

#### 实时时钟 {#core67-system-configuration-watchdog-and-rtc--real-time-clock}

板卡上有两个时钟：

| 设备 | 时钟 |
| --- | --- |
| `rtc0` | JSM8563T，兼容 PCF8563，位于 I2C 总线，地址为 `0x51`。 |
| `rtc1` | SoC 实时时钟。 |

!!! warning "警告"

    Core67-EVM 的实时时钟没有备用电池。断电后时钟会丢失时间，板卡将以固件构建时间启动，直至通过网络完成校时。对于时间敏感型应用，请确保板卡可以联网。


启动时，Linux 会读取 `rtc0`。如果断电后时间无效，系统将以固件构建时间启动。

运行 `timedatectl` 查看两个时钟，其中 `RTC time` 行显示实时时钟。包含 RTC、时区和同步状态的完整输出见[设置时间和时区](#core67-core-os-using-core-os--set-the-time-and-time-zone)。

直接检查两个时钟：

**在开发板上执行**

```bash
date -u
sudo hwclock --show --utc --rtc /dev/rtc0
```

无需手动设置实时时钟。系统时间同步后，内核会在保持同步期间将时间回写到 `rtc0`。RTC 应保持使用 UTC，具体可查看 `RTC in local TZ: no` 行，该行位于 `timedatectl` 的输出中。

#### 时间同步 {#core67-system-configuration-watchdog-and-rtc--time-synchronization}

板卡使用 chrony 通过网络同步时钟。板卡联网时，`timedatectl` 会显示 `System clock synchronized: yes` 和 `NTP service: active`。

详细查看同步状态：

**在开发板上执行**

```bash
chronyc tracking
```

#### 与时钟相关的启动消息 {#core67-system-configuration-watchdog-and-rtc--boot-messages-about-the-clock}

| 现象 | 含义及处理方法 |
| --- | --- |
| `RTC lost power, using firmware build time until synchronized` | 实时时钟已断电。重新上电后请等待网络校时。如果同步和回写后时钟仍反复丢失时间，请检查 RTC 供电。 |

## 应用部署 {#core67-application-deployment}

本章介绍如何在 Core67 上运行现成的应用，包括 Docker 容器的使用方法，以及已验证的软件和外设清单。

### 阅读指引 {#core67-application-deployment--about-these-pages}

如果以 Docker 镜像交付应用，请先阅读[容器](#core67-application-deployment-containers)。要了解哪些外设已在开发板上验证，以及哪些功能尚未测试，请查看 [Core67 兼容性清单](#core67-application-deployment-works-with)。


- [容器](#core67-application-deployment-containers)
- [合作伙伴应用](#core67-application-deployment-partner-applications)
- [Core67 兼容性清单](#core67-application-deployment-works-with)

### 容器 {#core67-application-deployment-containers}

Core67 可在容器中运行应用。系统已安装 Docker 和 Docker Compose，因此可以在计算机上打包应用，然后在开发板上运行同一个镜像。

!!! note "说明"

    以下版本已在运行默认软件的 Core67-EVM 上核实。本页的 Docker 命令属于 Docker 通用用法。从镜像仓库拉取镜像需要访问互联网。


#### 预装组件 {#core67-application-deployment-containers--what-is-included}

系统镜像已包含 Docker 和 Docker Compose。请在开发板上检查版本。

**在开发板上执行**

```bash
docker --version
docker compose version
```

**输出示例**

```text
Docker version 26.1.5+dfsg1, build a72d7cd
Docker Compose version 2.26.1-4
```

Core67 采用 Arm 64 位架构（`arm64`，也称为 `aarch64`）。请选择提供 `arm64` 版本的镜像。仅为 `amd64` 构建的镜像无法运行。

尚未创建容器时，Docker 不会随系统启动。Docker 在首次使用时启动，创建容器后则会在系统启动后运行。执行 Docker 命令需要 `sudo`，因为首个用户不属于 `docker` 组。

#### 运行第一个容器 {#core67-application-deployment-containers--run-your-first-container}

**1.** 通过 SSH 或串口控制台连接开发板。
**2.** 拉取并运行 `hello-world` 测试镜像。

**在开发板上执行**

```bash
sudo docker run --rm hello-world
```

输出此消息说明 Docker 客户端、守护进程和镜像仓库连接均工作正常。使用 `--rm` 后，容器退出时会自动移除。

#### 使用 Compose {#core67-application-deployment-containers--use-compose}

在 `compose.yaml` 文件中定义各项服务，并在该文件所在目录启动服务。下面的示例使用 nginx 在端口 8080 提供静态页面。

**在开发板上执行**

```bash
mkdir -p ~/web/html && cd ~/web
printf '<h1>Served from Core67</h1>\n' > html/index.html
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
```

`ports` 将容器的 80 端口映射到开发板的 8080 端口，`volumes` 使容器内部可以访问 `html` 目录。请在同一网络的另一台计算机上打开 `http://BOARD_IP:8080/`。

使用 `sudo docker compose down` 停止服务。

#### 数据存储位置 {#core67-application-deployment-containers--where-data-is-stored}

根文件系统为只读。应用数据、镜像和容器层写入可写层，可写层的底层存储是 `userdata` 分区 `/dev/mmcblk0p8`。`lsblk` 列出该分区的大小为 6.4G。首次启动后，`df -h` 显示总容量为 6.2G，其中 5.9G 可用。使用 `df -h` 检查剩余空间。

Docker 将数据存放在可写层的 `/var/lib/docker` 下，重启和系统更新后会保留镜像、容器和卷。重新创建容器时，直接写在容器内部的内容会丢失。请使用绑定挂载保存应用数据，例如挂载用户主目录下的文件夹。

#### 从容器访问设备 {#core67-application-deployment-containers--access-devices-from-a-container}

容器只能看到传递给它的设备。请使用 `--device` 将需要的设备节点传递给容器，例如串口。

**在开发板上执行**

```bash
sudo docker run --rm -it --device /dev/ttyS1 debian:trixie-slim bash
```

RS-485 端口对应 `ttyS0`、`ttyS1` 和 `ttyS3` 至 `ttyS8`，调试控制台对应 `ttyS2`。各接口的设备节点见 [GPIO 与外设](#core67-application-development-gpio-and-peripherals)。当前用户可直接在开发板上读取串口、GPIO、I2C 和 SPI 设备，但容器仍需要相应的 `--device` 选项。如果容器未以 root 身份运行，还要使用 `--group-add` 添加相应的用户组。请避免使用 `--privileged`，该选项会暴露所有设备并取消大部分隔离措施。

#### 开机自启动 {#core67-application-deployment-containers--start-at-boot}

已有容器时，Docker 会在系统启动后运行。添加重启策略，即可让容器随 Docker 恢复运行。

**在开发板上执行**

```bash
sudo docker update --restart unless-stopped my-container
```

对于 Compose 服务，请像上面的示例一样，在 Compose 文件中为每个服务设置 `restart: unless-stopped`。

#### 故障排查 {#core67-application-deployment-containers--troubleshooting}

| 现象 | 处理方法 |
| --- | --- |
| 访问 Docker 套接字时出现 `permission denied` | 首个用户不属于 `docker` 组。请使用 `sudo` 运行命令。 |
| `Cannot connect to the Docker daemon` | 使用 `sudo systemctl status docker --no-pager` 检查服务。Docker 在首次使用时启动，已有容器时会在系统启动后运行。 |
| `no matching manifest for linux/arm64` | 该镜像没有 Arm 64 位版本。请选择多架构镜像，或自行针对 `arm64` 构建镜像。 |
| 拉取镜像超时 | 开发板无法访问镜像仓库。检查互联网连接和 DNS。 |
| `no space left on device` | 可写层与其他数据共用 `userdata` 分区。使用 `sudo docker image prune` 删除不再使用的镜像，并检查 `df -h`。 |
| 重启后容器未启动 | 仅在已有容器时 Docker 才会随系统启动，容器还需要设置重启策略。使用 `sudo docker ps -a` 检查。 |
| 无法访问已映射的端口 | 使用 `sudo docker compose ps` 查看端口映射，并使用 `ip -br -4 addr` 检查开发板地址。 |
| 系统启动后有服务运行失败 | 运行 `systemctl --failed --no-pager`。在此镜像的默认状态下，该命令返回 `0 loaded units listed`。 |

### 合作伙伴应用 {#core67-application-deployment-partner-applications}

本页列出实际在 Core67 上运行过的第三方应用。每项均提供版本、安装步骤和实测结果。未在此开发板上留下测试记录的应用不列入本页。

!!! note "说明"

    以下 Node-RED 步骤已于 2026-12-26 在 Core67-EVM 上测试，所用固件为 V1.0.0，Docker 版本为 26.1.5。命令、输出和数据均来自该次测试。


#### Node-RED {#core67-application-deployment-partner-applications--node-red}

Node-RED 是基于浏览器的编辑器，可用于连接设备、API 和在线服务。它在使用 `nodered/node-red` 镜像的 Docker 容器中运行，镜像标签为 latest，拉取日期为 2026-12-26。容器在 Node.js 24.24.0 上运行 Node-RED 5.0.12，架构为 `arm64`。镜像摘要为 `sha256:00fffe22270e5d7428240f1ba249dcb5ef7559e2744ffe0878d6d5eb94d032c8`。执行 Docker 命令需要 `sudo`，详见[容器](#core67-application-deployment-containers)。

##### 启动容器 {#core67-application-deployment-partner-applications--start-the-container}

**1.** 通过 SSH 或串口控制台连接开发板。
**2.** 创建用于保存流程的卷，启动容器并检查状态。

**在开发板上执行**

```bash
sudo docker volume create node_red_data
sudo docker run -d --name nodered --restart unless-stopped \
-p 1880:1880 -v node_red_data:/data nodered/node-red
sudo docker ps
```

首次运行时会从 Docker Hub 下载镜像，因此开发板需要能访问 Docker Hub。如果下载超时，请按 Docker 文档的说明配置镜像加速器或代理。`docker images` 显示镜像大小为 695 MB，实际在开发板上占用约 800 MB 存储空间。

`docker ps` 起初显示 `health: starting`，约 31 秒后显示 `(healthy)`。容器启动约 9 秒后，编辑器开始响应。

**输出示例**

```text
CONTAINER ID   IMAGE              COMMAND             CREATED          STATUS                    PORTS                                       NAMES
94c2ee6a1979   nodered/node-red   "./entrypoint.sh"   33 seconds ago   Up 31 seconds (healthy)   0.0.0.0:1880->1880/tcp, :::1880->1880/tcp   nodered
```

##### 打开编辑器 {#core67-application-deployment-partner-applications--open-the-editor}

**1.** 在开发板上使用 `ip -br -4 address` 查看开发板地址。
**2.** 在同一网络中的计算机上，用浏览器打开 `http://BOARD_IP:1880/`。

首次访问时，系统会询问是否开启更新通知，并显示欢迎向导。两者均可关闭。

##### 部署第一个流程 {#core67-application-deployment-partner-applications--deploy-a-first-flow}

此流程提供两个 HTTP 端点。

第一个端点为 `GET /hello`。

**1.** 将一个 `http in` 节点拖入工作区，将请求方法设为 GET，URL 设为 `/hello`。
**2.** 在其后添加一个 `template` 节点，将内容设为 `Hello from Node-RED on this board`。
**3.** 在模板节点后添加一个 `http response` 节点。
**4.** 将各节点依次连线。

第二个端点为 `GET /temperature`。

**1.** 拖入一个 `http in` 节点，将请求方法设为 GET，URL 设为 `/temperature`。
**2.** 在其后添加一个 `read file` 节点，将文件名设为 `/sys/class/thermal/thermal_zone0/temp`，输出设为 `a single utf8 string`。
**3.** 在读取文件的节点后添加一个 `function` 节点，并输入以下内容。

```javascript
msg.payload = { celsius: Number(msg.payload) / 1000 };
return msg;
```

**4.** 在函数节点后添加一个 `http response` 节点。
**5.** 将各节点连线，然后单击 **Deploy（部署）**。

![Core67-EVM 上运行的 Node-RED 编辑器，显示包含两个 HTTP 端点的流程](images/node-red-editor-237f.webp)

在计算机上检查两个端点。

```bash
curl http://BOARD_IP:1880/hello
curl http://BOARD_IP:1880/temperature
```

**输出示例**

```text
Hello from Node-RED on this board
{"celsius":50.158}
```

温度值来自 SoC 内部温度传感器的读数，每次请求时都会变化。

##### 保护编辑器 {#core67-application-deployment-partner-applications--protect-the-editor}

!!! warning "警告"

    编辑器默认无需登录，整个网络都可访问 1880 端口。长期使用 Node-RED 前，请配置登录验证，或限制该端口仅供开发板本机访问。


要配置登录验证，请在开发板上逐步操作。

**1.** 生成密码哈希值。

**在开发板上执行**

```bash
sudo docker exec -it nodered npx node-red admin hash-pw
```

输入密码。命令会输出一行以 `$2` 开头的内容。

**2.** 将设置文件从容器中复制出来。

**在开发板上执行**

```bash
sudo docker cp nodered:/data/settings.js settings.js
```

**3.** 编辑 `settings.js`。移除每行开头的 `//`，处理范围为 `adminAuth` 代码块。将 `password` 的值替换为第 1 步生成的哈希值。
**4.** 将文件复制回容器并重启容器。

**在开发板上执行**

```bash
sudo docker cp settings.js nodered:/data/settings.js
sudo docker restart nodered
```

完成更改后，未登录时请求 `/flows` 会返回 401。编辑器的登录验证不保护流程自身的 HTTP 端点。未登录时，`/hello` 和 `/temperature` 仍会响应。

要将端口限制为仅供开发板本机访问，请在启动容器时使用 `-p 127.0.0.1:1880:1880` 替换 `-p 1880:1880`。这样可以拒绝来自网络的连接。请在计算机上建立通往开发板的隧道。

```bash
ssh -N -L 18800:127.0.0.1:1880 debian@BOARD_IP
```

然后在浏览器中打开 `http://127.0.0.1:18800/`。

更多保护编辑器的方法，见官方说明[保护 Node-RED](https://nodered.org/docs/user-guide/runtime/securing-node-red)。

##### 更新或移除 {#core67-application-deployment-partner-applications--update-or-remove}

流程保存在 `node_red_data` 卷中。测试中执行 `docker restart`、删除容器后使用同一个卷重新创建容器，以及重启 Docker 服务，流程均得到保留，端点仍可响应。`--restart unless-stopped` 会在 Docker 服务启动时恢复容器运行。尚未测试整板断电重启后的恢复情况。

要更新到新版本镜像，请拉取镜像并替换容器。

**在开发板上执行**

```bash
sudo docker pull nodered/node-red
sudo docker rm -f nodered
```

然后运行 `docker run` 命令，与[启动容器](#core67-application-deployment-partner-applications--start-the-container) 中的命令相同。流程保留在 `node_red_data` 卷中。

如需彻底移除 Node-RED，请执行以下命令。

**在开发板上执行**

```bash
sudo docker rm -f nodered
sudo docker volume rm node_red_data
```

!!! warning "警告"

    `sudo docker volume rm node_red_data` 会将卷和其中的流程一并删除。


##### 资源占用 {#core67-application-deployment-partner-applications--resource-use}

在 Core67-EVM 上，容器空闲时占用 64 MB 内存，CPU 使用率接近 0%。开发板可用内存总量为 887 MB，运行 Node-RED 时剩余可用内存为 647 MB。

#### 相关页面 {#core67-application-deployment-partner-applications--related-pages}

- [容器](#core67-application-deployment-containers) 介绍 Core67 上的 Docker、存储布局以及命令需要使用 `sudo` 的原因。
- [Core67 兼容性清单](#core67-application-deployment-works-with) 列出了包括本次测试在内的验证结果。

### Core67 兼容性清单 {#core67-application-deployment-works-with}

本页列出已在 Core67 硬件上检查过的软件、模块和外设。第一张表中的结果均来自运行默认软件的 Core67-EVM，发布板测使用同一版本。尚未检查的项目单独列在本页末尾。

#### 已在 Core67-EVM 上验证 {#core67-application-deployment-works-with--verified-on-core67-evm}

| 项目 | 验证内容 |
| --- | --- |
| 千兆以太网（J8） | 端口启动后显示为 `end0`，并通过 DHCP 获取地址。 |
| 以太网交换机端口（J9、J10） | 交换机启动后显示为 `end1`，固定地址为 `192.168.4.100/24`。发布板测覆盖了其中一个交换机端口。 |
| USB 蜂窝通信模块 | 通信模块自动拨号，连接建立后显示为 `ppp0` 并获取地址。支持的型号为 EC200M、EC200S 和 EC200G。 |
| Wi-Fi 模块（RTL8821CS） | 设备显示为 `wlan0`，发布板测中的 Wi-Fi 扫描通过。 |
| USB 3.0 存储设备（USB1） | 使用 exFAT 文件系统的 USB 3.0 存储设备通过了发布板测。 |
| RTC（JSM8563T） | RTC 以 `/dev/rtc0` 的形式报告时间，chrony 保持系统时钟同步。开发板没有 RTC 备用电池。 |
| CAN FD（J13） | 六个端口枚举为 `can0` 至 `can5`，内核报告各控制器的位时序限制。 |
| RS-485（J12） | 八个端口枚举为串口设备 `ttyS0`、`ttyS1` 和 `ttyS3` 至 `ttyS8`。 |
| GPIO | 系统识别到四个 GPIO 控制器，分别为 `gpiochip0`（24 路）、`gpiochip1`（87 路）、`gpiochip2`（73 路）和 `gpiochip3`（6 路）。 |
| I2C | 三个 I2C 控制器显示为 `i2c-0`、`i2c-1` 和 `i2c-2`，另有多路复用器通道 `i2c-3` 至 `i2c-10` 及第四个适配器 `i2c-11`。 |
| Docker | 在开发板上使用 `docker --version` 和 `docker compose version` 可查看 Docker 26.1.5+dfsg1 和 Docker Compose 2.26.1-4 的版本信息。 |
| 在容器中运行 Node-RED 5.0.12 | 2026-12-26 在 Core67-EVM 上运行，已检查编辑器、HTTP 流程、容器重建后卷中流程数据的保留情况，以及编辑器登录功能。见[合作伙伴应用](#core67-application-deployment-partner-applications)。 |

#### 尚未验证 {#core67-application-deployment-works-with--not-verified-yet}

硬件具备以下连接器和功能，但此版本尚无验证结果。

- 耳麦插孔（J7）的音频输出。编解码器枚举为 ALSA 的 0 号声卡（`Core67-EVM`），但 V1.0.0 板测未包含音频播放。
- LVDS 输出（J5）。默认软件会加载显示驱动，`LVDS-1` 报告 `connected`。该结果只能说明驱动已加载。测试时未点亮屏幕，V1.0.0 板测未包含 LVDS 显示。详见[硬件接口](#core67-hardware-development-hardware-interfaces)。
- MIPI CSI-2 摄像头（JP2 至 JP5）。默认软件未启用摄像头。
- MIPI DSI 显示（JP1）。默认软件未启用。
- 第二路 LVDS 输出（J6）。默认软件未启用。
- M.2 Key M 插槽中的 NVMe 硬盘。该插槽连接到 PCIe Gen3 x1。
- LVDS 连接器上的 I2C 触摸屏。
- RTL8821CS 模块的蓝牙功能。蓝牙与调试控制台共用 UART0，未启用。
- Wi-Fi 接入无线接入点。仅测试了扫描功能。
- 使用 microSD 卡扩展存储空间。操作系统安装程序会使用卡槽，此版本未测试存储卡的数据存储功能。
- 除发布板测已覆盖的一个端口外的其他交换机端口。五个交换机端口共用 `end1` 接口。

!!! note "说明"

    Mini PCIe 插槽只提供 USB 2.0 和 SIM 信号，无法使用 PCI Express 卡。系统不支持挂起。


## 应用开发 {#core67-application-development}

本章介绍如何为 Core67 开发自己的应用，包括在 Linux 下使用外设接口、了解摄像头和显示连接器的支持情况，以及在开发板或计算机上构建和调试代码。

- [GPIO 与外设](#core67-application-development-gpio-and-peripherals)
- [摄像头与视频](#core67-application-development-camera-and-video)
- [构建应用](#core67-application-development-build-applications)

### GPIO 与外设 {#core67-application-development-gpio-and-peripherals}

应用通过标准 Linux 接口与外部设备通信，包括串口、CAN、GPIO、I2C 和 SPI。本页列出各接口的设备节点，并分别给出简短示例。

#### 查找设备名称 {#core67-application-development-gpio-and-peripherals--find-device-names}

以下设备节点名称适用于 Core67-EVM 底板。连接器位置见[硬件接口](#core67-hardware-development-hardware-interfaces)。

| 功能 | 设备节点 | Core67-EVM 上的连接器 |
| --- | --- | --- |
| 调试控制台 | `ttyS2`，115200 8N1 | J4 |
| RS-485，八路 | `ttyS0`、`ttyS1`、`ttyS3` 至 `ttyS8` | J12 |
| CAN FD，六路 | `can0` 至 `can5` | J13 |
| GPIO | `gpiochip0` 至 `gpiochip3`，`gpiochip3` 是一个 6 路 I2C GPIO 控制器 | 核心板连接器 J2、J3 |
| I2C | `i2c-0`、`i2c-1`、`i2c-2`，多路复用器通道 `i2c-3` 至 `i2c-10` | LVDS 和摄像头连接器上用于触摸屏和摄像头的 I2C 接口 |
| 音频 | ALSA 声卡 `Core67EVM` | J7 耳麦插孔 |
| 显示 | `card0-LVDS-1` | J5 |
| RTC | `rtc0`（JSM8563T）、`rtc1`（SoC） | 板载 |

#### GPIO {#core67-application-development-gpio-and-peripherals--gpio}

使用 `libgpiod` 工具。运行以下命令列出 GPIO 控制器。

**在开发板上执行**

```bash
gpiodetect
```

**输出示例**

```text
gpiochip0 [4201000.gpio] (24 lines)
gpiochip1 [600000.gpio] (87 lines)
gpiochip2 [601000.gpio] (73 lines)
gpiochip3 [1-0048] (6 lines)
```

以下以读取用户按键（SW2，标有 RECOVERY）为例。按键会将信号线拉低，因此按下时命令返回 `0`，松开时返回 `1`。

**在开发板上执行**

```bash
gpioget gpiochip1 32
```

同一软件包中的 `gpioinfo` 和 `gpioset` 可用于设置和驱动信号线。系统已安装 Python 绑定 `python3-libgpiod`。

#### UART 与 RS-485 {#core67-application-development-gpio-and-peripherals--uart-and-rs-485}

连接器 J4 上的调试控制台是系统控制台，其设置和接线方法见[硬件接口](#core67-hardware-development-hardware-interfaces)。

J12 上的八路 RS-485 端口均为半双工、非隔离端口。引脚定义、接线方法以及板载固定终端电阻和偏置电路见[硬件接口](#core67-hardware-development-hardware-interfaces)。

| J12 上的 RS-485 端口 | Linux 设备 | 方向控制 |
| --- | --- | --- |
| P1 | `ttyS3` | RTS 低电平有效 |
| P2 | `ttyS4` | RTS 低电平有效 |
| P3 | `ttyS5` | 自动 |
| P4 | `ttyS6` | RTS 低电平有效 |
| P5 | `ttyS7` | RTS 低电平有效 |
| P6 | `ttyS8` | 自动 |
| P7 | `ttyS1` | RTS 低电平有效 |
| P8 | `ttyS0` | RTS 低电平有效 |

`ttyS5` 和 `ttyS8` 会自动切换收发方向。使用其他端口时，应用需将 RTS 拉低以发送数据，拉高以接收数据。Python 用户可以使用已安装的 `python3-serial` 软件包。

最简便的检查方法是使用两个自动切换方向的端口。在 J12 上进行环回接线，将 P3 端口的 A 线（引脚 7）接到 P6 端口的 A 线（引脚 12），再将 B 线（引脚 9）接到 B 线（引脚 14）。配置两个端口，从一端发送，在另一端接收。

**在开发板上执行**

```bash
tx=/dev/$(ls /dev | grep -x ttyS5)
rx=/dev/$(ls /dev | grep -x ttyS8)
stty -F "$tx" 115200 raw -echo
stty -F "$rx" 115200 raw -echo
cat "$rx"
```

在第二个终端中发送数据。

**在开发板上执行**

```bash
echo hello > /dev/$(ls /dev | grep -x ttyS5)
```

文本会出现在运行 `cat` 的终端中。这说明环回连接和自动方向控制工作正常。

#### CAN {#core67-application-development-gpio-and-peripherals--can}

六路 CAN FD 端口显示为网络接口。配置端口前，所有端口均处于关闭状态。

**在开发板上执行**

```bash
ip -details link show type can
```

`can0` 至 `can3` 是片上控制器。`can4` 和 `can5` 是 SPI 控制器（`mcp251xfd`）。

启用一个端口，使用已安装的 `can-utils` 接收帧。`candump` 会等待总线上的设备发送数据，每收到一帧就打印一行。

**在开发板上执行**

```bash
sudo ip link set can2 up type can bitrate 500000
candump can2
```

比特率必须与总线上的其他设备一致。J13 上的每个端口均有固定的 120 Ω 终端电阻，无法关闭，因此请将开发板放在总线的一端。

| J13 上的 CAN 端口 | Linux 设备 |
| --- | --- |
| P1 | `can2` |
| P2 | `can3` |
| P3 | `can5` |
| P4 | `can0` |
| P5 | `can1` |
| P6 | `can4` |

系统已安装 `python3-can` 软件包，供 Python 访问 CAN。

#### I2C 与 SPI {#core67-application-development-gpio-and-peripherals--i2c-and-spi}

使用 `i2cdetect -l` 列出 I2C 总线。在测试板上，`i2c-0` 至 `i2c-2` 是 I2C 控制器，`i2c-3` 至 `i2c-10` 是连接在 `i2c-2` 后面的 I2C 多路复用器的八个通道。列表中还将 `i2c-11` 显示为额外的 `OMAP I2C adapter`。完整列表见[硬件接口](#core67-hardware-development-hardware-interfaces)。

RTC（JSM8563T）位于 MCU I2C 总线上，地址为 `0x51`。使用 `i2cdetect -y <bus>` 探测总线上的设备。

SPI0 连接板载 SPI NOR 闪存。用户 SPI 设备出现在 `/dev` 下，名称格式为 `spidevB.C`。使用 `spi-tools` 软件包可查看和配置这些设备。

#### PWM {#core67-application-development-gpio-and-peripherals--pwm}

J5 上的 LVDS 屏幕使用 PWM 输出信号控制背光亮度（GPIO1_30，J5 引脚 6）。默认软件为 J5 上的 1024 × 600 屏幕驱动此信号。引脚位置见 [LVDS 引脚表](#core67-hardware-development-hardware-interfaces)。

#### 故障排查 {#core67-application-development-gpio-and-peripherals--troubleshooting}

| 现象 | 处理方法 |
| --- | --- |
| `ip link set can2 up` 因权限错误而失败 | 更改网络设置需要 `sudo`。请使用 `sudo` 运行命令。 |
| `candump` 没有输出 | 检查 A/B 接线以及板间接地。确保比特率与发送端一致。 |
| `gpioget` 报告某条信号线忙 | 其他进程正在占用该信号线，例如正在运行的 `gpioset` 或板载设备驱动。请先停止该进程。 |
| 使用 RTS 低电平有效的 RS-485 端口时收不到数据 | 使用这些端口时，应用必须将 RTS 拉低才能发送。可使用 `ttyS5` 或 `ttyS8` 测试，无需手动控制方向。 |

#### 权限 {#core67-application-development-gpio-and-peripherals--permissions}

首个用户可以直接读取日志并使用串口、GPIO、I2C 和 SPI 设备，无需 `sudo`。更改网络设置（如启用 CAN 接口）需要 `sudo`。首个用户未加入 `docker` 组。

#### 相关页面 {#core67-application-development-gpio-and-peripherals--related-pages}

- [硬件接口](#core67-hardware-development-hardware-interfaces) 列出连接器位置和完整引脚表。
- [容器](#core67-application-deployment-containers) 介绍如何将这些设备传递给容器。

### 摄像头与视频 {#core67-application-development-camera-and-video}

Core67-EVM 配有摄像头连接器和三路显示输出。本页说明默认软件对这些接口的支持情况。

#### 摄像头连接器 {#core67-application-development-camera-and-video--camera-connectors}

评估板配有四个 MIPI CSI-2 摄像头连接器，编号为 JP2 至 JP5，均为间距 0.5 mm 的 22 针 FPC 连接器。核心板支持四路 MIPI CSI-2 接口，每路最多 4 条数据通道，每条通道的速率最高为 2.5 Gbit/s。

#### 摄像头支持情况 {#core67-application-development-camera-and-video--camera-support-status}

默认软件未启用摄像头。此版本没有摄像头驱动，尚无经验证的图像采集或录像结果，因此本页暂不提供摄像头连接、检查和采集步骤。镜像也未包含摄像头或视频软件，包括 V4L2 工具、GStreamer 和 FFmpeg。

!!! note "说明"

    如果项目需要使用摄像头，请联系我们并告知计划使用的传感器，以便确认支持情况。


#### 显示 {#core67-application-development-camera-and-video--display}

默认软件驱动连接器 J5 上的 1024 × 600 LVDS 屏幕，系统报告屏幕已连接。请在开发板上运行以下命令检查。

**在开发板上执行**

```bash
grep -Hs . /sys/class/drm/*/status
```

**输出示例**

```text
/sys/class/drm/card0-LVDS-1/status:connected
```

默认软件未启用第二路 LVDS 输出（J6）和 MIPI DSI 连接器（JP1）。显示配置见[显示与音频](#core67-core-os-display-and-audio)。

#### 硬件编解码 {#core67-application-development-camera-and-video--hardware-encoding-and-decoding}

AM6734 处理器没有 GPU 和硬件视频编解码器，因此本产品不提供视频硬件编码或解码功能。需要处理视频的应用使用四个 Cortex-A53 核心完成处理。

#### 相关页面 {#core67-application-development-camera-and-video--related-pages}

- [硬件接口](#core67-hardware-development-hardware-interfaces) 介绍摄像头和显示连接器的位置及关键引脚。
- [显示与音频](#core67-core-os-display-and-audio) 介绍开发板上的显示配置。

### 构建应用 {#core67-application-development-build-applications}

Python 应用可直接在开发板上构建。C 和 C++ 应用请在计算机上使用交叉编译器构建，再复制到开发板。

#### 在开发板上构建 {#core67-application-development-build-applications--build-on-the-board}

系统已安装 Python 3.13.5、`pip` 和 `venv`。使用以下命令为项目创建虚拟环境。

**在开发板上执行**

```bash
python3 -m venv ~/myapp-venv
source ~/myapp-venv/bin/activate
pip install -- "${PACKAGE:?Set PACKAGE first}"
```

运行这段命令前，请将 `PACKAGE` 设为所需软件包的名称。如果 `PACKAGE` 为空，命令将报错并停止执行。`--` 表示 pip 选项列表结束，此后的内容均不会作为选项处理。

用户主目录位于可写层，因此重启后虚拟环境会保留。系统 Python 还包含 `python3-can`、`python3-libgpiod` 和 `python3-serial` 模块，无需安装额外的软件包即可通过 Python 使用 CAN、GPIO 和串口。

镜像未包含 C 编译器，请在计算机上编译 C 和 C++ 代码。开发板上提供了 `gdbserver`、`strace` 和常用的命令行工具。

#### 交叉编译 {#core67-application-development-build-applications--cross-compile}

请在 Ubuntu 24.04 LTS（x86_64）上使用 Core67 SDK 安装的 Arm GNU Toolchain 13.3.Rel1（AArch64）。按[获取 SDK](#core67-low-level-development-get-the-sdk) 中的说明取得 SDK，然后在仓库根目录安装工具链。

```bash
gcc=$(bash scripts/setup-toolchain.sh "$PWD/out/compiler")
export CROSS_COMPILE="${gcc%gcc}"
"${CROSS_COMPILE}gcc" -dumpmachine
```

**输出示例**

```text
aarch64-none-linux-gnu
```

编译器安装在 `out/compiler/arm-gnu-toolchain-13.3.rel1-x86_64-aarch64-none-linux-gnu` 中。打开新终端后，请重新将 `CROSS_COMPILE` 指向该目录。

```bash
export CROSS_COMPILE="$PWD/out/compiler/arm-gnu-toolchain-13.3.rel1-x86_64-aarch64-none-linux-gnu/bin/aarch64-none-linux-gnu-"
```

编译时使用该前缀，示例如下。

```bash
${CROSS_COMPILE}gcc -o myapp myapp.c
```

#### 复制到开发板 {#core67-application-development-build-applications--copy-to-the-board}

使用 `rsync` 或 `scp` 通过 SSH 复制文件。在[首次启动](#core67-getting-started-first-boot) 时设置自己的密码后，即可使用 SSH。请将 `BOARD_IP` 替换为开发板地址。运行以下命令可在开发板上查看地址。

**在开发板上执行**

```bash
ip -br address
```

然后在计算机上执行复制操作。

```bash
rsync -av myapp debian@BOARD_IP:~/myapp
```

`rsync` 会列出已传输的文件，据此可确认复制是否成功。如果计算机不用路由器，直接通过网线连接开发板，请使用第二个以太网接口（J9 或 J10）。其固定地址为 `192.168.4.100`。请为计算机分配同一子网中尚未使用的地址，然后将文件复制到 `debian@192.168.4.100`。

#### 远程调试 {#core67-application-development-build-applications--debug-remotely}

在开发板上启动 `gdbserver`。

**在开发板上执行**

```bash
gdbserver :1234 myapp
```

在计算机上使用 GDB 连接到开发板地址的 1234 端口。

```bash
target remote BOARD_IP:1234
```

#### 作为服务运行 {#core67-application-development-build-applications--run-as-a-service}

系统使用 systemd 管理服务。将程序复制到开发板，然后在 systemd 单元目录下为程序创建一个单元文件。

```text
[Unit]
Description=My application

[Service]
ExecStart=/path/to/your-program
Restart=on-failure

[Install]
WantedBy=multi-user.target
```

将文件保存为 `myapp.service`，设置服务开机自启动并立即启动服务。

**在开发板上执行**

```bash
sudo systemctl enable --now myapp.service
```

`ExecStart` 指定要执行的命令，`Restart=on-failure` 使 systemd 在程序退出后重新启动程序。使用以下命令检查服务是否正在运行。

**在开发板上执行**

```bash
systemctl status myapp.service --no-pager
```

`systemctl --failed --no-pager` 列出所有在系统启动时运行失败的单元。

根文件系统为只读，可写层使用 `userdata` 分区存储数据，因此重启后添加的文件会保留。请将自己的文件保存在该分区，避免覆盖系统文件。详见[存储与启动](#core67-system-configuration-storage-and-boot)。

#### 相关页面 {#core67-application-development-build-applications--related-pages}

- [容器](#core67-application-deployment-containers) 介绍如何改用容器运行应用。首个用户不属于 `docker` 组，因此执行容器命令需要 `sudo`。
- [GPIO 与外设](#core67-application-development-gpio-and-peripherals) 列出应用使用的设备名称。
- [获取 SDK](#core67-low-level-development-get-the-sdk) 介绍如何克隆 SDK 仓库并安装交叉编译器。

## 实时核 {#core67-real-time-cores}

Core67 除了运行 Linux 的四个 Arm Cortex-A53 核，还有三个 Cortex-R5F 实时核，其中两个可运行用户固件。Linux 通过 remoteproc 加载固件，固件通过 RPMsg 与 Linux 通信。

本章介绍如何在计算机上用面向 J722S 的 TI MCU+ SDK 构建 R5F 固件，将其加载到实时核，查看日志并与 Linux 程序交换消息。

!!! note "说明"

    需要一台用于构建固件的计算机，还需要通过 SSH 或串口控制台登录开发板，并具备 sudo 权限。无需 JTAG 调试器。



- [概述](#core67-real-time-cores-overview)
- [SDK 配置](#core67-real-time-cores-sdk-setup)
- [构建和运行固件](#core67-real-time-cores-build-and-run)
- [与 Linux 通信（RPMsg）](#core67-real-time-cores-rpmsg)

### 概述 {#core67-real-time-cores-overview}

AM6734 集成四个运行 Linux 的 Cortex-A53 核和三个主频为 800 MHz 的 Cortex-R5F 核。其中两个 R5F 核可供用户加载固件。Linux 通过 remoteproc 加载固件，固件通过 RPMsg 与 Linux 交换消息。

#### 可用的实时核 {#core67-real-time-cores-overview--which-cores-you-can-use}

| 内核 | Linux 节点 | 启动时加载的固件 | 能否运行用户固件 |
| --- | --- | --- | --- |
| MCU R5F | `79000000.r5f` | `j722s-mcu-r5f0_0-fw` | 是 |
| MAIN R5F | `78400000.r5f` | `j722s-main-r5f0_0-fw` | 是 |
| 设备管理器 R5F | `78000000.r5f` | 由启动固件启动 | 否 |

设备管理器核运行 TI 设备管理器，负责 SoC 的资源和电源管理。启动固件在 Linux 启动前启动该核，Linux 仅以 IPC 模式与它连接。Linux 无法为该核加载固件。停止该核会中断其提供的 SoC 服务，请勿操作该核。

`remoteprocN` 编号取决于探测顺序，在不同板上可能不同。请按名称选择实时核。[构建和运行固件](#core67-real-time-cores-build-and-run--find-the-core)列出了在一块 Core67-EVM 上观察到的编号。

出厂镜像不含两个应用实时核的固件。若启动时缺少默认固件文件，对应核心会保持 `offline` 状态。

#### 预留内存 {#core67-real-time-cores-overview--memory-reserved-for-the-cores}

设备树为每个核预留了 DDR 地址空间。Linux 将两个应用 R5F 核各自区域的首个 MiB 留给 DMA，起始地址分别为 `0xa1000000` 和 `0xa2000000`。

| 地址范围 | 用途 |
| --- | --- |
| `0xa0000000`–`0xa00fffff`（预留节点 `memory@a0000000`） | 设备管理器核的 1 MiB DMA 池，禁止使用 |
| `0xa0100000`–`0xa0ffffff` | 设备管理器核专用，其 ELF 将栈放在 `0xa0ffac00`–`0xa0ffffff`，禁止使用 |
| `0xa1000000`–`0xa10fffff` | MCU R5F 的 1 MiB DMA 区，加载段不能占用 |
| `0xa1100000`–`0xa13effff` 和 `0xa1400000`–`0xa1ffffff` | MCU R5F 固件加载段 |
| `0xa13f0000`–`0xa13fffff` | 64 KiB 保护区，禁止访问 |
| `0xa2000000`–`0xa20fffff` | MAIN R5F 的 1 MiB DMA 区，加载段不能占用 |
| `0xa2100000`–`0xa2ffffff` | MAIN R5F 固件加载段 |
| `0xa5000000`–`0xa6bfffff` | MCU 与 MAIN R5F 共享的 28 MiB 内存 |

!!! warning "警告"

    请逐段对照上表检查 DDR 加载段，包括每段的结束地址。运行期间越界写入可能损坏其他固件或 Linux。


可以在开发板的启动日志中核对这些预留区。从上电到登录提示符的完整日志见[存储与启动](#core67-system-configuration-storage-and-boot--full-boot-log)。保护区对应的记录如下。

**输出示例**

```text
[    0.000000] OF: reserved mem: 0x00000000a13f0000..0x00000000a13fffff (64 KiB) nomap non-reusable memory@a13f0000
```

#### 构建并加载固件 {#core67-real-time-cores-overview--build-and-load-your-firmware}

使用面向 J722S 的 TI MCU+ SDK 构建固件，将加载段链接到以上地址范围。详见 [SDK 配置](#core67-real-time-cores-sdk-setup)。

从 Linux 加载和启动固件的操作见[构建和运行固件](#core67-real-time-cores-build-and-run)。

固件与 Linux 之间的消息交互见[与 Linux 通信（RPMsg）](#core67-real-time-cores-rpmsg)。

#### 注意事项 {#core67-real-time-cores-overview--points-to-keep-in-mind}

- Core67 没有 C75 核。
- Linux 将 MCU_UART0 用作 `ttyS1`（RS-485 的 P7 端口）。请关闭固件或示例中使用该串口的日志输出，以免同时访问。

下一节请看 [SDK 配置](#core67-real-time-cores-sdk-setup)。

### SDK 配置 {#core67-real-time-cores-sdk-setup}

使用面向 J722S 的 TI MCU+ SDK 在计算机上构建 R5F 固件。开发板只运行构建好的固件，详见[构建和运行固件](#core67-real-time-cores-build-and-run)。

#### 两套 SDK 的分工 {#core67-real-time-cores-sdk-setup--the-two-sdks}

| SDK | 用途 |
| --- | --- |
| Core67 SDK V1.0.0（[github.com/inhandnet/Core67](https://github.com/inhandnet/Core67)） | 构建开发板的启动固件、Linux 内核和系统镜像，不构建用户的 R5F 应用 |
| TI MCU+ SDK for J722S | 构建 R5F 固件，提供编译器、SysConfig 和 IPC 示例 |

Core67 SDK V1.0.0 基于 TI Processor SDK Linux for J722S 11.02.02.05。该 SDK 提供开发板的 Linux 和启动源码，不用于构建 R5F 应用固件。

#### 构建前的准备 {#core67-real-time-cores-sdk-setup--before-you-build}

**1.** 在主机上安装面向 J722S 的 TI MCU+ SDK，按该 SDK 的 TI 入门指南配置编译器和 SysConfig。
**2.** 在构建前对照 Core67 的内存布局检查固件地址。加载段应链接到[概述](#core67-real-time-cores-overview)中列出的可用地址，避开 DMA 区、保护区和设备管理器的内存。
**3.** 如以 TI IPC 回显示例为起点，请先关闭 MCU_UART0 的日志输出。Linux 已将这个串口用作 `ttyS1`（RS-485 的 P7 端口）。

!!! warning "警告"

    即使固件能够加载，运行时写入该核预留区之外的内存仍可能损坏其他固件或 Linux。请检查各加载段及其结束地址。


!!! note "说明"

    Core67 SDK 的 README 第 10.1 节“Run Firmware on a Real-Time Core”列出了各核的固件文件名和 DDR 范围。构建前请据此核对链接器配置。


#### 构建产物 {#core67-real-time-cores-sdk-setup--what-you-build}

构建结果是 R5F 的 ELF 固件文件，例如 `my-firmware.xer5f`。将该文件复制到开发板，按[构建和运行固件](#core67-real-time-cores-build-and-run)中的说明通过 remoteproc 加载。开发板上显示 `running` 且跟踪日志有输出，说明固件已启动。

出厂镜像不含两个应用实时核的固件，第一次需要手动加载。如需每次开机自动启动，请使用 Linux 为该核指定的文件名，将固件保存到 `/lib/firmware`。文件名见[概述](#core67-real-time-cores-overview--which-cores-you-can-use)。

下一节请看[构建和运行固件](#core67-real-time-cores-build-and-run)。

### 构建和运行固件 {#core67-real-time-cores-build-and-run}

在 Linux 下可为 Cortex-R5F 核加载固件、启动和停止实时核、读取日志并设置开机自启，无需 JTAG 调试器。先按 [SDK 配置](#core67-real-time-cores-sdk-setup)在计算机上使用面向 J722S 的 TI MCU+ SDK 构建固件，再通过 SSH 或串口控制台在开发板上完成以下操作。

#### 查找实时核 {#core67-real-time-cores-build-and-run--find-the-core}

列出远程处理器。

**在开发板上执行**

```bash
grep . /sys/class/remoteproc/remoteproc*/name
```

不同板上的 `remoteproc` 编号可能不同。请按名称选核。MCU R5F 对应 `79000000.r5f`，MAIN R5F 对应 `78400000.r5f`。`78000000.r5f` 是设备管理器核，不能从 Linux 为它加载固件。

在运行 V1.0.0 的 Core67-EVM 上，启动日志显示的编号如下。

**输出示例**

```text
[    7.301300] remoteproc remoteproc0: 79000000.r5f is available
[    7.447439] remoteproc remoteproc2: 78400000.r5f is available
```

出厂镜像没有为两个应用核预装固件，因此 remoteproc 将二者列为可用，但不加载固件。从上电到登录提示符的完整记录见“存储与启动”中的[完整启动日志](#core67-system-configuration-storage-and-boot--full-boot-log)。

以下示例使用 `remoteproc2`，请换成实际查到的编号。

#### 启动固件 {#core67-real-time-cores-build-and-run--start-the-firmware}

**1.** 将固件复制到开发板，并为实时核指定该文件。

**在开发板上执行**

```bash
sudo cp my-firmware.xer5f /lib/firmware/
echo my-firmware.xer5f | sudo tee /sys/class/remoteproc/remoteproc2/firmware
```

**2.** 启动实时核。

**在开发板上执行**

```bash
echo start | sudo tee /sys/class/remoteproc/remoteproc2/state
```

**3.** 确认状态为 `running`，然后读取固件日志。

**在开发板上执行**

```bash
cat /sys/class/remoteproc/remoteproc2/state
sudo cat /sys/kernel/debug/remoteproc/remoteproc2/trace0
```

**4.** 如需停止实时核，执行以下命令。

**在开发板上执行**

```bash
echo stop | sudo tee /sys/class/remoteproc/remoteproc2/state
```

#### 开机自动启动 {#core67-real-time-cores-build-and-run--start-at-every-boot}

Linux 从 `/lib/firmware` 按固定文件名为各核加载固件。各核对应的文件名见[可用的实时核](#core67-real-time-cores-overview--which-cores-you-can-use)。

按对应核心要求的名称，将固件文件或指向该文件的符号链接放到 `/lib/firmware` 下。出厂镜像不含这些文件，在添加之前，相应核心开机时会保持 `offline` 状态。启动时请核对文件名、符号链接目标和文件是否存在。

#### 使用 TI IPC 回显示例 {#core67-real-time-cores-build-and-run--using-a-ti-ipc-echo-example}

!!! warning "警告"

    运行 J722S IPC 回显示例前，先核对内存布局，仅与正在运行的对端同步。反复向未运行的对端请求同步可能填满邮箱，导致后续重启卡住。


运行前请阅读概述中的[注意事项](#core67-real-time-cores-overview--points-to-keep-in-mind)。Linux 将 MCU_UART0 用作 `ttyS1`（RS-485 的 P7 端口）。请关闭示例在此串口上的日志输出，以免与 Linux 同时访问。

#### 故障排查 {#core67-real-time-cores-build-and-run--troubleshooting}

| 现象 | 处理方法 |
| --- | --- |
| `can't stop rproc: -16` | 确认远端固件会响应停止请求。重启开发板前，请保存其跟踪日志和内核日志。 |
| `Direct firmware load for j722s-mcu-r5f0_0-fw failed`（或 `main`） | 如需使用该核，请检查固件文件名和路径。V1.0.0 默认启动时不会打印此行。remoteproc 会跳过缺失的可选固件，对应核心保持 `offline` 状态。手动启动没有固件文件的核心仍会触发此提示。 |
| 开机后核心保持 `offline` 状态 | 检查固件文件名、符号链接目标及文件在启动时是否可用。 |

固件与 Linux 之间的消息交互见[与 Linux 通信（RPMsg）](#core67-real-time-cores-rpmsg)。

### 与 Linux 通信（RPMsg） {#core67-real-time-cores-rpmsg}

RPMsg 在 R5F 固件和 Linux 之间传递消息。Linux 程序可以借此向固件发送命令并接收返回结果。

#### 板端配置 {#core67-real-time-cores-rpmsg--what-is-set-up-on-the-board}

RPMsg 的相关组件均编译为内核模块。

| 模块 | 内核配置 | 作用 |
| --- | --- | --- |
| `ti_k3_r5_remoteproc` | `CONFIG_TI_K3_R5_REMOTEPROC=m` | 加载并启动 R5F 固件 |
| OMAP mailbox | `CONFIG_OMAP2PLUS_MBOX=m` | 在 Linux 与 R5F 之间传递中断 |
| `rpmsg_ctrl` | `CONFIG_RPMSG_CTRL=m` | 允许 Linux 应用创建端点 |
| `rpmsg_char` | `CONFIG_RPMSG_CHAR=m` | 为应用的每个端点提供一个设备 |

固件端由用户使用面向 J722S 的 TI MCU+ SDK 构建。

#### 加载 RPMsg 模块 {#core67-real-time-cores-rpmsg--load-the-rpmsg-modules}

在运行与实时核通信的应用之前，加载以下模块。

**在开发板上执行**

```bash
sudo modprobe rpmsg_ctrl rpmsg_char
```

运行 `lsmod | grep rpmsg` 确认模块已加载。

#### 端到端通信测试 {#core67-real-time-cores-rpmsg--test-the-path-end-to-end}

**1.** 使用面向 J722S 的 TI MCU+ SDK 构建 IPC 回显固件。运行前按[使用 TI IPC 回显示例](#core67-real-time-cores-build-and-run--using-a-ti-ipc-echo-example)的要求检查内存布局，仅与正在运行的对端同步。
**2.** 在选定的核心上加载并启动固件，详见[构建和运行固件](#core67-real-time-cores-build-and-run)。
**3.** 从 Linux 运行 MCU+ SDK 的回显测试，确认每条发出的消息都能原样返回。

固件启动并通告 RPMsg 端点时，内核会记录一行 `virtio_rpmsg_bus ... creating channel`。[查找实时核](#core67-real-time-cores-build-and-run--find-the-core)中的启动日志片段展示了设备管理器核在启动时通告的两个通道。出厂镜像不在两个应用核上启动固件，因此在用户固件运行并添加通道前，只有这两个 RPMsg 通道。

本节介绍消息传递路径和验证步骤，没有提供往返时间的实测数据。请使用自己的固件，在预期负载下测量延迟。

## 硬件开发 {#core67-hardware-development}

本节介绍如何基于 Core67 核心板和 Core67-EVM 底板进行硬件设计，涵盖接口与引脚定义、供电与温度、尺寸、原理图和硬件版本。

请先阅读[概述与规格](#core67-hardware-development-overview)，了解核心板的主要器件和评估套件。

- [概述与规格](#core67-hardware-development-overview)
- [硬件接口](#core67-hardware-development-hardware-interfaces)
- [供电与散热](#core67-hardware-development-power-and-thermal)
- [机械结构](#core67-hardware-development-mechanical)
- [原理图](#core67-hardware-development-schematics)
- [硬件版本](#core67-hardware-development-hardware-revisions)

### 概述与规格 {#core67-hardware-development-overview}

Core67 是一款基于 TI AM6734 的核心板。它可以驱动两块单链路 LVDS 显示屏或一块双链路 LVDS 显示屏，同时还能驱动一块 MIPI DSI 显示屏。核心板还提供一台五端口以太网交换机、5 路 CAN FD 和两个可运行用户固件的实时核，适用于工业人机界面（HMI）、多屏终端、工业控制和边缘计算网关设计。

![Core67 核心板元器件面](images/core67-som-a6ab.webp)

#### 主要器件 {#core67-hardware-development-overview--main-components}

| 器件或项目 | 型号或参数 |
|---|---|
| SoC | TI AM6734，4 个 Arm Cortex-A53 核心，最高 1.4 GHz，3 个 Arm Cortex-R5F 核心，最高 800 MHz |
| 内存 | 1 GB LPDDR4，32 位 |
| 存储 | 8 GB eMMC 5.1，8 位 |
| 以太网 | 核心板上的交换机提供 5 路 10/100 Mbps 接口，另有 1 路 RGMII 用于连接底板上的千兆 PHY |
| 现场总线 | 5 路 CAN FD，处理器提供 4 路，核心板上的控制器提供 1 路 |
| 核心板电源输入 | 3.3 V 直流，4 A |
| 板对板连接器 | 2 个 Amphenol BergStak，间距 0.8 mm，每个 160 针，共 320 针 |
| 核心板尺寸 | 80 mm × 60 mm |

AM6734 配有实时核，没有 GPU 或视频编解码器。由于接口共用引脚，所列接口无法全部同时使用。引脚、电平和复用功能见 [Core67 引脚定义文档](#core67-resource-download)。

#### 评估套件 {#core67-hardware-development-overview--evaluation-kit}

Core67-EVK 套件中的 Core67 核心板已安装在 Core67-EVM 评估板上。EVM 通过标准连接器引出核心板的各个接口，无需先设计底板即可评估核心板。

| 套件组成 | 功能和接口 |
|---|---|
| Core67 核心板 | 本文档介绍的核心板 |
| Core67-EVM 评估板 | 12 V 直流输入、1 路千兆以太网、5 路 10/100 Mbps 以太网、调试 UART、8 路 RS-485、6 路 CAN FD、2 路 LVDS 显示接口（J5、J6）、1 路 MIPI DSI 显示接口（JP1）、4 路 MIPI CSI-2 摄像头接口、耳麦插孔、USB 3.0 主机接口、microSD 卡槽、用于 NVMe 硬盘的 M.2 插槽、Wi-Fi 和用于 4G 模块的 Mini PCIe 插槽 |

![Core67-EVM 评估板](images/core67-evm-2821.webp)

V1.0.0 默认软件仅启用连接器 J5 上的 1024 × 600 LVDS 屏，未启用第二路 LVDS 接口 J6 和 MIPI DSI 接口 JP1。显示驱动将 `LVDS-1` 的状态报告为 `connected`，这只能说明驱动已经加载。此版本尚未在实际接入 LVDS 屏的情况下进行测试。请参阅[显示与音频](#core67-core-os-display-and-audio)和 [Core67 兼容性清单](#core67-application-deployment-works-with)。

EVM 的连接器位置、引脚表和检查命令见[硬件接口](#core67-hardware-development-hardware-interfaces)。

#### 延伸阅读 {#core67-hardware-development-overview--where-to-go-next}

- [硬件接口](#core67-hardware-development-hardware-interfaces)介绍连接器位置、引脚表、电平和检查命令。
- [供电与散热](#core67-hardware-development-power-and-thermal)介绍供电要求和温度传感器。
- [机械结构](#core67-hardware-development-mechanical)介绍尺寸、安装孔和连接器。
- [原理图](#core67-hardware-development-schematics)列出已发布的原理图文件和图纸页码索引。
- [硬件版本](#core67-hardware-development-hardware-revisions)列出文档版本，并介绍如何识别板卡和软件版本。
- [资源下载](#core67-resource-download)提供规格书、引脚定义文档和固件文件。

#### 规格 {#core67-hardware-development-overview--specifications}

| 规格项 | 参数 |
| --- | --- |
| 处理器 | TI AM6734，四核 Arm Cortex-A53，1.4 GHz |
| 内存 | 1 GB LPDDR4 |
| 存储 | 8 GB eMMC 5.1 |
| 操作系统 | Debian 13 |
| 接口 | 5 路 CAN FD、9 路 UART、1 路 PCIe Gen3 x1、1 路 USB 3.1 Gen1、1 路 USB 2.0、2 路 LVDS、1 路 MIPI DSI、4 路 MIPI CSI-2 |
| 尺寸 | 80 mm × 60 mm |
| 供电 | 3.3 V 直流 |
| 工作温度 | -25 至 85 °C |
| 应用场景 | 工业 HMI、多屏终端、工业控制、边缘计算网关 |
| 实时核 | 3 个 Arm Cortex-R5F 核心，800 MHz，其中两个可运行用户固件 |
| 连接器 | 2 个 160 针 Amphenol BergStak 板对板连接器，间距 0.8 mm |
| 以太网 | 5 路 10/100 Mbps 接口、1 路 RGMII |
| USB | 1 路 USB 3.1 Gen1、1 路 USB 2.0 |
| UART | 9 路 UART |
| 摄像头 | 4 路 MIPI CSI-2，每路最多 4 条数据通道，每条最高 2.5 Gbit/s |
| LVDS | 双链路，最高 3840 × 1080 @ 60 Hz |
| MIPI DSI | 4 条数据通道，最高 3840 × 1080 @ 60 Hz |
| PCIe | 1 路 Gen3 x1 |
| SPI | 2 路 SPI，每路 2 个片选信号 |
| I2C | 3 路 I2C |
| SD 和 SDIO | 2 路 MMC，支持 SD 3.0 和 SDIO 3.0 |
| 可选内存 | 最高 8 GB LPDDR4 |
| 可选存储 | 最高 32 GB eMMC |
| 底板连接器 | 2 个 Amphenol 61082-161402PLF，对接高度 5 mm |
| 引脚复用 | 接口共用引脚，无法全部同时使用 |

#### 软件 {#core67-hardware-development-overview--software}

| 项目 | 参数 |
| --- | --- |
| SDK 版本 | V1.0.0 |
| SDK 仓库 | https://github.com/inhandnet/Core67 |
| Linux 内核 | 6.12.57，启用 PREEMPT&#95;RT 的 TI Linux |
| 引导程序 | U-Boot 2025.01 |
| 根文件系统 | Debian 13（arm64），只读根文件系统叠加可写层 |
| 系统更新 | 使用 RAUC 进行带签名的 A/B 更新 |
| 容器支持 | Docker |
| 可信固件 | TF-A 2.13、OP-TEE 4.7 |
| 系统完整性 | 签名启动镜像和 dm-verity |
| 实时核固件 | 由 Linux 通过 remoteproc 加载，通过 RPMsg 传递消息 |
| 镜像安装 | 使用 SD 卡安装程序将镜像写入 eMMC |
| 构建主机 | Ubuntu 24.04 LTS（x86&#95;64） |

#### 评估板 {#core67-hardware-development-overview--evaluation-board}

| 项目 | 参数 |
| --- | --- |
| 评估板 | Core67-EVM |
| 套件 | Core67-EVK |
| 套件内容 | Core67 核心板和 Core67-EVM 评估板 |
| 电源输入 | 12 V 直流，直流电源插座（J1） |
| 以太网 | 1 个 10/100/1000 Mbps RJ45 网口（J8）、5 个 10/100 Mbps RJ45 网口（J9、J10） |
| 无线通信 | Wi-Fi 模块、用于 4G 模块的 Mini PCIe 插槽及配套的 Micro SIM 卡槽 |
| USB | 1 个 USB 3.0 Type-A 主机接口（USB1） |
| 串口 | 1 路调试 UART（J4）、8 路 RS-485（J12） |
| CAN | 6 路 CAN FD，接线端子（J13） |
| 显示 | 2 路 LVDS，40 针 FPC（J5、J6），1 路 MIPI DSI，22 针 FPC（JP1）。默认软件驱动接在 J5 上的 1024 × 600 显示屏 |
| 摄像头 | 4 路 MIPI CSI-2，22 针 FPC（JP2 至 JP5） |
| 音频 | 3.5 mm 耳麦插孔（J7）、TLV320AIC3106 音频编解码器 |
| 存储 | microSD 卡槽、用于 NVMe 硬盘的 M.2 Key M 插槽 |
| 实时时钟 | 兼容 PCF8563，无电池 |
| 按钮 | 复位按钮（SW1）、用户按钮（SW2） |

### 硬件接口 {#core67-hardware-development-hardware-interfaces}

本页介绍如何连接和检查 Core67-EVM 底板及 Core67 核心板的各个接口。请先在接口位置图中找到连接器，核对信号电平后再接线，然后执行检查命令。

![Core67-EVM 接口位置图](images/core67-evm-references-57fe.webp)

!!! warning "接线前请断电"

    连接或移动导线、排线前，请先断开电源。核心板连接器上的大部分信号为 3.3 V，RGMII1、MDIO（J2）和 MMC2（J1）为 1.8 V。请勿用 3.3 V 驱动 1.8 V 引脚，也不要在任何信号引脚上施加 5 V 电压。


!!! note "说明"

    本页的引脚表和命令已在运行 V1.0 固件镜像（Linux 6.12.57）的 Core67-EVM 上核对。设备名来自该板的启动日志。下文已标明未纳入 V1.0.0 板测的接口，请在自己的板卡上运行检查命令进行验证。


#### 接口位置图 {#core67-hardware-development-hardware-interfaces--connector-map}

| 位号 | 接口 | 连接器 |
|---|---|---|
| J8 | 千兆以太网 | RJ45，10/100/1000 Mbps |
| J9 | 4 路以太网 | 4 个 RJ45，10/100 Mbps，连接核心板上的交换机 |
| J10 | 1 路以太网 | RJ45，10/100 Mbps，连接核心板上的交换机 |
| SW1 | 复位按钮 | 用于复位核心板 |
| SW2 | 用户按钮，标有 RECOVERY | 默认软件将其作为按键上报 |
| JP5 | MIPI CSI-2 摄像头 3 | 22 针 FPC，间距 0.5 mm |
| JP3 | MIPI CSI-2 摄像头 2 | 22 针 FPC，间距 0.5 mm |
| JP4 | MIPI CSI-2 摄像头 1 | 22 针 FPC，间距 0.5 mm |
| JP2 | MIPI CSI-2 摄像头 0 | 22 针 FPC，间距 0.5 mm |
| JP1 | MIPI DSI 显示屏 | 22 针 FPC，间距 0.5 mm，立式 |
| J4 | 调试 UART，用作系统控制台 | 1 × 3 排针，间距 2.54 mm，信号电平 3.3 V |
| CON1 | Wi-Fi 天线 | SMA |
| J14 | 通信模块天线 | SMA 安装位 |
| U11 | microSD 卡 | 卡槽 |
| USB1 | USB 3.0 主机 | USB Type-A |
| J2、J3 | Core67 核心板连接器 | 2 个 160 针板对板连接器，间距 0.8 mm |
| U50 | NVMe 硬盘 | M.2 Key M 插槽 |
| U51 | 蜂窝通信模块，仅支持 USB 2.0 信号 | Mini PCIe 插槽 |
| U52 | SIM 卡 | Micro SIM，按压弹出式 |
| D14 | 状态和电源指示灯 | 绿色和红色 LED 各一颗，上下叠放，由软件控制 |
| J13 | 6 路 CAN | 2 × 10 接线端子，间距 3.5 mm |
| J12 | 8 路 RS-485 | 2 × 10 接线端子，间距 3.5 mm |
| J7 | CTIA 标准耳麦 | 3.5 mm 插孔 |
| J1 | 12 V 直流电源输入 | 直流电源插座，中心触点为正极 |

#### Core67 核心板 {#core67-hardware-development-hardware-interfaces--the-core67-module}

核心板通过 J1 和 J2 两个 Amphenol BergStak 板对板连接器与底板相连，每个连接器有 160 个引脚。核心板 J1 与 EVM 的 J2 对接，核心板 J2 与 EVM 的 J3 对接。[Core67 引脚定义文档](#core67-resource-download)列出了所有引脚及其电平、复用功能和启动模式注意事项。

设计底板时请注意以下几点。

- 核心板的 3.3 V 电源通过 VCC_3V3_MAIN 输入，使用 J1 的 1 至 15 号引脚中的奇数引脚。请参阅[供电与散热](#core67-hardware-development-power-and-thermal)。
- VCC_5V（J1.17）为核心板上的 SD 卡接口稳压器供电。仅当底板使用 MMC1 接口时才接入 5 V。
- VDD_SD_DV（J1.19）是为 MMC1 上拉电阻供电的输出端，电压在 3.3 V 和 1.8 V 之间切换。请勿向该引脚供电，也不要用它给卡片供电。
- EN_3V3_VIO（J1.23）是核心板的输出信号，用于使能底板的 3.3 V 电源。
- 核心板上的 I2C0、I2C1 和 MCU_I2C0 已通过 2.2 kΩ 电阻上拉至 3.3 V。在底板上增加上拉电阻前，请考虑已有上拉电阻的影响。
- USB、PCIe、LVDS、MIPI、以太网和参考时钟引脚为差分对，请勿用作通用 I/O。
- USB0_VBUS（J1.155）和 USB1_VBUS（J1.156）不得直接接入 5 V VBUS。请参考 Core67-EVM 原理图，使用电阻分压电路。
- NC 引脚 J1.25 至 J1.28、J2.156 和 J2.158 应悬空。
- 启动模式引脚 J1.37 和 J1.39 分别为 GPIO0_29 和 GPIO0_30。复位时，SoC 将这两个引脚分别作为 BOOTMODE14 和 BOOTMODE15 读取。核心板通过 10 kΩ 电阻将它们下拉。复位时，底板电路不得改变这两个引脚的电平。

#### 调试控制台 {#core67-hardware-development-hardware-interfaces--debug-console}

J4 是系统控制台接口，采用 1 × 3 排针，信号电平为 3.3 V。控制台设备为 `ttyS2`，波特率为 115200，8 个数据位，无校验，1 个停止位。请使用 3.3 V USB-UART 适配器，切勿使用 RS-232 适配器。

| J4 引脚 | 板上标识 | 信号 | 电平 |
|---|---|---|---|
| 1 | RX | DBG_UART0_RX_3V3 | 3.3 V |
| 2 | TX | DBG_UART0_TX_3V3 | 3.3 V |
| 3 | GND | GND | — |

引脚 1 是板卡的接收端，请接到适配器的 TX 引脚。引脚 2 是板卡的发送端，请接到适配器的 RX 引脚。接线图、终端操作步骤和首次登录示例见[首次启动](#core67-getting-started-first-boot)。

#### 以太网 {#core67-hardware-development-hardware-interfaces--ethernet}

J8 是一个 10/100/1000 Mbps RJ45 网口，由 RGMII 接口和板载千兆 PHY 驱动。J9 和 J10 共提供 5 个 10/100 Mbps RJ45 网口，连接到核心板上的以太网交换机。

V1.0.0 的启动日志显示，千兆网口通过 TI DP83867 PHY 建立连接，设备名为 `end0`，速率为 1 Gbps。交换机接口以固定链路模式建立连接，设备名为 `end1`，速率为 100 Mbps。千兆网口和其中一个 10/100 Mbps 交换机网口通过了 V1.0.0 板测，其他交换机网口尚未测试。

执行以下命令，列出板卡的网络接口及其地址。

**在开发板上执行**

```bash
ip -br address
```

测试板接入蜂窝通信模块后，输出如下。

**输出示例**

```text
lo               UNKNOWN        127.0.0.1/8 ::1/128
end0             UP             192.0.2.162/24 fe80::200:5eff:fe00:5301/64
end1             UP             192.168.4.100/24
can0             DOWN
can1             DOWN
can2             DOWN
can3             DOWN
can4             DOWN
can5             DOWN
wlan0            DOWN
ppp0             UNKNOWN        192.0.2.158 peer 192.0.2.1/32
```

通过 SSH 连接时，请将 BOARD_IP 替换为上述命令显示的 `end0` 地址，具体方法见[远程访问](#core67-core-os-remote-access)。网络配置步骤见[网络](#core67-core-os-network)。

#### RS-485 {#core67-hardware-development-hardware-interfaces--rs-485}

J12 是 2 × 10 接线端子，提供 8 路 RS-485。板上每路均配有 120 Ω 终端电阻和 750 Ω 偏置电阻，无法断开，因此请将板卡接在总线一端。各端口均未隔离。靠近板边的外排为奇数引脚，内排为偶数引脚。

8 路端口均采用半双工模式，方向控制方式因端口而异。

- `ttyS5`（端口 3）和 `ttyS8`（端口 6）自动切换收发方向。
- 其余 6 路端口（`ttyS0`、`ttyS1`、`ttyS3`、`ttyS4`、`ttyS6`、`ttyS7`）需要应用程序在发送时将 RTS 拉低，在监听时将 RTS 拉高。

各端口的控制方式见 [GPIO 与外设](#core67-application-development-gpio-and-peripherals--uart-and-rs-485)中的方向控制表。

| 引脚 | 信号 | 端口 | Linux 设备 |
|---|---|---|---|
| 1 / 3 | P1_RS485_A / P1_RS485_B | 端口 1，A 线和 B 线 | ttyS3 (UART1) |
| 2 / 4 | P2_RS485_A / P2_RS485_B | 端口 2，A 线和 B 线 | ttyS4 (UART2) |
| 5 / 6 | GND | 接地 | — |
| 7 / 9 | P3_RS485_A / P3_RS485_B | 端口 3，A 线和 B 线 | ttyS5 (UART3) |
| 8 / 10 | P4_RS485_A / P4_RS485_B | 端口 4，A 线和 B 线 | ttyS6 (UART4) |
| 11 / 13 | P5_RS485_A / P5_RS485_B | 端口 5，A 线和 B 线 | ttyS7 (UART5) |
| 12 / 14 | P6_RS485_A / P6_RS485_B | 端口 6，A 线和 B 线 | ttyS8 (UART6) |
| 15 / 16 | GND | 接地 | — |
| 17 / 19 | P7_RS485_A / P7_RS485_B | 端口 7，A 线和 B 线 | ttyS1 (MCU_UART0) |
| 18 / 20 | P8_RS485_A / P8_RS485_B | 端口 8，A 线和 B 线 | ttyS0 (WKUP_UART0) |

连接端口 1 时，将引脚 1 接到设备的 A（+）端，引脚 3 接到 B（−）端，引脚 5 接到设备地。其他端口也按 A、B、地线的对应关系接线。

![RS-485 接线图，J12 引脚 1 P1_RS485_A 接设备 A 端，引脚 3 P1_RS485_B 接设备 B 端，引脚 5 GND 接设备地](images/rs485-wiring-on-j12-1e49.webp)

RS-485 已通过 V1.0.0 板测。

执行以下命令列出系统中的串口设备。

**在开发板上执行**

```bash
ls /dev | grep -E '^tty[A-Z]'
```

系统会创建 `ttyS0` 至 `ttyS11` 的串口设备。`ttyS2` 用作调试控制台，RS-485 端口使用 `ttyS0`、`ttyS1` 和 `ttyS3` 至 `ttyS8`，`ttyS9` 至 `ttyS11` 未引出到连接器。在 U51 中插入蜂窝通信模块后，会增加 `ttyUSB` 设备，示例如下。

**输出示例**

```text
ttyS0
ttyS1
ttyS10
ttyS11
ttyS2
ttyS3
ttyS4
ttyS5
ttyS6
ttyS7
ttyS8
ttyS9
ttyUSB0
ttyUSB1
ttyUSB2
ttyUSB3
ttyUSB4
ttyUSB5
```

#### CAN {#core67-hardware-development-hardware-interfaces--can}

J13 是 2 × 10 接线端子，提供 6 路 CAN FD。板上每路均配有 120 Ω 终端电阻，无法断开，因此请将板卡接在总线一端。各端口均未隔离，引脚 5 和 6 为地。

| 引脚 | 信号 | 端口 | Linux 设备 |
|---|---|---|---|
| 1 / 3 | P1_CAN_H / P1_CAN_L | 端口 1，CAN 高线和低线 | can2 (MCAN0) |
| 2 / 4 | P2_CAN_H / P2_CAN_L | 端口 2，CAN 高线和低线 | can3 (MCAN1) |
| 5 / 6 | GND | 接地 | — |
| 7 / 9 | P3_CAN_H / P3_CAN_L | 端口 3，CAN 高线和低线 | can5（核心板控制器） |
| 8 / 10 | P4_CAN_H / P4_CAN_L | 端口 4，CAN 高线和低线 | can0 (MCU_MCAN0) |
| 11 / 13 | P5_CAN_H / P5_CAN_L | 端口 5，CAN 高线和低线 | can1 (MCU_MCAN1) |
| 12 / 14 | P6_CAN_H / P6_CAN_L | 端口 6，CAN 高线和低线 | can4（EVM 控制器） |
| 17 至 20 | NC | 未连接 | — |

![CAN 接线图，J13 引脚 1 接设备 CAN H，引脚 3 接 CAN L，引脚 5 接 GND](images/can-wiring-on-j13-37e7.webp)

V1.0.0 的启动日志显示，4 个片上 `m_can` 控制器注册为 `can0` 至 `can3`，SPI 总线上的两个 MCP2518FD 控制器注册为 `can4` 和 `can5`。CAN 和 CAN FD 均已通过 V1.0.0 板测。在使用 `ip link set` 配置端口前，所有端口都处于关闭状态。

执行以下命令列出板卡的 CAN 控制器。

**在开发板上执行**

```bash
ip -details link show type can
```

**输出示例**

```text
4: can0: <NOARP,ECHO> mtu 16 qdisc noop state DOWN mode DEFAULT group default qlen 10
    link/can  promiscuity 0 allmulti 0 minmtu 16 maxmtu 16
    can state STOPPED (berr-counter tx 0 rx 0) restart-ms 0
	  m_can: tseg1 2..256 tseg2 2..128 sjw 1..128 brp 1..512 brp_inc 1
	  m_can: dtseg1 1..32 dtseg2 1..16 dsjw 1..16 dbrp 1..32 dbrp_inc 1
	  clock 20000000 numtxqueues 1 numrxqueues 1 gso_max_size 65536 gso_max_segs 65535 tso_max_size 65536 tso_max_segs 65535 gro_max_size 65536 gso_ipv4_max_size 65536 gro_ipv4_max_size 65536 parentbus platform parentdev 4e08000.can
5: can1: <NOARP,ECHO> mtu 16 qdisc noop state DOWN mode DEFAULT group default qlen 10
    link/can  promiscuity 0 allmulti 0 minmtu 16 maxmtu 16
    can state STOPPED (berr-counter tx 0 rx 0) restart-ms 0
	  m_can: tseg1 2..256 tseg2 2..128 sjw 1..128 brp 1..512 brp_inc 1
	  m_can: dtseg1 1..32 dtseg2 1..16 dsjw 1..16 dbrp 1..32 dbrp_inc 1
	  clock 20000000 numtxqueues 1 numrxqueues 1 gso_max_size 65536 gso_max_segs 65535 tso_max_size 65536 tso_max_segs 65535 gro_max_size 65536 gso_ipv4_max_size 65536 gro_ipv4_max_size 65536 parentbus platform parentdev 4e18000.can
6: can2: <NOARP,ECHO> mtu 16 qdisc noop state DOWN mode DEFAULT group default qlen 10
    link/can  promiscuity 0 allmulti 0 minmtu 16 maxmtu 16
    can state STOPPED (berr-counter tx 0 rx 0) restart-ms 0
	  m_can: tseg1 2..256 tseg2 2..128 sjw 1..128 brp 1..512 brp_inc 1
	  m_can: dtseg1 1..32 dtseg2 1..16 dsjw 1..16 dbrp 1..32 dbrp_inc 1
	  clock 80000000 numtxqueues 1 numrxqueues 1 gso_max_size 65536 gso_max_segs 65535 tso_max_size 65536 tso_max_segs 65535 gro_max_size 65536 gso_ipv4_max_size 65536 gro_ipv4_max_size 65536 parentbus platform parentdev 20701000.can
7: can3: <NOARP,ECHO> mtu 16 qdisc noop state DOWN mode DEFAULT group default qlen 10
    link/can  promiscuity 0 allmulti 0 minmtu 16 maxmtu 16
    can state STOPPED (berr-counter tx 0 rx 0) restart-ms 0
	  m_can: tseg1 2..256 tseg2 2..128 sjw 1..128 brp 1..512 brp_inc 1
	  m_can: dtseg1 1..32 dtseg2 1..16 dsjw 1..16 dbrp 1..32 dbrp_inc 1
	  clock 80000000 numtxqueues 1 numrxqueues 1 gso_max_size 65536 gso_max_segs 65535 tso_max_size 65536 tso_max_segs 65535 gro_max_size 65536 gso_ipv4_max_size 65536 gro_ipv4_max_size 65536 parentbus platform parentdev 20711000.can
8: can4: <NOARP,ECHO> mtu 16 qdisc noop state DOWN mode DEFAULT group default qlen 10
    link/can  promiscuity 0 allmulti 0 minmtu 16 maxmtu 16
    can state STOPPED (berr-counter tx 0 rx 0) restart-ms 0
	  mcp251xfd: tseg1 2..256 tseg2 1..128 sjw 1..128 brp 1..256 brp_inc 1
	  mcp251xfd: dtseg1 1..32 dtseg2 1..16 dsjw 1..16 dbrp 1..256 dbrp_inc 1
	  tdco 0..63
	  clock 20000000 numtxqueues 1 numrxqueues 1 gso_max_size 65536 gso_max_segs 65535 tso_max_size 65536 tso_max_segs 65535 gro_max_size 65536 gso_ipv4_max_size 65536 gro_ipv4_max_size 65536 parentbus spi parentdev spi0.0
9: can5: <NOARP,ECHO> mtu 16 qdisc noop state DOWN mode DEFAULT group default qlen 10
    link/can  promiscuity 0 allmulti 0 minmtu 16 maxmtu 16
    can state STOPPED (berr-counter tx 0 rx 0) restart-ms 0
	  mcp251xfd: tseg1 2..256 tseg2 1..128 sjw 1..128 brp 1..256 brp_inc 1
	  mcp251xfd: dtseg1 1..32 dtseg2 1..16 dsjw 1..16 dbrp 1..256 dbrp_inc 1
	  tdco 0..63
	  clock 20000000 numtxqueues 1 numrxqueues 1 gso_max_size 65536 gso_max_segs 65535 tso_max_size 65536 tso_max_segs 65535 gro_max_size 65536 gso_ipv4_max_size 65536 gro_ipv4_max_size 65536 parentbus spi parentdev spi2.0
```

CAN 配置步骤见 [GPIO 与外设](#core67-application-development-gpio-and-peripherals)。

#### USB 主机 {#core67-hardware-development-hardware-interfaces--usb-host}

USB1 是 USB 3.0 Type-A 主机连接器，引出核心板的 USB 3.1 Gen1 接口。USB 3.0 存储设备已通过 V1.0.0 板测。

#### Wi-Fi {#core67-hardware-development-hardware-interfaces--wi-fi}

EVM 上的 Wi-Fi 模块通过 SDIO 连接，设备名为 `wlan0`。天线接口为 SMA 连接器 CON1。Wi-Fi 扫描已通过 V1.0.0 板测，本次板测未包含 Wi-Fi 连接。网络配置步骤见[网络](#core67-core-os-network)。

#### 存储 {#core67-hardware-development-hardware-interfaces--storage}

U11 是 microSD 卡槽，可用于安装系统或扩展存储。插着通过验证的安装卡启动板卡时，安装程序会直接擦除 eMMC 用户区，不会提示确认。安装步骤和警告见[安装操作系统](#core67-getting-started-install-os)。eMMC 的设备名为 `mmcblk0`。V1.0.0 板测未包含 SD 卡存储功能。

U50 是 M.2 Key M 插槽，用于连接 PCIe Gen3 x1 NVMe 硬盘。V1.0.0 板测未包含 NVMe 硬盘，正式使用前请先通过 `lsblk` 检查已安装的硬盘。分区布局见[存储与启动](#core67-system-configuration-storage-and-boot)。

U51 是用于安装 USB 蜂窝通信模块的 Mini PCIe 插槽，仅引出 USB 2.0 和 SIM 信号，未连接 PCI Express 通道。SIM 卡插入按压弹出式 Micro SIM 卡槽 U52。安装在该插槽中的 LTE 模块已通过 V1.0.0 板测。

#### 显示 {#core67-hardware-development-hardware-interfaces--display}

J5 位于板卡底面，是用于连接第 1 路 LVDS 显示屏的 40 针 FPC 连接器，支持 I2C 触控。默认软件驱动接在 J5 上的 1024 × 600 显示屏。主要引脚如下表所示。

| J5 引脚 | 信号 | 电平 | 说明 |
|---|---|---|---|
| 1 至 3 | VCC5V_LCD | 5 V | 显示屏电源 |
| 5 | CH1_LVDS_BL_EN | 3.3 V，gpiochip0 / 11 | 背光使能，高电平有效 |
| 6 | CH1_LVDS_BL_PWM | 3.3 V，PWM | 背光亮度 |
| 11 | CH1_LVDS_RST_N | 3.3 V，gpiochip1 / 42 | 触控复位，低电平有效 |
| 12 | CH1_LVDS_INT_N | 3.3 V，gpiochip1 / 41 | 触控中断，低电平有效 |
| 20 至 33 | CH1_LVDS_A3 至 A0、时钟 | LVDS | 差分数据对和时钟 |
| 34 / 35 | I2C1_LVDS1_SDA / SCL | 3.3 V | 触控 I2C，地址为 0x70 的 I2C 多路复用器的通道 1 |
| 37 至 39 | VCC3V3_LCD | 3.3 V | 显示屏电源 |

!!! warning "接线前请核对显示屏排线"

    J5 的引脚 1 至 3 带有 5 V 电压。连接前请核对显示屏排线的引脚顺序。


J6 是用于连接第 2 路 LVDS 显示屏的 40 针 FPC 连接器。JP1 是用于连接 MIPI DSI 显示屏的 22 针 FPC 连接器，其电源使能信号为 gpiochip1 / 37，复位信号为 gpiochip1 / 40，触控 I2C 使用地址为 0x70 的多路复用器的通道 0。

默认软件未启用 MIPI DSI 和第 2 路 LVDS。V1.0.0 板测未包含 LVDS 显示、触摸屏或 MIPI DSI。J5、J6 和 JP1 的完整引脚表见 [EVM 引脚定义文档](#core67-resource-download)。

检查显示状态。

**在开发板上执行**

```bash
grep -Hs . /sys/class/drm/*/status
```

将 LVDS 显示屏接到 J5 后，测试板的输出如下。

**输出示例**

```text
/sys/class/drm/card0-LVDS-1/status:connected
```

显示配置步骤见[显示与音频](#core67-core-os-display-and-audio)。

#### 摄像头 {#core67-hardware-development-hardware-interfaces--cameras}

JP2 至 JP5 是间距为 0.5 mm 的 22 针 FPC 连接器，用于连接编号为 0 至 3 的 MIPI CSI-2 摄像头。JP2 和 JP4 的摄像头掉电控制信号分别为 gpiochip1 / 33 和 gpiochip1 / 34，JP3 和 JP5 分别为 gpiochip1 / 35 和 gpiochip1 / 36。MCLK 引脚仅作为测试点，不提供时钟。各摄像头的 I2C 总线分别连接到地址为 0x70 的 I2C 多路复用器的不同通道。JP2 使用通道 3，JP4 使用通道 4，JP3 使用通道 5，JP5 使用通道 6。

默认软件未启用摄像头，V1.0.0 板测也未包含摄像头。摄像头设置见[摄像头与视频](#core67-application-development-camera-and-video)。

#### 音频 {#core67-hardware-development-hardware-interfaces--audio}

J7 是 3.5 mm 耳麦插孔，触点按 CTIA 标准排列（L、R、GND、MIC），通过 TLV320AIC3106 音频编解码器工作。V1.0.0 板测未包含音频功能。

检查声卡。

**在开发板上执行**

```bash
cat /proc/asound/cards
```

**输出示例**

```text
 0 [Core67EVM      ]: simple-card - Core67-EVM
                      Core67-EVM
```

#### I2C 总线 {#core67-hardware-development-hardware-interfaces--i2c-buses}

**在开发板上执行**

```bash
i2cdetect -l
```

系统会创建 I2C 总线 `i2c-0`、`i2c-1`、`i2c-2` 和 `i2c-11`。此外还会创建 8 条复用总线 `i2c-3` 至 `i2c-10`，它们由 `i2c-2` 上地址为 0x70 的 PCA9548 开关引出。触控和摄像头连接器接到这些通道上。测试板的输出如下。

**输出示例**

```text
i2c-0	i2c       	OMAP I2C adapter                	I2C adapter
i2c-1	i2c       	OMAP I2C adapter                	I2C adapter
i2c-2	i2c       	OMAP I2C adapter                	I2C adapter
i2c-3	i2c       	i2c-2-mux (chan_id 0)           	I2C adapter
i2c-4	i2c       	i2c-2-mux (chan_id 1)           	I2C adapter
i2c-5	i2c       	i2c-2-mux (chan_id 2)           	I2C adapter
i2c-6	i2c       	i2c-2-mux (chan_id 3)           	I2C adapter
i2c-7	i2c       	i2c-2-mux (chan_id 4)           	I2C adapter
i2c-8	i2c       	i2c-2-mux (chan_id 5)           	I2C adapter
i2c-9	i2c       	i2c-2-mux (chan_id 6)           	I2C adapter
i2c-10	i2c       	i2c-2-mux (chan_id 7)           	I2C adapter
i2c-11	i2c       	OMAP I2C adapter                	I2C adapter
```

请在自己的系统上确认实际总线编号，不要直接套用示例中的编号。

#### GPIO {#core67-hardware-development-hardware-interfaces--gpio}

执行以下命令列出 GPIO 控制器及各控制器的 GPIO 线数。

**在开发板上执行**

```bash
gpiodetect
```

如何通过软件控制 GPIO 线，请参阅 [GPIO 与外设](#core67-application-development-gpio-and-peripherals)。

### 供电与散热 {#core67-hardware-development-power-and-thermal}

本页介绍 Core67 核心板和 Core67-EVM 底板的供电要求，以及读取板卡温度的方法。

#### 供电 {#core67-hardware-development-power-and-thermal--power-supply}

##### Core67 核心板 {#core67-hardware-development-power-and-thermal--core67-module}

| 项目 | 参数 |
|---|---|
| 主电源 | 3.3 V 直流，4 A |
| 输入引脚 | VCC_3V3_MAIN，J1 的 1 至 15 号引脚中的奇数引脚 |
| 5 V 输入 | VCC_5V（J1.17），仅当底板使用 MMC1 SD 卡接口时接入 |
| SD 卡 I/O 电源输出 | VDD_SD_DV（J1.19），在 3.3 V 和 1.8 V 之间切换 |
| 信号电平 | 大多数信号为 3.3 V，RGMII、MDIO 和 SDIO 为 1.8 V |

核心板通过板对板连接器供电。底板必须向 VCC_3V3_MAIN 提供稳定的 3.3 V 电源，不得在任何信号引脚上施加 5 V 电压。VDD_SD_DV 是为 MMC1 上拉电阻供电的输出端，请勿向该引脚供电，也不要用它给卡片供电。完整的设计要点见[硬件接口](#core67-hardware-development-hardware-interfaces)。

##### Core67-EVM 评估板 {#core67-hardware-development-power-and-thermal--core67-evm-evaluation-board}

| 项目 | 参数 |
|---|---|
| 输入电压 | 12 V 直流 |
| 输入连接器 | 直流电源插座 J1，中心触点为正极 |
| 原理图标注的电流规格 | 12 V、1.5 A |

J1 的引脚 1 和 2 为地，引脚 3 为 12 V 的 VIN+。请使用 12 V 直流电源。

#### 上电注意事项 {#core67-hardware-development-power-and-thermal--power-up-notes}

**1.** 上电前请取出安装卡。插着通过验证的安装卡启动板卡时，安装程序会直接擦除 eMMC 用户区，不会提示确认。请参阅[安装操作系统](#core67-getting-started-install-os)。
**2.** 将 12 V 电源接到 J1。连接到 J4 的调试控制台会显示启动信息。
**3.** SW1 用于复位核心板。SW2 是标有 RECOVERY 的用户按钮，默认软件将其作为按键上报。

EVM 配有兼容 PCF8563 的实时时钟（RTC），板上没有电池。系统时钟通过 NTP 同步。RTC 详情和时间设置见[看门狗与实时时钟](#core67-system-configuration-watchdog-and-rtc)。

#### 读取温度 {#core67-hardware-development-power-and-thermal--read-the-temperature}

内核在 `/sys/class/thermal` 中提供 3 个温区。执行以下命令读取温区类型和温度。

**在开发板上执行**

```bash
grep -Hs . /sys/class/thermal/thermal_zone*/type /sys/class/thermal/thermal_zone*/temp
```

测试板上的输出如下。

**输出示例**

```text
/sys/class/thermal/thermal_zone0/type:main0-thermal
/sys/class/thermal/thermal_zone1/type:main1-thermal
/sys/class/thermal/thermal_zone2/type:main2-thermal
/sys/class/thermal/thermal_zone0/temp:54781
/sys/class/thermal/thermal_zone1/temp:55650
/sys/class/thermal/thermal_zone2/temp:56517
```

`temp` 的数值单位为毫摄氏度。各温区显示的是片上传感器读数，不能代表环境温度。

!!! note "说明"

    目前尚未公布功耗数据和散热设计指南。确定底板电源容量时，请按核心板的额定供电要求 3.3 V / 4 A，另加底板电路自身的供电需求进行计算。


### 机械结构 {#core67-hardware-development-mechanical}

本页提供核心板的外形尺寸、安装孔和连接器高度信息，供规划底板和外壳时参考。

核心板照片见[概述与规格](#core67-hardware-development-overview)。

#### 尺寸与安装 {#core67-hardware-development-mechanical--dimensions-and-mounting}

| 项目 | 参数 |
|---|---|
| 板卡外形尺寸 | 80 mm × 60 mm |
| 板厚 | 1.6 mm |
| 安装孔 | 4 个，孔径 2.5 mm，焊盘直径 4.65 mm |
| 安装孔中心距 | 76.94 mm × 51.01 mm |
| 板对板连接器 | 2 个 Amphenol BergStak，间距 0.8 mm，2 × 160 针，共 320 针 |

!!! warning "尺寸仅供参考"

    规格书注明，所有尺寸均为近似值，仅供参考，不得用于生产或机械加工。尺寸如有变更，恕不另行通知。规格书中的尺寸仅可用于空间规划。


Core67-EVM 评估板的尺寸如下。

| 项目 | 参数 |
|---|---|
| 板卡外形尺寸 | 150 mm × 158 mm |
| 板厚 | 1.6 mm |
| 安装孔 | 孔径 3.5 mm |
| 安装孔中心距 | 143 mm × 151 mm |

#### 连接器与堆叠高度 {#core67-hardware-development-mechanical--connectors-and-stacking-height}

| 项目 | 参数 |
|---|---|
| 核心板连接器 | 2 个 Amphenol 61083-161402PLF |
| 底板连接器 | 2 个 Amphenol 61082-161402PLF |
| 对接高度 | 5 mm |

核心板的 J1 与 Core67-EVM 的 J2 对接，核心板的 J2 与 Core67-EVM 的 J3 对接。请根据 5 mm 的对接高度和两块板上元器件的高度，在核心板上方和下方预留足够空间。

#### 设计文件 {#core67-hardware-development-mechanical--design-files}

以下文件可从[资源下载页](#core67-resource-download)获取。

- Core67 规格书，内含标注核心板外形的尺寸图。
- Core67 机械图（2D PDF），标注板厚、外形、安装孔直径、焊盘直径及安装孔间距。
- Core67-EVM 机械图（2D PDF），标注底板外形、安装孔及板厚。
- 核心板 DXF 文件，提供连接器和安装孔的精确位置。请用此文件设计底板。
- Core67 引脚定义文档，列出两个连接器上各引脚的位置和电平。

### 原理图 {#core67-hardware-development-schematics}

本页列出已发布的原理图文件，并介绍如何在 Core67-EVM 原理图中查找各部分电路。

#### 文件 {#core67-hardware-development-schematics--files}

| 文档 | 版本 | 获取方式 |
|---|---|---|
| Core67-EVM 原理图 | V1.0 | [资源下载](#core67-resource-download) |
| Core67-EVM 元器件位号图 | V1.0 | [资源下载](#core67-resource-download) |

Core67 核心板本身的原理图尚未公开。核心板信号、电平和启动模式引脚见 [Core67 引脚定义文档](#core67-resource-download)。完整的引脚复用关系和电气限值以 TI AM67x 数据手册为准。

#### 图纸页码索引 {#core67-hardware-development-schematics--sheet-index}

下表列出 EVM 引脚定义文档所引用的 Core67-EVM V1.0 原理图中的电路。完整的图纸目录请查阅原理图。

| 页码 | 电路 |
|---|---|
| 5、9、19 | 直流电源输入 J1、调试 UART J4、按钮 SW1 和 SW2 |
| 12 | LVDS 显示接口 J5 和 J6、MIPI DSI 显示接口 JP1 |
| 15 | MIPI CSI-2 摄像头接口 JP2 至 JP5 |
| 21 至 25 | RS-485 接口 J12 和 CAN 接口 J13 |

#### 使用方法 {#core67-hardware-development-schematics--how-to-use-them}

**1.** 确认原理图版本与板卡版本一致。V1.0 文档适用于 V1.0 版 Core67-EVM。请参阅[硬件版本](#core67-hardware-development-hardware-revisions)。
**2.** 在[硬件接口](#core67-hardware-development-hardware-interfaces)的接口位置图中找到连接器，再根据上表的页码追踪对应电路。
**3.** 引脚表未列出的电路设计细节请查阅原理图。例如，核心板引脚定义文档中关于 USB VBUS 检测的说明引用了 Core67-EVM 原理图中 USB 电路的电阻分压器。
**4.** 原理图中画出了电路，并不代表该功能已通过测试。请在目标底板上逐一测试各个接口。

### 硬件版本 {#core67-hardware-development-hardware-revisions}

本页列出已发布的文档，并介绍如何识别板卡及其软件版本。

#### 已发布的文档 {#core67-hardware-development-hardware-revisions--published-documents}

| 文档 | 版本 | 说明 |
|---|---|---|
| Core67 规格书 | V1.1，2026 年 12 月 | 产品概述、尺寸、硬件和软件规格 |
| Core67 引脚定义 | V1.0，2026-12-24 发布 | 核心板 J1/J2 的引脚、电平、复用功能和启动模式引脚 |
| Core67-EVM 引脚定义 | V1.0，2026-12-24 发布 | EVM 连接器和引脚表，适用于 V1.0 版评估板 |
| Core67 SDK | V1.0.0 | 固件镜像、更新包和源码，详见 [SDK 仓库](https://github.com/inhandnet/Core67) |

所有文档均可从[资源下载页](#core67-resource-download)获取。

#### 识别板卡 {#core67-hardware-development-hardware-revisions--identify-your-board}

- 核心板型号为 Core67，采用 TI AM6734，配有 1 GB LPDDR4 和 8 GB eMMC 5.1。如需更大内存或存储容量的核心板，请联系我们。
- EVM 引脚定义文档适用于 V1.0 版 Core67-EVM。如需了解板卡版本标识的位置和读取方法，请联系我们。
- 已安装的系统会在设备树中标明底板型号。在 Core67-EVM 上执行 `cat /proc/device-tree/model` 会返回 `InHand Core67 on Core67-EVM`。

#### 识别软件版本 {#core67-hardware-development-hardware-revisions--identify-the-software}

检查固件版本、构建时间和分区布局。

**在开发板上执行**

```bash
cat /etc/som-release
```

`SOM_VERSION` 显示已安装镜像的版本，`SOM_BUILD_TIME` 显示构建时间，`SOM_LAYOUT` 显示 A/B 分区布局。板卡显示的是本机已安装的固件信息，请将本机的 `SOM_VERSION` 与[资源下载页](#core67-resource-download)上的镜像文件名进行对照。

检查操作系统。

**在开发板上执行**

```bash
grep PRETTY_NAME /etc/os-release
```

V1.0.0 镜像运行 Debian 13，系统显示 `Debian GNU/Linux 13 (trixie)`。

启动时，串口控制台输出的前几行会显示 U-Boot 版本。运行 V1.0.0 的板卡显示如下。

**输出示例**

```text
U-Boot 2025.01-core67-1.0.0 (Dec 25 2026 - 07:04:24 +0000)
```

检查内核版本。

**在开发板上执行**

```bash
uname -r
```

V1.0.0 镜像运行的内核版本为 `6.12.57-core67`。

请在 SDK 仓库的 [GitHub 发行页](https://github.com/inhandnet/Core67/releases)中，根据固件版本查找对应镜像的发行说明。发行说明列出了各已发布镜像的校验值和板测结果。

## 合规 {#core67-compliance}

本节介绍 Core67 核心板的合规信息，包括认证、声明、测试报告，以及将核心板集成到最终产品中的注意事项。Core67 核心板和 Core67-EVM 评估板的供电、操作及电气安全要求见[法规与安全信息](#core67-compliance-regulatory-and-safety)。

- [认证](#core67-compliance-certifications)
- [声明与测试报告](#core67-compliance-declarations)
- [集成注意事项](#core67-compliance-integration-notes)
- [法规与安全信息](#core67-compliance-regulatory-and-safety)

### 认证 {#core67-compliance-certifications}

即将发布。

### 声明与测试报告 {#core67-compliance-declarations}

即将发布。

### 集成注意事项 {#core67-compliance-integration-notes}

本页面向将 Core67 核心板集成到自有产品中的客户，介绍核心板在认证中的定位、影响电磁兼容性（EMC）和安全的设计要点，以及整机认证前的准备工作。

!!! warning "警告"

    截至 2026-12-26，Core67 核心板尚未发布任何认证证书或测试报告。本页未明示或暗示该核心板或基于它的设计已经通过任何标准的测试或认证。


#### 核心板的认证定位 {#core67-compliance-integration-notes--what-the-module-is-and-is-not}

Core67 属于核心板模块，不是成品。作为设备制造商，你需要对包含底板、外壳、电源和线缆的完整设备进行产品认证。

核心板本身没有无线电收发功能。Wi-Fi 模块（RTL8821CS）和 4G 通信模块均位于 Core67-EVM 评估板上。因此，核心板本身没有无线电认证标识，也没有天线要求。

!!! warning "评估板不能作为认证依据"

    Core67-EVM 仅供评估使用。请勿将评估板上的测试结论套用于最终产品或认证样机。


#### 规划产品认证 {#core67-compliance-integration-notes--plan-the-certification-of-your-product}

最终产品的认证由设备制造商针对整机进行。请将核心板相关事项纳入自己的认证计划。

如果产品认证需要核心板资料，请[联系我们](https://developer.inhand.com/contact/)。

#### 影响 EMC 和安全的设计要点 {#core67-compliance-integration-notes--design-points-that-affect-emc-and-safety}

以下设计要点来自核心板文档。

- 主电源为 3.3 V 直流、4 A，通过 VCC_3V3_MAIN 输入，使用 J1 的 1 至 15 号引脚中的奇数引脚。请参阅[供电与散热](#core67-hardware-development-power-and-thermal)。
- 仅当底板使用 SD 卡接口（MMC1）时才连接 VCC_5V。请参阅[硬件接口](#core67-hardware-development-hardware-interfaces)。
- 工作温度范围为 −25 至 85 °C。
- 板对板连接采用两个 Amphenol 连接器，共 320 针，对接高度为 5 mm。请参阅[机械结构](#core67-hardware-development-mechanical)。
- RGMII、MDIO 和 SDIO 信号电平为 1.8 V，其他大多数信号为 3.3 V。

以下设计建议供参考，均为非强制项。

- 将板对板连接器的所有接地引脚连接到底板上完整的地平面。
- 对高速差分对进行阻抗控制布线。
- 对于引出外壳的接口，将静电放电（ESD）和浪涌保护器件靠近连接器放置。
- 采用最终产品的外壳和电源，使用最长的线缆，在最大负载下测试。
- 运行最终版本的软件，启用所有时钟和外设。
- 预留散热余量，确保核心板温度保持在规定范围内。

#### 产品配有无线电设备时 {#core67-compliance-integration-notes--if-your-product-has-a-radio}

如果在底板上增加无线模块，请按以下步骤操作。

**1.** 使用无线模块供应商提供的认证文件。
**2.** 按照供应商的集成说明选择和放置天线，并进行电路板布局。
**3.** 按照供应商的标签说明为产品加贴标签。

#### 标签和文档 {#core67-compliance-integration-notes--labels-and-documents}

设备制造商负责为整机提供产品标识并出具符合性声明。如果制作标签或办理申报需要核心板资料，请[联系我们](https://developer.inhand.com/contact/)。

#### 向测试实验室送样前的准备清单 {#core67-compliance-integration-notes--before-you-send-samples-to-a-test-lab}

- 核心板型号和硬件版本
- 固件版本，可通过 `cat /etc/som-release` 查看
- 底板原理图
- 电源适配器型号
- 全部线缆和外设的清单
- 外壳和散热方式
- 所用无线模块的认证文件
- 能同时运行所有接口的测试程序

#### 相关页面 {#core67-compliance-integration-notes--related-pages}

- [供电与散热](#core67-hardware-development-power-and-thermal)介绍供电要求和温度读数。
- [机械结构](#core67-hardware-development-mechanical)介绍尺寸、安装孔和连接器高度。
- [硬件接口](#core67-hardware-development-hardware-interfaces)介绍连接器、引脚表和信号电平。
- [合规](#core67-compliance)概述本节内容。

### 法规与安全信息 {#core67-compliance-regulatory-and-safety}

本页列出 Core67 核心板和 Core67-EVM 评估板的供电、操作及电气安全信息。

#### 供电 {#core67-compliance-regulatory-and-safety--power-supply}

核心板通过 `VCC_3V3_MAIN`（J1 的 1 至 15 号引脚中的奇数引脚）接入 3.3 V、4 A 直流电源。

如果底板使用 SD 卡接口，还需在 `VCC_5V`（J1.17）接入 5 V 直流电源。该输入为核心板上的稳压器供电，由稳压器产生 SD 卡接口所需的电源。

Core67-EVM 通过直流电源插座 J1 接入 12 V 直流电源。中心触点为正极。

完整的供电参数表和上电步骤见[供电与散热](#core67-hardware-development-power-and-thermal)。

核心板的额定工作温度范围为 −25 至 85 °C。

#### 信号电平 {#core67-compliance-regulatory-and-safety--signal-levels}

核心板连接器上的大多数信号电平为 3.3 V。RGMII、MDIO 和 MMC2（SDIO）信号电平为 1.8 V。评估板上的调试 UART（J4）使用 3.3 V 信号。

请遵守[硬件接口](#core67-hardware-development-hardware-interfaces)中关于接线和信号电平的注意事项。

#### 底板设计规则 {#core67-compliance-regulatory-and-safety--carrier-board-design-rules}

底板设计规则涵盖 `VCC_5V` 和 `VDD_SD_DV` 电源引脚、必须悬空的引脚、启动模式引脚 J1.37 和 J1.39，以及 USB VBUS 检测引脚 J1.155 和 J1.156 所需的电阻分压电路，详见[硬件接口](#core67-hardware-development-hardware-interfaces--the-core67-module)。

#### 连接设备 {#core67-compliance-regulatory-and-safety--connecting-equipment}

连接或移动导线、排线前，请先断开电源，并遵守[硬件接口](#core67-hardware-development-hardware-interfaces)中的注意事项。

#### 安装卡 {#core67-compliance-regulatory-and-safety--installer-cards}

每次插着通过验证的 SDFLASH 安装卡启动板卡时，安装程序都会直接擦除 eMMC 用户区，不会提示确认。正常上电前请取出安装卡并妥善保管。请参阅[安装操作系统](#core67-getting-started-install-os)。

## 底层开发 {#core67-low-level-development}

本节介绍如何使用 SDK 进行 Core67 底层开发，包括获取 SDK、配置构建主机、构建和定制固件、连接串口控制台、了解签名密钥和安全启动的工作原理，以及检查板卡。

如果要构建固件，请从[获取 SDK](#core67-low-level-development-get-the-sdk)开始。如果仅需观察和控制板卡，请从[串口控制台](#core67-low-level-development-serial-console)开始。

- [获取 SDK](#core67-low-level-development-get-the-sdk)
- [从源码构建](#core67-low-level-development-build-from-source)
- [定制 SDK](#core67-low-level-development-customize)
- [串口控制台](#core67-low-level-development-serial-console)
- [安全启动与签名密钥](#core67-low-level-development-secure-boot)
- [板卡检查](#core67-low-level-development-board-checks)

### 获取 SDK {#core67-low-level-development-get-the-sdk}

Core67 SDK 是面向 Core67 核心板和 Core67-EVM 底板的板级支持包。它用于构建启动固件、Linux 内核和 Debian 13 根文件系统，并生成可安装到板卡上的镜像。本页介绍如何在电脑上搭建构建环境。

#### SDK 的内容 {#core67-low-level-development-get-the-sdk--what-is-in-the-sdk}

| 目录 | 内容 |
| --- | --- |
| `board-support/` | TF-A、OP-TEE、U-Boot 和内核源码，以及 TI 固件。 |
| `configs/` | 内核配置片段和 `security.toml`。 |
| `filesystem/` | 基础软件包列表、系统覆盖层、initramfs 和 SD 卡安装程序。 |
| `layout/` | A/B 分区布局。 |
| `rootfs/` | 账户设置。 |
| `scripts/` | 构建、生成镜像、签名和检查的入口。 |
| `tests/` | 主机端测试。 |
| `.github/workflows/` | 持续集成和发布检查。 |

构建入口位于 `scripts/`。SDK 没有顶层 Makefile。

#### 主机要求 {#core67-low-level-development-get-the-sdk--host-requirements}

| 项目 | 要求 |
| --- | --- |
| 操作系统 | Ubuntu 24.04 LTS（x86_64） |
| 文件系统 | 区分大小写，支持符号链接。 |
| 路径 | 源码、工具和输出路径中不能包含空白字符。 |
| 权限 | 使用普通用户进行构建。安装软件包和组装根文件系统时使用 sudo。 |

请使用 Bash 和系统自带的 Python。构建前请退出所有已激活的 Python 虚拟环境。

#### 克隆仓库 {#core67-low-level-development-get-the-sdk--clone-the-repository}

生成变更日志需要完整的 Git 历史记录，请勿使用浅克隆：

```bash
git clone https://github.com/inhandnet/Core67.git
cd Core67
git checkout --detach V1.0.0
git config --local core.hooksPath .githooks
git config --local commit.template .github/commit-template.txt
```

检出后，仓库停留在官方 V1.0.0 发布标签上，处于分离 HEAD 状态。

除非另有说明，后续命令均在仓库根目录执行。

#### 安装主机软件包和工具链 {#core67-low-level-development-get-the-sdk--install-the-host-packages-and-the-toolchain}

运行前请先检查软件包安装脚本。第二个脚本会构建用于制作更新包的 RAUC 1.13 主机端工具：

```bash
cat scripts/ci-prepare-host.sh
bash scripts/ci-prepare-host.sh
export RAUC=$(bash scripts/setup-rauc.sh "$PWD/out/rauc")
```

在新终端中继续使用 RAUC 时，请执行：

```bash
export RAUC="$PWD/out/rauc/bin/rauc"
```

工具链安装程序会分别下载适用于 AArch64 和 Cortex-R5F 的 Arm GNU Toolchain 13.3.Rel1，并校验两者的 SHA-256。无需安装 TI SDK 工具链：

```bash
export PATH="/usr/bin:/bin:/usr/sbin:/sbin:$PATH"
gcc=$(bash scripts/setup-toolchain.sh "$PWD/out/compiler")
export CROSS_COMPILE="${gcc%gcc}"
"${CROSS_COMPILE}gcc" -dumpmachine
"${CROSS_COMPILE}gcc" -dumpfullversion
```

预期输出为 `aarch64-none-linux-gnu` 和 13.3.x 版本号。构建过程会在该编译器旁查找 Cortex-R5F 编译器。只有将其放在其他位置时才需要设置 `CROSS_COMPILE_R5`。要在新终端中使用已安装的编译器，请执行：

```bash
export PATH="/usr/bin:/bin:/usr/sbin:/sbin:$PATH"
export CROSS_COMPILE="$PWD/out/compiler/arm-gnu-toolchain-13.3.rel1-x86_64-aarch64-none-linux-gnu/bin/aarch64-none-linux-gnu-"
```

!!! note "说明"

    如需离线安装，请在 `setup-toolchain.sh` 的目录参数后传入两个 Arm 原始归档包。如需离线构建启动固件，请将 `SOM_FIXTURE_CACHE` 指向包含 `scripts/prepare-dev-inputs.sh` 所列公开输入文件的目录。两种情况都会按预先指定的摘要进行检查。


#### 下载基础根文件系统 {#core67-low-level-development-get-the-sdk--download-the-base-root-file-system}

Debian 13 arm64 基础归档包 `filesystem/debian/debian13-arm64-base.tar.zst` 使用 Git LFS 存储。克隆仓库后请下载该文件：

```bash
git lfs install --skip-repo
git lfs pull
```

#### 检查构建环境 {#core67-low-level-development-get-the-sdk--check-the-setup}

运行上一节中的两条编译器检查命令。输出必须包含 `aarch64-none-linux-gnu` 和 13.3.x 版本号。然后确认 RAUC 和基础归档包均已就绪：

```bash
"$RAUC" --version
ls -l filesystem/debian/debian13-arm64-base.tar.zst
```

如果执行 `git lfs pull` 后只得到一个小文本文件，未得到归档包，请在仓库根目录重新执行该命令。

环境配置完成后，继续阅读[从源码构建](#core67-low-level-development-build-from-source)。

### 从源码构建 {#core67-low-level-development-build-from-source}

本页介绍如何使用 Core67 SDK 构建完整固件并将自行构建的固件写入板卡。请先按[获取 SDK](#core67-low-level-development-get-the-sdk)完成环境配置，并在终端中设置 `RAUC` 和 `CROSS_COMPILE`。

#### 完整构建 {#core67-low-level-development-build-from-source--build-everything}

SDK 默认使用 TI 公开的 `custMpk` 开发密钥签名。若未设置 `KEYS`，构建时会用这把密钥为启动链、FIT 镜像和 RAUC 签名。OP-TEE 可信应用使用单独的密钥。配置文件保存在 `${XDG_CACHE_HOME:-$HOME/.cache}/core67/ti-dev`。TI 开发密钥仅用于评估和开发。产品出货前，请按[安全启动与签名密钥](#core67-low-level-development-secure-boot)中的说明换用自己的密钥。

保留工具链设置，每次完整构建都要使用新的 `OUT`：

```bash
export PATH="/usr/bin:/bin:/usr/sbin:/sbin:$PATH"
export RAUC="$PWD/out/rauc/bin/rauc"
unset BASE KEYS BUILD_DIR FACTORY_RECORD POLICY SDFLASH_LEGACY_PREFIX LOADER_VERSION
export OUT="$HOME/som-build-01"
export VER=V1.0.0 JOBS=4
bash scripts/build-ab.sh
(cd "$OUT/build/package/images" && sha256sum -c SHA256SUMS)
```

构建过程中会检查分区表、U-Boot 环境、启动证书、FIT 签名、dm-verity 和 RAUC 包内容。如果镜像所在的目录中有名为 `PENDING-VALIDATION.txt` 的文件，说明此构建尚未经过板上测试。

修改策略或根文件系统后，如果只需重新生成镜像，请保留 `OUT`、`BASE`、`VER` 以及已有的 `KEYS` 设置，并使用新的 `BUILD_DIR`：

```bash
export BUILD_DIR="$HOME/som-images-02"
export POLICY="$PWD/configs/security.toml"
bash scripts/build-ab.sh images
(cd "$BUILD_DIR/package/images" && sha256sum -c SHA256SUMS)
```

#### 构建启动固件 {#core67-low-level-development-build-from-source--build-the-boot-firmware}

本节用于单独检查启动固件的改动。上面的完整构建已包含这些步骤。设置工具链前缀，并选择新的输出目录：

```bash
export OUT="$PWD/out/steps-1"
export JOBS=4
mkdir -p "$OUT"
bash scripts/prepare-dev-inputs.sh "$OUT/fixtures"
bash scripts/build-atf.sh
bash scripts/build-optee.sh
u="$PWD/board-support/ti-u-boot-2025.01+git"
bash scripts/build-uboot.sh "$u" "$OUT/uboot" AM6734
/usr/bin/python3 -I scripts/check-uboot.py "$OUT/uboot" AM6734
bash scripts/build-boot.sh
```

这一步构建的引导程序不含 A/B 启动流程，用于检查各组件。实际安装的 A/B 引导程序使用 `scripts/build-ab-uboot.sh`，由完整固件构建流程打包。

!!! note "说明"

    在 Linux 启动前，第一启动阶段会配置内存。其 LPDDR4 寄存器表仅适用于 1 GiB 模块。只修改 Linux 内存节点无法支持其他内存容量。


#### 构建内核 {#core67-low-level-development-build-from-source--build-the-kernel}

在同一终端中继续执行：

```bash
bash scripts/build-linux.sh
dtb="$OUT/linux/arch/arm64/boot/dts/ti/k3-j722s-evm.dtb"
/usr/bin/python3 -I scripts/check-linux.py "$dtb" AM6734
cat "$OUT/linux/include/config/kernel.release"
grep -Fx CONFIG_PREEMPT_RT=y "$OUT/linux/.config"
```

最后两条命令会打印内核版本，例如 `6.12.57-core67`，并确认已启用实时抢占。要在独立目录中仅构建设备树，可执行以下命令。此构建结果不能用于组装镜像：

```bash
(
  set -e
  export OUT="$PWD/out/dtb-only"
  bash scripts/build-linux.sh dtb
  /usr/bin/python3 -I scripts/check-linux.py \
    "$OUT/linux/arch/arm64/boot/dts/ti/k3-j722s-evm.dtb" AM6734
)
```

每次构建后都要验证各组件：

```bash
bash scripts/check-components.sh "$OUT"
(cd "$OUT" && sha256sum --check --quiet components.sha256)
```

`--quiet` 成功时没有输出，请检查退出状态是否为 0。

#### 构建产物 {#core67-low-level-development-build-from-source--build-output}

##### 完整构建生成的镜像 {#core67-low-level-development-build-from-source--images-from-the-full-build}

| 文件 | 用途 |
| --- | --- |
| `Core67-SDFLASH-*.img.xz` | SD 卡安装程序。先检查板卡、目标设备和待写入内容，再写入 eMMC。 |
| `Core67-BURN-*.img` | eMMC 用户区初始镜像。SDFLASH 中也包含同一镜像。 |
| `Core67-*.raucb` | 供已采用此 A/B 分区布局的系统使用的签名更新包。 |
| `SHA256SUMS` | 用于检测传输错误的校验和。 |

镜像位于 `$OUT/build/package/images`。

##### 启动固件构建产物 {#core67-low-level-development-build-from-source--boot-firmware-output}

| `$OUT/boot` 下的文件 | 说明 |
| --- | --- |
| `tiboot3.bin` | Cortex-R5F SPL、TI 系统固件、板级配置和证书。 |
| `tispl.bin` | BL31、BL32、TI 设备管理器、SPL 及其设备树，各自附有证书。 |
| `u-boot.img` | U-Boot、其设备树和 FIT 哈希值。 |

##### 内核构建产物 {#core67-low-level-development-build-from-source--kernel-output}

| `$OUT/linux` 下的文件 | 说明 |
| --- | --- |
| `arch/arm64/boot/Image` | 内核镜像。 |
| `arch/arm64/boot/dts/ti/k3-j722s-{evm,core67}.dtb` | Core67 设备树。 |
| `modules.order`、`**/*.ko` | 模块列表和内核模块。 |

#### 将自行构建的固件写入板卡 {#core67-low-level-development-build-from-source--write-your-build-to-the-board}

要安装自行构建的固件，请将 `Core67-SDFLASH-*.img.xz` 安装程序写入 microSD 卡，再用该卡启动板卡。写卡会擦除整张卡，安装程序会擦除 eMMC。完整步骤见[安装操作系统](#core67-getting-started-install-os)。如果板卡已运行这套 A/B 系统，请改为安装 `Core67-*.raucb` 更新包，详见[系统更新](#core67-system-configuration-system-updates)。

#### 故障排查 {#core67-low-level-development-build-from-source--troubleshooting}

| 现象 | 处理方法 |
| --- | --- |
| 输出目录或编译器目录已存在 | 复用现有编译器。构建时选择新的 `OUT` 或 `BUILD_DIR`。 |
| 编译器目标架构错误 | 检查 `CROSS_COMPILE` 的完整路径，包括末尾的连字符。 |
| 缺少 Cortex-R5F 编译器 | 用 `setup-toolchain.sh` 安装两个编译器，或设置 `CROSS_COMPILE_R5`。 |
| 开发所需的输入文件缺失或被拒绝 | 检查网络连接，或将缓存文件的摘要与预先指定的摘要比对。 |
| 缺少内核选项 | 检查配置片段以及生成的 `linux/.config` 中该选项的依赖关系。 |
| 设备树、内存或模块不匹配 | 使用新的 `OUT` 执行完整构建。 |
| 基础归档包被拒绝 | 将其摘要与 `filesystem/debian/base.sha256` 比对。 |
| 已启用的单元列表不一致 | 审核服务变更，再更新 `filesystem/debian/enabled-units.list`。 |
| 未从 SDFLASH 卡启动 | 在串口控制台检查引导程序版本和启动介质，再参阅[安装操作系统](#core67-getting-started-install-os)。 |
| `can't stop rproc: -16` | 检查远端固件是否应答了停止请求。重启板卡前请保存其跟踪记录和内核日志。 |

### 定制 SDK {#core67-low-level-development-customize}

本页列出 Core67 SDK 的常见定制项，说明需要编辑哪些文件、运行哪些构建命令以及如何验证改动。请严格遵守构建规则。修改设备树、内核、DDR、TF-A、OP-TEE、U-Boot、引导程序版本、密钥、设备初始化配置或分区布局后，必须使用新的 `OUT` 执行完整构建。若只修改系统覆盖层、服务或 `security.toml` 策略，只需执行镜像生成步骤。

#### 修改设备树 {#core67-low-level-development-customize--change-the-device-tree}

设备树位于 `board-support/ti-linux-kernel-6.12.57+git-ti/arch/arm64/boot/dts/ti/`：

| 文件 | 说明 |
| --- | --- |
| `k3-j722s-core67.dtsi` | 两份设备树共用的核心板硬件定义。 |
| `k3-j722s-evm.dts` | 完整的 Core67-EVM 设备树。 |
| `k3-j722s-core67.dts` | SD 卡安装程序使用的设备树，仅包含核心板。 |

**1.** 按改动内容选择要编辑的文件。核心板引脚在 `k3-j722s-core67.dtsi` 中配置，底板硬件在 `k3-j722s-evm.dts` 中配置。
**2.** 先使用 `bash scripts/build-linux.sh dtb` 和 `scripts/check-linux.py` 单独检查设备树，命令见[从源码构建中的“构建内核”](#core67-low-level-development-build-from-source--build-the-kernel)。此检查仅在独立目录中构建设备树，结果不能用于组装镜像。
**3.** 使用新的 `OUT` 执行完整构建，生成可安装的固件，详见[从源码构建](#core67-low-level-development-build-from-source)。
**4.** 安装后，在板卡上读取运行中设备树的型号：

**在开发板上执行**

```bash
cat /proc/device-tree/model
```

#### 修改内核配置 {#core67-low-level-development-customize--change-the-kernel-configuration}

构建时按以下顺序应用配置片段：`defconfig`、`ti_arm64_prune.config`、`ti_rt.config`、`configs/hardware.config`、`configs/runtime.config`。需要长期保留的配置改动请写入 `hardware.config` 或 `runtime.config`。

**1.** 将选项加入 `configs/hardware.config`（硬件相关设置）或 `configs/runtime.config`（运行时设置）。
**2.** 使用新的 `OUT` 执行完整构建。
**3.** 在构建产物中确认：

```bash
grep -Fx CONFIG_PREEMPT_RT=y "$OUT/linux/.config"
cat "$OUT/linux/include/config/kernel.release"
```

如果缺少某个选项，请在生成的 `linux/.config` 中查看该选项的依赖关系。

#### 添加软件包 {#core67-low-level-development-customize--add-packages}

Debian 13 基础归档包根据软件包列表 `filesystem/debian/packages.list` 构建。Debian 软件包会随时间更新，因此新构建的归档包会有不同的摘要。

**1.** 编辑 `filesystem/debian/packages.list`。
**2.** 在可联网且已配置 `mmdebstrap` 和 AArch64 QEMU binfmt 的隔离主机上构建新的基础归档包：

```bash
sudo bash filesystem/debian/build.sh "$HOME/som-inputs/new-base.tar.zst"
```

**3.** 审核归档包中的账户、权限、固件和许可证，再更新 `filesystem/debian/base.sha256`。请勿仅为通过检查而修改摘要。
**4.** 将 `BASE` 指向新的归档包并执行完整构建：

```bash
export BASE="$HOME/som-inputs/new-base.tar.zst"
bash scripts/build-ab.sh
```

如果归档包的摘要与 `base.sha256` 不符，构建过程会拒绝使用该归档包。安装后，在板卡上检查软件包是否已安装：

**在开发板上执行**

```bash
dpkg -l
```

#### 添加自己的文件或服务 {#core67-low-level-development-customize--add-your-own-files-or-services}

将文件和服务单元放在 `filesystem/` 下的系统覆盖层中。如需添加开机自启服务，请更新 `filesystem/debian/enabled-units.list`。如果实际启用的单元列表与之不符，构建检查会报告差异。

**1.** 将文件和服务单元复制到覆盖层并更新 `enabled-units.list`。
**2.** 只重新生成镜像。保留现有的 `OUT` 并使用新的 `BUILD_DIR`：

```bash
export BUILD_DIR="$HOME/som-images-02"
bash scripts/build-ab.sh images
(cd "$BUILD_DIR/package/images" && sha256sum -c SHA256SUMS)
```

**3.** 安装后，在板卡上检查服务是否正在运行：

**在开发板上执行**

```bash
systemctl status your-service
```

#### 修改安全设置 {#core67-low-level-development-customize--change-the-security-settings}

默认安全策略文件为 `configs/security.toml`，也可以用 `POLICY` 指定本地副本。该策略作为系统 initramfs 的一部分参与签名，因此修改后需要重新生成镜像：

| 配置段 | 控制项 |
| --- | --- |
| `[ota]` | 降级策略：`current`、`minimum` 或 `none`。 |
| `[audit]` | 访问事件日志。 |
| `[ssh]` | SSH 密码登录。禁用前请测试公钥登录和串口登录。 |
| `[account]` | 密码长度、字符类别和登录锁定。 |
| `[provision]` | 出厂初始化配置，暂不可用。 |

**1.** 编辑 `configs/security.toml` 或其副本。
**2.** 使用自己的策略副本重新生成镜像：

```bash
export BUILD_DIR="$HOME/som-images-03"
export POLICY="$HOME/security.toml"
bash scripts/build-ab.sh images
```

**3.** 安装后，在板卡上读取已生效的策略：

**在开发板上执行**

```bash
sudo somctl security
```

审计事件同时写入系统日志和 `/audit/som.log`。日志达到 1 MiB 时轮转，保留 16 个文件。日志不记录 sudo 命令参数。密码至少 12 个字符，须包含至少 3 类字符，登录失败 5 次后锁定 600 秒。以上为 `security.toml` 中的默认值。

#### 设置版本号 {#core67-low-level-development-customize--set-the-version}

| 项目 | 变量 | 作用 |
| --- | --- | --- |
| 固件版本 | `VER` | 显示在镜像文件名、`/etc/som-release` 和 `sudo somctl status` 中。 |
| 引导程序版本 | `LOADER_VERSION` | 设置 U-Boot 版本后缀，例如 `2025.01-core67-1.0.0`。默认值为 `1.0.0`。 |

本地测试构建可添加 `-devN` 后缀，例如 `VER=V1.0.0-dev1`。未设置 `KEYS` 时，构建过程只接受不带后缀的 `VX.Y.Z` 和 `VX.Y.Z-devN` 版本。使用自定义版本后缀需要自己的签名密钥。安装后确认版本：

**在开发板上执行**

```bash
cat /etc/som-release
uname -r
```

U-Boot 版本显示在串口控制台输出的前几行中。

#### 适配自己的底板 {#core67-low-level-development-customize--adapt-to-your-own-carrier-board}

Core67 核心板通过两个 160 针、间距 0.8 mm 的 Amphenol BergStak 板对板连接器接入底板。设计自己的底板时，请按以下步骤操作：

**1.** 以 `k3-j722s-core67.dtsi` 中的核心板硬件定义为基础编写底板设备树，可参考 `k3-j722s-evm.dts` 对 EVM 的处理方式。
**2.** 保持启动模式配置引脚的电平。J1.37（GPIO0_29）和 J1.39（GPIO0_30）还用于选择 BOOTMODE14 和 BOOTMODE15。复位期间，底板必须保持这两个引脚的配置电平。
**3.** 注意引脚复用。各接口共用部分引脚，因此无法同时使用核心板的所有接口。
**4.** 使用新的 `OUT` 执行完整构建，再用 SDFLASH 安装程序安装。
**5.** 确认系统运行时识别的型号，并在底板上逐一测试需要使用的接口。仅凭驱动程序存在或服务正在运行，无法证明接口可用。

不支持挂起。核心板尺寸和连接器详情见[概述与规格](#core67-hardware-development-overview)。

### 串口控制台 {#core67-low-level-development-serial-console}

调试 UART 是 Core67 的系统串口控制台，可用于观察启动过程、读取启动消息，以及在网络尚未配置时登录系统。在 Core67-EVM 上，调试 UART 对应 3 针排针 J4。

#### 连接适配器 {#core67-low-level-development-serial-console--connect-the-adapter}

调试 UART 为 UART0，在 Linux 中显示为 `ttyS2`。排针信号电平为 3.3 V，间距为 2.54 mm，标有 RX、TX 和 GND。数据线需交叉连接：

| 板上的 J4 | USB 转串口适配器 |
| --- | --- |
| RX（引脚 1） | TX |
| TX（引脚 2） | RX |
| GND（引脚 3） | GND |

准备一个信号电平为 3.3 V 的 USB 转串口适配器和两根或三根跳线。请勿使用电平更高的 RS-232 适配器。适配器接线图见[首次启动](#core67-getting-started-first-boot)。

#### 打开终端 {#core67-low-level-development-serial-console--open-a-terminal}

设置波特率为 115200，数据位 8 位，无校验，停止位 1 位（8N1），关闭流控。

##### 在 Linux 上 {#core67-low-level-development-serial-console--on-linux}

将 `/dev/ttyUSB0` 替换为适配器的设备名。插入适配器后，可在 `dmesg` 的输出中找到设备名：

```bash
picocom -b 115200 /dev/ttyUSB0
```

使用 `Ctrl-A Ctrl-X` 退出 picocom。

##### 在 Windows 上 {#core67-low-level-development-serial-console--on-windows}

**1.** 连接适配器，在设备管理器的**端口（COM 和 LPT）**下找到对应的 COM 端口号。
**2.** 打开 PuTTY，选择 **Serial**（串口），输入 COM 端口号和 `115200`。
**3.** 在 **Connection &gt; Serial**（连接 &gt; 串口）下，确认数据位为 8 位、停止位为 1 位、无校验，且流控设为 **None**（无）。
**4.** 单击 **Open**（打开），然后接通 12 V 电源。

#### 阅读启动消息 {#core67-low-level-development-serial-console--read-the-boot-messages}

请先连接终端再上电。从 eMMC 正常启动时，你会依次看到以下关键阶段：

| 阶段 | 控制台输出 |
| --- | --- |
| 第一启动阶段（Cortex-R5F SPL） | `U-Boot SPL 2025.01-core67-1.0.0`、`PMIC watchdog: on hold`、`Trying to boot from MMC1` |
| TF-A（BL31） | `NOTICE:  BL31: v2.13.0(release):11.02.02.05` |
| U-Boot | `U-Boot 2025.01-core67-1.0.0`、`startup: boot medium eMMC (mmc0)`、`startup: mmc0 slot A` |
| 内核 FIT 验证 | `Verifying Hash Integrity ... sha512,rsa4096:custMpk+ OK` |
| Linux | `Linux version 6.12.57-core67` |
| 登录提示 | `core67 login:` |

完整启动日志和各阶段的说明见[存储与启动](#core67-system-configuration-storage-and-boot)。如果插入了 SDFLASH 安装卡，U-Boot 会在启动介质信息之后输出 `startup: SDFLASH card; starting the flasher`。

正常启动时，有些消息需要进一步检查：

| 消息 | 含义及处理方法 |
| --- | --- |
| `RTC lost power, using firmware build time until synchronized` | 断电后请等待网络校时。如果同步并回写时间后时钟仍反复丢失时间，请检查 RTC 供电。 |
| `Use random MAC address` | 检查核心板身份记录，运行 `ip link` 查看各接口分配到的地址。 |
| `Direct firmware load for j722s-mcu-r5f0_0-fw failed`（或 `main`） | 仅当你在对应实时核上运行固件时才需要关注。请按[实时核](#core67-real-time-cores-overview)中的说明检查固件文件名和路径。 |
| `of_irq_parse_pci: failed with rc=-22` | 检查 PCIe 端点及其中断模式。在使用 NVMe 存储之前，请先用 `lsblk` 验证硬盘。 |

#### 故障排查 {#core67-low-level-development-serial-console--troubleshooting}

| 现象 | 处理方法 |
| --- | --- |
| 完全没有输出 | 检查 12 V 供电、交叉连接的 RX 和 TX 线、GND 线以及 115200 8N1 设置。 |
| 有输出但无法输入 | 对调适配器的 TX 和 RX 线，并关闭流控。 |
| 不断出现乱码 | 波特率不匹配。请设为 115200 8N1 并关闭流控。 |
| 内核消息覆盖了登录提示 | 按 Enter 键，登录提示会在新的一行重新出现。 |
| 已插入 SDFLASH 卡，但控制台仍无输出 | eMMC 中的引导程序可能在检查卡之前就已停止。请勿执行任何擦除操作，参阅[安装操作系统](#core67-getting-started-install-os)。 |
| 能看到输出，但无法登录 | 使用 `debian` 登录。初始密码及强制修改密码的说明见[首次启动](#core67-getting-started-first-boot)。 |

### 安全启动与签名密钥 {#core67-low-level-development-secure-boot}

Core67 的每个启动镜像都经过签名，每个阶段都要通过检查才会继续启动。本页介绍启动链、所用密钥、如何使用自己的密钥构建固件以及锁定设备的含义。支持签名启动镜像并不意味着设备已锁定。两者是相互独立的状态，本页将分别说明。

已发布的 V1.0.0 镜像使用 TI 公开的 `custMpk` 开发密钥签名，仅供开发和评估。产品出货前，请使用自己的生产密钥构建固件。

#### 启动链的验证过程 {#core67-low-level-development-secure-boot--how-the-boot-chain-is-verified}

启动固件包括 TF-A 2.13、OP-TEE 4.7 和 U-Boot 2025.01。每个阶段都会在启动下一阶段之前验证其签名。你可以在串口控制台观察验证过程：

```text
   Verifying Hash Integrity ... sha512,rsa4096:custMpk+ OK
```

| 层级 | 内容 | 验证方 | 密钥 |
| --- | --- | --- | --- |
| `tiboot3.bin` | Cortex-R5F SPL、TI 系统固件、板级配置和证书，见[从源码构建](#core67-low-level-development-build-from-source--boot-firmware-output)。 | 启动 ROM 启动该镜像并检查其中的证书。 | TI `custMpk` 或你自己的启动密钥。 |
| `tispl.bin` | BL31（TF-A）、BL32（OP-TEE）、TI 设备管理器、SPL 及其设备树，各自附有证书。 | `tiboot3.bin` 中的 SPL。 | TI `custMpk` 或你自己的启动密钥。 |
| `u-boot.img` | U-Boot、其设备树和 FIT 哈希值。 | SPL 在启动 U-Boot 前验证。 | FIT 密钥默认使用 `custMpk`，采用自有密钥时使用 `som`。 |
| 内核 FIT | Linux 内核、initramfs 和设备树。 | U-Boot 在启动内核前验证。控制台显示 `Verifying Hash Integrity ... sha512,rsa4096:custMpk+ OK`。 | FIT 密钥默认使用 `custMpk`，采用自有密钥时使用 `som`。 |
| 根文件系统 | 带有 dm-verity 数据的只读 EROFS。 | 每次启动时，initramfs 都会验证当前槽位的 dm-verity 哈希树：`som-init: slot A rootfs verified`。 | 已签名 FIT 中的 dm-verity 根哈希值。 |
| 更新包（`Core67-*.raucb`） | 已签名的 A/B 更新包。 | RAUC 在写入非活动槽位前检查签名、产品和版本。 | 你自己的 RAUC 签名证书和密钥环。 |
| OP-TEE 可信应用 | 可选的可信应用（TA）。 | OP-TEE | 你自己的 OP-TEE TA 公钥。 |

各阶段的启动输出见[存储与启动](#core67-system-configuration-storage-and-boot)。根文件系统始终只读，写入内容保存在上层的可写层，该页也介绍了这一机制。

实测板卡在 U-Boot 起始信息中报告的安全状态为 `SoC: J722S SR1.0 HS-FS`。`HS-FS` 表示设备未锁定。已发布的镜像包含适用于未锁定设备（HS-FS）的 TI 固件，无法在已锁定的设备上启动。

#### 开发密钥 {#core67-low-level-development-secure-boot--development-keys}

未设置 `KEYS` 时，构建过程使用 TI 公开的 `custMpk` 开发密钥为启动链、FIT 镜像和 RAUC 签名。OP-TEE 可信应用使用单独的密钥。构建过程将这套配置保存在 `${XDG_CACHE_HOME:-$HOME/.cache}/core67/ti-dev`。

!!! warning "警告"

    TI 开发私钥是公开的，无法证明固件由谁构建。默认镜像仅供评估和开发。切勿将 TI 密钥用于生产或 eFuse 编程。产品出货前，请使用自己的密钥构建固件。


如需显式创建一套独立的 TI 开发配置，请执行：

```bash
python3 -IB scripts/sdk-security.py init-dev --keys "${KEYS:?Set KEYS first}"
```

将 `KEYS` 设为仓库外尚不存在的新目录路径，用引号括起路径。该目录仅供此配置使用。如果 `KEYS` 为空，命令会报错并停止。此命令会准备指定版本的上游测试数据，已标明仅供测试。TI 开发凭据不能用于启用出厂初始化配置。

#### 创建自己的密钥 {#core67-low-level-development-secure-boot--create-your-own-keys}

构建过程从 `KEYS` 指定的同一个目录读取所有密钥。将此目录放在仓库外，目录权限设为 0700，私钥文件权限设为 0600 或 0400。切勿上传私钥、出厂记录或完整的输出目录。

| `KEYS` 下的路径 | 用途 | 要求 |
| --- | --- | --- |
| `boot/custMpk.key`、`boot/custMpk.crt` | 启动链和 SPL。 | RSA-4096，指数为 65537。 |
| `fit/som.key`、`fit/som.crt` | 系统和安装程序的 FIT。 | 独立的 RSA-4096 密钥对，指数为 65537。 |
| `optee/ta-public.pem` | OP-TEE 可信应用公钥。 | RSA-3072 或 4096，指数为 65537。 |
| `ota/signer.key`、`ota/signer.crt`、`ota/keyring.pem` | RAUC 签名密钥、证书及受信任的证书。 | 密钥环必须能验证签名证书，且不得包含 TI 公开的开发密钥。 |

不同用途应使用不同的密钥。请使用自己的证书工具创建密钥。如需试用这一流程，SDK 可以为各用途生成相互独立、有效期为 30 天的测试凭据：

```bash
export KEYS="$HOME/som-keys-test"
python3 -IB scripts/sdk-security.py init-test --keys "$KEYS"
```

目录中的 `TEST-ONLY` 文件用于标识这类凭据。这类凭据不能用于启用出厂初始化配置。无论使用哪个密钥目录，构建前都请先检查：

```bash
python3 -IB scripts/sdk-security.py check --keys "$KEYS"
```

检查项包括私钥是否存放在仓库外并得到妥善保护、证书是否与密钥匹配且当前有效、密钥类型和指数是否正确、每种用途是否使用独立密钥，以及 OTA 密钥环能否验证签名证书。检查成功时输出 `PASS external boot, FIT, OP-TEE, OTA credentials and OTA keyring`，否则输出带有原因的 `FAIL` 消息。

#### 使用自己的密钥构建 {#core67-low-level-development-secure-boot--build-with-your-own-keys}

将 `KEYS` 设为你的密钥目录，检查该目录，然后使用新的 `OUT` 执行完整构建：

```bash
export KEYS="$HOME/som-keys"
export OUT="$HOME/som-build-01"
export VER=V1.0.0 JOBS=4
python3 -IB scripts/sdk-security.py check --keys "$KEYS"
bash scripts/build-ab.sh
(cd "$OUT/build/package/images" && sha256sum -c SHA256SUMS)
```

设置 `KEYS` 后，构建过程使用你的启动密钥为启动链签名，使用 `fit/som.*` 为 FIT 镜像签名，并使用你的 RAUC 密钥为更新包签名。显式指定 `KEYS` 目录后，构建过程绝不会回退到 TI 开发配置。未设置 `KEYS` 时，构建要求版本号为不带后缀的 `VX.Y.Z` 或 `VX.Y.Z-devN`，且不得提供出厂记录。自定义版本后缀需要你自己的 `KEYS`。修改策略后，使用 `bash scripts/build-ab.sh images` 仅重新生成镜像，同时保留 `OUT`、`BASE`、`VER` 和 `KEYS`，详见[从源码构建](#core67-low-level-development-build-from-source)。

运行出厂固件的板卡会拒绝你制作的安装卡和更新包，因为板上的引导程序使用默认密钥构建。U-Boot 会输出 `SDFLASH card not used` 并继续从 eMMC 启动。请按[安装操作系统](#core67-getting-started-install-os)中的说明，在空白或已恢复的板卡上用 SDFLASH 卡安装自己构建的固件。

#### 使用 eFuse 锁定设备 {#core67-low-level-development-secure-boot--lock-the-device-with-efuses}

!!! danger "危险"

    锁定设备是不可逆操作。接触量产板之前，务必先在专用样板上验证每个步骤。


SDK V1.0.0 **尚不支持** AM6734 的出厂初始化配置。因此有以下限制：

- 本版本的构建流程拒绝启用出厂初始化配置。`[provision] enabled` 设置位于 `security.toml` 中，其值保持为 `false`。
- 标准构建不会启用 U-Boot 中与熔丝相关的选项（`CONFIG_SOM_PROVISION`、`CONFIG_CMD_FUSE`、`CONFIG_K3_FUSE`）。如果标准构建中出现出厂初始化代码，构建过程会报错退出。
- 本版本不提供熔丝编程命令，该流程也尚未在板卡上验证。
- 请勿为了使用这些镜像而用其他工具对 eFuse 编程。已发布的镜像无法在锁定的设备上启动。

将来启用出厂初始化配置后，要使这一流程正常工作，必须满足以下所有条件。构建脚本和 `sdk-security.py` 检查会强制核验这些条件：

**1.** 提供位于仓库外、包含私有凭据的 `KEYS` 目录。TI 开发凭据不能用于出厂初始化配置。
**2.** 密钥目录中不得有 `TEST-ONLY` 标记。测试配置不能用于启用出厂初始化配置。
**3.** 将 `[provision] enabled = true` 写入通过 `POLICY` 指定的策略文件。
**4.** 通过 `FACTORY_RECORD` 指定一个位于仓库外、不超过 12 KiB 的出厂记录文件。构建过程将该文件的 SHA-256 以 `FACTORY_SHA256` 的形式嵌入镜像。

计划为锁定设备实施量产初始化配置前，请先联系技术支持。

#### 更新已部署系统的密钥 {#core67-low-level-development-secure-boot--update-keys-on-systems-in-the-field}

- **RAUC：**先发布一个使用旧密钥签名、同时信任新旧两份证书的更新包。确认新签名验证和回滚行为符合预期后，再从密钥环中移除旧证书。
- **FIT：**两个槽位共用同一个引导程序，因此常规更新会拒绝不同的 FIT 公钥。
- **启动信任根：**已锁定的设备始终需要使用烧入芯片的密钥。

#### 在板卡上检查状态 {#core67-low-level-development-secure-boot--check-the-state-on-the-board}

串口控制台中的 U-Boot 起始信息会显示设备类型。未锁定的板卡报告 `HS-FS`：

```text
SoC:   J722S SR1.0 HS-FS
```

以下命令仅读取系统状态：

**在开发板上执行**

```bash
sudo somctl status
sudo somctl security
sudo somctl audit
sudo rauc status
```

`sudo somctl security` 显示已生效的安全策略。`sudo somctl audit` 显示访问事件，这些事件也会写入系统日志和 `/audit/som.log`。`sudo rauc status` 显示当前使用的 A/B 槽位，其输出含义见[系统更新](#core67-system-configuration-system-updates)。

### 板卡检查 {#core67-low-level-development-board-checks}

本页介绍收到 Core67-EVK 后如何快速检查板卡。这里的命令都只读取系统信息。你可以使用 `debian` 用户，通过 SSH 或串口控制台执行。

#### 只读检查 {#core67-low-level-development-board-checks--read-only-checks}

##### 版本信息 {#core67-low-level-development-board-checks--versions}

**在开发板上执行**

```bash
cat /etc/os-release
cat /etc/som-release
uname -r
cat /proc/device-tree/model
```

`/etc/os-release` 显示 Debian 版本，全新安装的系统会显示 `Debian GNU/Linux 13 (trixie)`。`/etc/som-release` 的 `SOM_VERSION` 字段显示固件版本，`SOM_BUILD_TIME` 字段显示构建时间，`SOM_LAYOUT` 字段显示分区布局。`uname -r` 显示内核版本，例如 `6.12.57-core67`。型号行会列出底板名称：

**输出示例**

```text
InHand Core67 on Core67-EVM
```

##### 检查更新槽位 {#core67-low-level-development-board-checks--check-the-update-slots}

**在开发板上执行**

```bash
sudo rauc status
```

**输出示例**

```text
Booted from: rootfs.0 (A)
```

全新安装后，板卡从 A 槽运行，B 槽为空。各槽位状态的读法以及其中 `boot status: bad` 的含义见[系统更新](#core67-system-configuration-system-updates--check-the-active-version)。

##### 内存和存储 {#core67-low-level-development-board-checks--memory-and-storage}

**在开发板上执行**

```bash
free -h
```

**输出示例**

```text
               total        used        free      shared  buff/cache   available
Mem:           884Mi       148Mi       554Mi       1.5Mi       198Mi       736Mi
Swap:             0B          0B          0B
```

检查系统是否识别到 eMMC，以及 A/B 分区是否齐全：

**在开发板上执行**

```bash
lsblk -o NAME,SIZE,TYPE,FSTYPE,MOUNTPOINT
```

eMMC 对应 `mmcblk0`，共有 8 个分区，从 `mmcblk0p1` 到 `mmcblk0p8`。当前槽位的根文件系统通过 dm-verity 以只读方式挂载为 `/run/som/lower`，使用率始终显示为 100%，属于正常现象。可写层为 `overlay`，挂载在 `/` 上，底层存储为 `mmcblk0p8`，该分区也挂载在 `/userdata`。完整分区表见[存储与启动](#core67-system-configuration-storage-and-boot)。

##### 以太网和网络 {#core67-low-level-development-board-checks--ethernet-and-network}

**在开发板上执行**

```bash
ip -br address
```

该命令显示各接口当前的地址，具体值取决于你的网络。通过 SSH 连接时，将命令显示的 `end0` 地址用作 BOARD_IP，详见[远程访问](#core67-core-os-remote-access)。在默认系统中，`end0` 对应千兆 RJ45 接口 J8，通过 DHCP 获取地址。`end1` 对应 J9 和 J10 上的五端口交换机，固定地址为 `192.168.4.100`。系统能识别 `can0` 到 `can5` 以及 `wlan0`，配置前这些接口均处于关闭状态。查看各设备的连接状态：

**在开发板上执行**

```bash
nmcli device status
```

##### 温度 {#core67-low-level-development-board-checks--temperature}

片上有三个温区，分别为 `main0-thermal`、`main1-thermal` 和 `main2-thermal`。模块的工作温度范围为 -25 至 85 °C。检查命令和读数方法见[供电与散热](#core67-hardware-development-power-and-thermal--read-the-temperature)。

##### 启动失败的服务 {#core67-low-level-development-board-checks--failed-services}

**在开发板上执行**

```bash
systemctl --failed --no-pager
```

**输出示例**

```text
  UNIT LOAD ACTIVE SUB DESCRIPTION

0 loaded units listed.
```

如果显示已加载的单元数为零，说明所有服务正常。这里列出的单元均启动失败，可用 `systemctl status UNIT` 查看某个单元的情况。

#### 接口检查 {#core67-low-level-development-board-checks--interface-checks}

下列检查用于确认驱动程序已识别硬件。接好外设后，还应运行对应接口的自检程序。连接器及其位置见[硬件接口](#core67-hardware-development-hardware-interfaces)。

| 检查项 | 命令 | 预期结果 |
| --- | --- | --- |
| 串口 | `ls /dev \| grep -E '^tty[A-Z]'` | `ttyS0` 到 `ttyS11`。控制台为 `ttyS2`，RS-485 端口为 `ttyS0`、`ttyS1` 和 `ttyS3` 到 `ttyS8`。接入蜂窝通信模块后，还会出现 `ttyUSB0` 到 `ttyUSB5`。 |
| CAN | `ip -details link show type can` | `can0` 到 `can3` 来自片上控制器，`can4` 和 `can5` 连接到 SPI。配置前均显示 `can state STOPPED`。 |
| I2C | `i2cdetect -l` | 4 个 OMAP I2C 适配器，编号为 `i2c-0` 到 `i2c-2` 和 `i2c-11`，另有 8 个多路复用器通道，编号为 `i2c-3` 到 `i2c-10`。 |
| GPIO | `gpiodetect` | `gpiochip0` 到 `gpiochip3` 以及各自的引脚线数量。 |
| 音频 | `cat /proc/asound/cards` | `0 [Core67EVM]: simple-card - Core67-EVM` |
| 显示 | `grep -Hs . /sys/class/drm/*/status` | J5 接入 LVDS 面板后显示 `card0-LVDS-1/status:connected`。 |
| NVMe 硬盘 | `lsblk` | M.2 硬盘会单独列为一个磁盘，使用前请先在这里确认。 |

仅凭驱动程序存在或服务正在运行，无法证明接口可用。请在自己的底板上用实际硬件逐一测试需要使用的接口。

#### 申请技术支持时需提供的信息 {#core67-low-level-development-board-checks--what-to-include-in-a-support-request}

将以下信息发给我们，便于我们更快地复现问题：

**1.** `/etc/som-release` 和 `uname -r` 的输出，以及 `cat /proc/device-tree/model` 中的型号行，例如 `InHand Core67 on Core67-EVM`。
**2.** 按照[串口控制台](#core67-low-level-development-serial-console)中的说明，使用 115200 8N1 从上电时开始记录的串口启动日志。
**3.** `systemctl --failed --no-pager` 的输出，以及[供电与散热](#core67-hardware-development-power-and-thermal)中所述的温区读数。
**4.** 各连接器上接了哪些设备，以及预期现象。

发送前请从文件中删除密码和其他凭据。

## 配件 {#core67-accessories}

Core67-EVK 评估套件提供开箱即可运行的 Core67 系统。本页列出套件内容、可与评估板搭配使用的配件，以及自行设计底板时所需的资料和步骤。

### 套件内容 {#core67-accessories--what-is-in-the-kit}

Core67-EVK 套件包含 Core67 核心板和 Core67-EVM 评估板。评估板引出了核心板的以太网、CAN、RS-485、USB、显示、摄像头、音频、存储和无线通信接口，还提供调试 UART 和 12 V 电源输入（直流插座 J1，中心触点为正极）。带连接器的开发板照片见[概述与规格](#core67-hardware-development-overview)。

启动套件还需要为 J1 配备 12 V 直流电源，为调试 UART 配备信号电平为 3.3 V 的 USB 转串口适配器，并准备网线和支持 DHCP 的路由器。详见[准备工作](#core67-getting-started-preparation) 和[安装操作系统](#core67-getting-started-install-os)。

### 可用配件 {#core67-accessories--accessories-you-can-use}

各项均说明了参考板上已确认的检查结果。“已检测到”表示系统识别到了硬件，检查时未实际测试该功能。

#### 显示 {#core67-accessories--display}

| 连接器 | 接口 | 检查结果 |
| --- | --- | --- |
| J5 | LVDS，40 针 FPC | 已检测到。默认软件驱动此处的 1024 × 600 LVDS 屏幕，DRM 连接器 `card0-LVDS-1` 报告 `connected`。 |
| J6 | LVDS，40 针 FPC | 当前软件未启用 |
| JP1 | MIPI DSI，22 针 FPC | 当前软件未启用 |

支持选配 I2C 触摸屏。

#### 摄像头 {#core67-accessories--cameras}

开发板配有四个 MIPI CSI-2 摄像头连接器，编号为 JP2 至 JP5（22 针 FPC，间距 0.5 mm）。当前软件未启用摄像头。在项目中使用摄像头前，请先用自行构建的镜像进行测试。

#### Wi-Fi 与蜂窝网络 {#core67-accessories--wi-fi-and-cellular}

| 配件 | 连接器 | 检查结果 |
| --- | --- | --- |
| Wi-Fi | 板载 RTL8821CS SDIO 模块，SMA 天线连接器 CON1 | 已检测到。驱动加载固件并创建 `wlan0`。完成配置前，该接口处于关闭状态。模块的蓝牙功能未启用。 |
| 4G 通信模块，EC200M / EC200S / EC200G | Mini PCIe 插槽 U51 | 已检测到。USB 通信模块注册为 `ttyUSB0` 至 `ttyUSB5`，实测系统显示已拨号建立 `ppp0` 连接。该插槽不支持 PCI Express 卡。 |
| Micro SIM 卡 | 按压式自弹卡座 U52 | 供蜂窝通信模块使用的卡座 |

蜂窝网络的拨号方式和 APN 设置方法见[网络 · 蜂窝网络](#core67-core-os-network--cellular)。

#### 存储与 USB {#core67-accessories--storage-and-usb}

| 配件 | 连接器 | 说明 |
| --- | --- | --- |
| NVMe 硬盘 | M.2 Key M 插槽 U50 | PCIe Gen3 x1。正式使用前请先用 `lsblk` 验证硬盘。 |
| microSD 卡 | 卡槽 U11 | 用于系统安装程序或扩展存储 |
| USB 存储设备或集线器 | USB 3.0 Type-A 主机接口 USB1 | SD 卡和 U 盘可使用 FAT32、exFAT 或 ext4 |

#### 音频、按键和 RTC {#core67-accessories--audio-buttons-and-rtc}

3.5 mm 耳麦插孔 J7 连接到 TLV320AIC3106 编解码器，供耳机和麦克风使用。系统会列出 `Core67-EVM` 声卡。开发板配有复位按键（SW1）和用户按键（SW2，标有 RECOVERY）。实时时钟兼容 PCF8563，没有备用电池，断电后无法保持时间。请保持开发板联网，以便每次断电重启后都能同步时间。

### 自行设计底板 {#core67-accessories--build-your-own-carrier-board}

Core67 核心板是一款尺寸为 80 mm × 60 mm、采用 3.3 V 供电的系统模块（SOM）。核心板通过两个间距为 0.8 mm 的 160 针 Amphenol BergStak 板对板连接器与底板相连。评估板使用 Amphenol 61082-161402PLF 连接器，对接高度为 5 mm。

**1.** 以核心板连接器的引脚定义为设计依据，规格见[概述与规格](#core67-hardware-development-overview)。
**2.** 保留 J1.37 和 J1.39 上的启动模式配置电路，并注意引脚复用。详见[定制 SDK · 适配自定义底板](#core67-low-level-development-customize--adapt-to-your-own-carrier-board)。
**3.** 按[定制 SDK](#core67-low-level-development-customize) 中的说明，使用 SDK 构建并安装自己的固件。
**4.** 逐一测试底板上实际使用的接口。仅有驱动或服务正在运行，无法证明接口能正常工作。

## 常见问题解答 {#core67-faq}

本页简要回答常见问题。每个回答都附有链接，点击可查看完整操作步骤。

### 有默认密码吗？ {#core67-faq--is-there-a-default-password}

有。初始账号为 `debian`，密码见[首次登录说明](https://developer.inhand.com/docs/core67/getting-started/first-boot/#set-the-first-password)。通过串口控制台或 SSH 登录后，系统会要求设置新密码。密码至少需要 12 个字符，并且至少涵盖小写字母、大写字母、数字和符号中的三类。初始密码是公开的，请在直连或可信网络环境下完成首次登录，也可以在安装前通过 `sysconfig.txt` 中设置自己的密码。请参阅[首次启动](#core67-getting-started-first-boot)和[用户与安全设置](#core67-core-os-users-and-security)。

### 如何安装或恢复系统？ {#core67-faq--how-do-i-install-or-restore-the-system}

将 `Core67-SDFLASH` 安装镜像写入 microSD 卡，插卡启动板卡。以下三种情况下，板卡会启动安装程序。第一种是 eMMC 为空，启动 ROM 通过备用启动模式从卡片启动。第二种是 eMMC 中的 A/B 引导程序检查并验证了卡上的 `flasher.itb`。第三种是按照相应板卡硬件版本的说明强制从 SD 卡启动。安装程序会核验板卡、写入目标和待写入的数据，然后写入 eMMC。

!!! warning "警告"

    插着通过验证的 SDFLASH 卡启动板卡时，安装程序会直接擦除 eMMC 用户区，不会提示确认。请先备份数据，并妥善保管安装卡。


请参阅[安装操作系统](#core67-getting-started-install-os)。

### 能从 SD 卡运行系统吗？ {#core67-faq--can-i-run-the-system-from-the-sd-card}

不能。Core67 没有可从 SD 卡运行 Debian 的镜像。系统始终从采用 A/B 槽布局的 eMMC 运行。SD 卡用于存放 SDFLASH 安装程序和用户数据。当 eMMC 为空、eMMC 中的引导程序接受烧录程序或强制从 SD 卡启动时，板卡会从卡上启动安装程序。详情见[安装操作系统](#core67-getting-started-install-os)和[存储与启动](#core67-system-configuration-storage-and-boot)。

### 能同时使用核心板的所有接口吗？ {#core67-faq--can-i-use-all-module-interfaces-at-the-same-time}

不能。核心板上的接口共用引脚，无法全部同时使用。设计底板前请先检查引脚复用表。请参阅[硬件接口](#core67-hardware-development-hardware-interfaces)。

### Core67 有哪些处理器内核？ {#core67-faq--which-processor-cores-does-the-core67-have}

核心板采用 TI AM6734，配有 4 个 1.4 GHz 的 Arm Cortex-A53 应用核，以及 3 个 800 MHz 的 Arm Cortex-R5F 实时核。其中两个实时核可运行用户自己的固件，通过 remoteproc 加载固件，并使用 RPMsg 传递消息。请参阅[概述与规格](#core67-hardware-development-overview)和[实时核](#core67-real-time-cores)。

### 支持 DSI 显示屏和摄像头吗？ {#core67-faq--are-the-dsi-display-and-the-cameras-supported}

核心板提供 1 路 MIPI DSI 和 4 路 MIPI CSI-2 接口，但默认软件未启用 DSI 显示屏、摄像头和第二路 LVDS 输出。默认 LVDS 输出驱动一块 1024 × 600 显示屏。请参阅[摄像头与视频](#core67-application-development-camera-and-video)和[显示与音频](#core67-core-os-display-and-audio)。

### 能不使用 sudo 运行 Docker 吗？ {#core67-faq--can-i-run-docker-without-sudo}

系统预装了 Docker，首次使用时会启动。如果已有容器，Docker 会在开机后启动。初始用户未加入 `docker` 组，因此与 Docker 守护进程通信的命令需要使用 sudo。读取日志以及使用串口、GPIO、I2C 和 SPI 设备无需 sudo。请参阅[容器](#core67-application-deployment-containers)。

### 为什么 B 槽显示“boot status: bad”？ {#core67-faq--why-does-slot-b-show-boot-status-bad}

全新安装后出现此状态是正常的。A 槽是已确认的系统，B 槽在首次更新前保持为空。可使用 `sudo rauc status` 检查各槽状态。请参阅[系统更新](#core67-system-configuration-system-updates)。

### 能安装较旧版本的固件吗？ {#core67-faq--can-i-install-an-older-firmware-version}

默认更新策略拒绝安装版本低于当前运行版本的固件。SDFLASH 安装程序不受此限制，但会擦除 eMMC。请参阅[系统更新](#core67-system-configuration-system-updates)。

### 支持哪些蜂窝通信模块？ {#core67-faq--which-cellular-modems-are-supported}

系统支持插入 Core67-EVM 的 Mini PCIe 插槽的 EC200M、EC200S 和 EC200G USB 通信模块。装好受支持的模块并插入 SIM 卡后，系统会自动拨号连接。SIM 卡设置、APN 及以太网和蜂窝网络的优先级见[网络](#core67-core-os-network--cellular)。

### 为什么板卡会输出“RTC lost power, using firmware build time until synchronized”？ {#core67-faq--why-does-the-board-print-rtc-lost-power-using-firmware-build-time-until-synchronized}

Core67-EVM 上的实时时钟（RTC）没有备用电池，断电后会丢失时间。板卡联网后，chrony 会同步系统时钟。时钟处于同步状态时，内核会将时间写回 RTC。可使用 `chronyc tracking` 检查同步状态。请参阅[看门狗与实时时钟](#core67-system-configuration-watchdog-and-rtc)。

### 为什么板卡会输出“Use random MAC address”？ {#core67-faq--why-does-the-board-print-use-random-mac-address}

核心板没有有效的身份记录，因此每次启动时都会为接口分配地址。板卡仍可正常启动。请检查核心板的身份记录，并运行 `ip link` 查看分配给各接口的地址。请参阅[网络](#core67-core-os-network)。

### 板卡支持挂起吗？ {#core67-faq--does-the-board-support-suspend}

不支持挂起。请参阅[系统设置](#core67-system-configuration-system-settings)。

## 资源下载 {#core67-resource-download}

### 硬件资料 {#core67-resource-download--hardware-files}

| 资料 | 文件 |
| --- | --- |
| 核心板规格书 | [Core67_datasheet_V1.1-20261225.pdf](https://developer.inhand.com/docs/downloads/hardware/core67/Core67_datasheet_V1.1-20261225.pdf) |
| 用户手册（英文 PDF） | [Core67_user_manual_V1.0.0-20261228.pdf](https://developer.inhand.com/docs/downloads/hardware/core67/Core67_user_manual_V1.0.0-20261228.pdf) |
| 核心板引脚定义 | [Core67_pinout_V1.0-20261224.pdf](https://developer.inhand.com/docs/downloads/hardware/core67/Core67_pinout_V1.0-20261224.pdf) |
| 核心板机械尺寸图（2D） | [Core67_mechanical_drawing_V1.0-20261225.pdf](https://developer.inhand.com/docs/downloads/hardware/core67/Core67_mechanical_drawing_V1.0-20261225.pdf) |
| 核心板机械尺寸图（DXF） | [Core67_2d_dxf_V1.0-20261224.dxf](https://developer.inhand.com/docs/downloads/hardware/core67/Core67_2d_dxf_V1.0-20261224.dxf) |
| 评估板原理图 | [Core67_evm_schematic_V1.0-20261224.pdf](https://developer.inhand.com/docs/downloads/hardware/core67/Core67_evm_schematic_V1.0-20261224.pdf) |
| 评估板引脚定义 | [Core67_evm_pinout_V1.0-20261224.pdf](https://developer.inhand.com/docs/downloads/hardware/core67/Core67_evm_pinout_V1.0-20261224.pdf) |
| 评估板机械尺寸图（2D） | [Core67_evm_mechanical_drawing_V1.0-20261225.pdf](https://developer.inhand.com/docs/downloads/hardware/core67/Core67_evm_mechanical_drawing_V1.0-20261225.pdf) |
| 评估板机械尺寸图（DXF） | [Core67_evm_2d_dxf_V1.0-20261224.zip](https://developer.inhand.com/docs/downloads/hardware/core67/Core67_evm_2d_dxf_V1.0-20261224.zip) |
| 评估板三维模型（STEP） | [Core67_evm_3d_model_V1.0-20261225.stp](https://developer.inhand.com/docs/downloads/hardware/core67/Core67_evm_3d_model_V1.0-20261225.stp) |
| 评估板元件位号图 | [Core67_evm_component_placement_V1.0-20261224.pdf](https://developer.inhand.com/docs/downloads/hardware/core67/Core67_evm_component_placement_V1.0-20261224.pdf) |

各文件的 SHA-256 见 [SHA256SUMS.txt](https://developer.inhand.com/docs/downloads/hardware/core67/SHA256SUMS.txt)。可用 `sha256sum -c SHA256SUMS.txt --ignore-missing` 校验下载文件。已撤回版本不列出。

### 软件与源码 {#core67-resource-download--software-and-source}

**从 SD 卡安装系统到 eMMC（SDFLASH）** · [V1.0.0](https://developer.inhand.com/software/#os-images)

!!! warning "警告"

    从此卡启动将自动擦除 eMMC 用户区。请先备份数据。公开镜像仅供评估和开发，出货前请改用量产密钥。


- [Core67-SDFLASH-V1.0.0-20261225.img.xz](https://github.com/inhandnet/Core67/releases/download/V1.0.0/Core67-SDFLASH-V1.0.0-20261225.img.xz)
- [SHA256SUMS](https://github.com/inhandnet/Core67/releases/download/V1.0.0/SHA256SUMS)
- [发行说明和全部附件（Release notes and all assets）](https://github.com/inhandnet/Core67/releases/tag/V1.0.0)
- [源代码（SDK、BSP）](https://github.com/inhandnet/Core67)
- [认证状态和文件](https://developer.inhand.com/hardware/#certifications)

### 发行说明 {#core67-resource-download-release-notes}

- [GitHub 上的 Core67 全部版本](https://github.com/inhandnet/Core67/releases)
- [本版网站收录的最新版本](https://github.com/inhandnet/Core67/releases/tag/V1.0.0)

### 版本对照表 {#core67-resource-download-version-map}

本页列出 Core67 SDK V1.0.0 发行版中各组件的版本，并介绍如何在板卡上读取实际运行的版本。

#### 本次发布的组件版本 {#core67-resource-download-version-map--versions-in-this-release}

| 组件 | 版本 |
| --- | --- |
| SDK 发行版 | V1.0.0（Git 标签 `V1.0.0`） |
| Linux 内核 | 6.12.57，启用 PREEMPT_RT 的 TI Linux（`6.12.57-core67`） |
| 引导程序 | U-Boot 2025.01（`2025.01-core67-1.0.0`） |
| 可信固件 | TF-A 2.13、OP-TEE 4.7 |
| 根文件系统 | Debian 13（trixie），arm64，只读，带可写层 |
| 容器 | Docker 26.1.5+dfsg1、Docker Compose 2.26.1-4 |
| 更新框架 | RAUC |
| 构建工具链 | 适用于 AArch64 和 Cortex-R5F 的 Arm GNU Toolchain 13.3.Rel1 |
| 构建主机 | Ubuntu 24.04 LTS（x86_64） |
| TI 基线 | TI Processor SDK Linux for J722S 11.02.02.05 |

固件版本与发布文件名和 `/etc/som-release` 一致。在板卡上使用 `cat /etc/som-release` 或 `sudo somctl status` 查看。U-Boot 的版本后缀由 `LOADER_VERSION` 设置决定，默认为 `1.0.0`。[软件与镜像](https://developer.inhand.com/software/)页面提供下载的发布文件使用相同的版本号，例如 `Core67-SDFLASH-V1.0.0-20261225.img.xz`。

本次发布的启动固件和内核构建于 `2026-12-25T07:04:24Z`。串口控制台上的 U-Boot 和内核启动信息显示相同的时间。

#### 在板卡上查看版本 {#core67-resource-download-version-map--check-the-versions-on-the-board}

在板卡上执行以下命令，读取实际运行的版本：

**在开发板上执行**

```bash
head -n 30 /etc/*-release
uname -srmo
docker --version
docker compose version
```

`head -n 30 /etc/*-release` 会在 Debian 版本旁显示 `SOM_VERSION`，该值取自 `/etc/som-release`。在运行 V1.0.0 的板卡上，`uname -srmo` 报告的内核版本为 `6.12.57-core67`。串口控制台的登录提示信息也会显示相同的版本和构建时间：

**输出示例**

```text
Linux core67 6.12.57-core67 #1 SMP PREEMPT_RT Fri Dec 25 07:04:24 UTC 2026 aarch64
```

容器工具报告的版本如下：

**输出示例**

```text
Docker version 26.1.5+dfsg1, build a72d7cd
Docker Compose version 2.26.1-4
```

!!! note "说明"

    这些命令会打印板卡上已安装固件的版本信息。请将 `SOM_VERSION` 与上表进行比对，确认所用的发行版本。


#### 检查引导程序和活动槽位 {#core67-resource-download-version-map--check-the-bootloader-and-the-active-slot}

串口控制台输出的前几行显示可信固件和 U-Boot 版本。在运行 V1.0.0 的板卡上，关键行如下：

**输出示例**

```text
NOTICE:  BL31: v2.13.0(release):11.02.02.05

U-Boot 2025.01-core67-1.0.0 (Dec 25 2026 - 07:04:24 +0000)
```

从上电到出现登录提示的完整启动日志见[存储与启动](#core67-system-configuration-storage-and-boot--full-boot-log)。连接设置见[串口控制台](#core67-low-level-development-serial-console)。

要查看当前使用的 A/B 槽位及其状态，请执行：

**在开发板上执行**

```bash
sudo rauc status
```

全新安装后，板卡从 A 槽运行，B 槽在首次更新前保持为空。包含所有槽位的完整输出及更新步骤见[系统更新](#core67-system-configuration-system-updates)。
