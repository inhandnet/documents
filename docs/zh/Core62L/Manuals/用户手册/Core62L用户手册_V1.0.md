# Core62L 用户手册 {#core62l-document}

Core62L · Core62L-EVM · 固件 V1.0.1 · 文档修订版 V1.0

## Core62L {#core62l}

本文档介绍 Core62L 核心板和 Core62L-EVM 评估板。Core62L 采用 TI AM62L 处理器，运行 Debian 13。

请从[快速入门](#core62l-getting-started)开始，准备 Core62L-EVK、安装操作系统并首次登录。其他章节分别介绍 Core OS、系统配置、应用部署、应用开发、硬件开发和底层 SDK。

- [快速入门](#core62l-getting-started)
- [Core OS](#core62l-core-os)
- [系统配置](#core62l-system-configuration)
- [应用部署](#core62l-application-deployment)
- [应用开发](#core62l-application-development)
- [硬件开发](#core62l-hardware-development)
- [合规](#core62l-compliance)
- [底层开发](#core62l-low-level-development)
- [配件](#core62l-accessories)
- [常见问题解答](#core62l-faq)
- [资源下载](#core62l-resource-download)

## 快速入门 {#core62l-getting-started}

本节介绍从拆开 Core62L-EVK 包装到系统投入运行的全过程。先准备硬件，将 Debian 13 安装到 eMMC，然后首次设置密码并登录。请按页面顺序操作。

- [准备工作](#core62l-getting-started-preparation)
- [安装操作系统](#core62l-getting-started-install-os)
- [首次启动](#core62l-getting-started-first-boot)
- [后续步骤](#core62l-getting-started-next-steps)

### 准备工作 {#core62l-getting-started-preparation}

本页列出设置 Core62L-EVK 前需要准备的物品。套件中的 Core62L 核心板已安装在 Core62L-EVM 评估板上。

#### 必备物品 {#core62l-getting-started-preparation--required-items}

| 物品 | 说明 |
| --- | --- |
| Core62L-EVK | 装有 Core62L 核心板的 Core62L-EVM 评估板 |
| 12 V 直流电源 | 插头应与 EVM 上的直流电源插座 J5 匹配 |
| USB 转串口适配器 | 信号电平为 3.3 V。请勿使用 RS-232 适配器或 5 V 信号。 |
| 3 根跳线 | 用于连接串口控制台 |
| 网线 | 还需准备一台能通过 DHCP 分配地址的路由器 |
| 计算机 | 配有串口终端和 SSH 客户端 |
| microSD 卡 | 仅在安装或恢复操作系统时需要。请参阅[选择存储卡](#core62l-getting-started-preparation--choosing-a-card)。 |

#### 连接与访问 {#core62l-getting-started-preparation--connections-and-access}

板卡在首次启动时自动完成初始化，无需连接串口控制台，也无需重启。初始账号为 `debian`，初始密码见[官方首次登录说明](https://developer.inhand.com/docs/core62l/getting-started/first-boot/)。首次登录时，系统会要求设置新密码。请参阅[首次启动](#core62l-getting-started-first-boot)。

| 方式 | 适用情况 | 说明 |
| --- | --- | --- |
| 串口控制台 | 推荐使用，可查看安装程序和启动信息。通过 SSH 登录时无需连接串口控制台。 | 将 USB 转串口适配器接到 3 针排针 J3。串口参数为 115200 波特、8 个数据位、无校验、1 个停止位（8N1），关闭流控。接线方法见[首次启动](#core62l-getting-started-first-boot)。 |
| SSH | 首次登录即可使用。请用初始密码登录，并按提示修改密码。 | 用户名为 `debian`。第一个以太网接口通过 DHCP 获取地址。第二个以太网接口的固定地址为 `192.168.4.100`，可用网线直连计算机。 |

#### 可选配件 {#core62l-getting-started-preparation--optional-accessories}

仅在需要使用相应功能时准备以下配件。

| 配件 | 说明 |
| --- | --- |
| RTC 电池 | 将 CR1220 电池装入电池座，板卡断电后实时时钟仍可运行。 |
| 显示屏 | 通过 40 针 FPC 排线接到 J11 的 LVDS 显示屏。EVM 支持 1024 × 600 分辨率和 I2C 触控。 |
| 耳麦 | 3.5 mm 耳麦插孔 J12，TLV320AIC3106 音频编解码器 |
| USB 设备 | USB 2.0 Type-A 主机接口 J16 |
| Wi-Fi 天线 | 用于 Wi-Fi 和蓝牙模块。将天线接到 EVM 的射频连接器 J21，通过线缆连接至 CON1。未接天线时，模块可能搜索不到网络。请参阅[网络](#core62l-core-os-network)。 |
| 蜂窝天线和 SIM 卡 | 用于 Mini PCIe 插槽中的 4G 模块。天线连接至射频连接器 J22，SIM 卡插入 micro SIM 卡槽 U35。请参阅[网络](#core62l-core-os-network)。 |

#### 选择存储卡 {#core62l-getting-started-preparation--choosing-a-card}

只有按[安装操作系统](#core62l-getting-started-install-os)中的步骤安装或恢复操作系统时，才需要 microSD 卡。

任何容量不低于 1 GB 的卡都能满足容量要求。安装镜像解压后大小为 228 MiB。

写入安装镜像会擦除整张存储卡，包括此前存放的所有文件。请先备份需要保留的数据。无需格式化存储卡，写入操作会替换卡上的全部内容。

### 安装操作系统 {#core62l-getting-started-install-os}

Core62L 将系统存储在 8 GB eMMC 上。安装或恢复系统时，请先将 SDFLASH 安装程序写入 microSD 卡，再插卡启动板卡。安装程序会将 Debian 13 镜像写入 eMMC。

!!! warning "警告"

    写入镜像会擦除整张 microSD 卡。每次插着 SDFLASH 卡启动板卡时，安装程序还会直接擦除 eMMC 用户区，不会提示确认。请先备份数据，并妥善保管制作好的安装卡。


#### 下载镜像 {#core62l-getting-started-install-os--download-the-image}

请下载 `Core62L-SDFLASH-V1.0.1-20261225.img.xz`，文件可在[资源下载页](#core62l-resource-download)获取。校验值见同一页面的 `SHA256SUMS` 文件。固件、SDK 和镜像的版本对应关系见[版本对照表](#core62l-resource-download-version-map)。V1.0.1（2026-12-25）新增对 exFAT 的支持，并修复了一个访问审计问题。

下载页直接列出了 SDFLASH 镜像和 `SHA256SUMS` 文件。通过 SD 卡安装系统只需 SDFLASH 镜像。如果采用其他烧录方式，需要单独的 eMMC 镜像 `Core62L-BURN-V1.0.1-20261225.img.xz`，请在下载页点击 **Release notes and all assets**（发行说明和全部文件），然后从 GitHub V1.0.1 发行页的 Assets 区域下载。使用 SD 卡安装时无需下载此镜像。

发布的镜像使用芯片厂商公开的开发密钥签名，供评估和开发使用。产品出货前，请使用自己的签名密钥构建镜像，具体步骤见[安全启动与签名密钥](#core62l-low-level-development-secure-boot)。

#### 校验下载的文件 {#core62l-getting-started-install-os--check-the-download}

**1.** 打开所下载版本的发行页，查找镜像的 SHA-256 校验值，也可以查看 `SHA256SUMS` 文件。
**2.** 在计算机上计算校验值。Linux 或 macOS 用户请执行以下命令。

```bash
sha256sum Core62L-SDFLASH-V1.0.1-20261225.img.xz
```

Windows 用户请在 PowerShell 或命令提示符中执行以下命令。

```bash
certutil -hashfile Core62L-SDFLASH-V1.0.1-20261225.img.xz SHA256
```

**3.** 比较两个校验值。如果不一致，请重新下载镜像。

#### 使用 Armbian Imager 写入镜像 {#core62l-getting-started-install-os--write-the-image-with-armbian-imager}

推荐使用此方法。请从 [imager.armbian.com](https://imager.armbian.com/) 下载并安装 Armbian Imager。计算机还需要配备 microSD 读卡器。

**1.** 打开 Armbian Imager，点击左下角的 **Use Custom Image**（使用自定义镜像）。选择下载的镜像文件，然后点击 **Open**（打开）。

![在 Armbian Imager 中点击 Use Custom Image 并选择镜像文件](images/armbian-imager-1-select-the-image-c651.webp)

**2.** 在存储设备列表中选择 microSD 卡。核对设备名称和容量，以免误擦其他驱动器。

![在 Armbian Imager 中选择 microSD 卡](images/armbian-imager-2-select-the-card-c2f1.webp)

**3.** 核对 **Confirm Selection**（确认选择）下方的摘要，然后点击 **Erase & Flash**（擦除并写入）。写入和校验镜像期间，请保持卡片连接。出现 **Flash complete!**（写入完成）后，点击 **Done**（完成）。

![使用 Armbian Imager 写入镜像并等待完成](images/armbian-imager-3-write-the-card-7f72.webp)

**4.** 从读卡器中取出卡片。

#### 在 Linux 命令行中写入镜像 {#core62l-getting-started-install-os--write-the-image-from-the-linux-command-line}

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
xz -dc Core62L-SDFLASH-V1.0.1-20261225.img.xz | sudo dd of=/dev/sdX bs=4M conv=fsync status=progress
sync
```

**4.** 取出卡片。

#### 可选操作：修改卡上的设置 {#core62l-getting-started-install-os--optional-change-the-settings-on-the-card}

卡的根目录中已有一个 `sysconfig.txt` 文件。写入完成后，重新插入卡片，在计算机上打开 `SDFLASH` 驱动器，用文本编辑器打开并修改已有的 `sysconfig.txt` 文件。保留原文件名，然后安全弹出卡片。

可设置的项目包括 `user_name`、`user_password`、`user_ssh_key`（一条 OpenSSH 公钥）、`hostname` 和 `timezone`。文件中为每一项都提供了示例。

安装程序会将此文件复制到新系统。首次启动后，系统会删除该文件。卡上仍有一份副本，因此在存放或转交卡片前，请删除卡上的密码。

如果文件中存在错误，系统会忽略整个文件并使用默认设置。错误信息只会显示在串口控制台上。

#### 在板卡上安装系统 {#core62l-getting-started-install-os--install-on-the-board}

按[首次启动](#core62l-getting-started-first-boot)中的说明连接串口控制台，保持连接以查看安装进度。板卡启动烧录程序的方式取决于 eMMC 中的内容。

| eMMC 中的内容 | 烧录程序的启动方式 | 串口输出 |
| --- | --- | --- |
| 本产品的 A/B 引导程序 | eMMC 中的 U-Boot 在卡中查找 `flasher.itb`，验证签名后启动烧录程序。无需跳线。 | 依次显示 `startup: boot medium eMMC (mmc0)`、`startup: checking SD for flasher.itb` 和 `startup: SDFLASH card; starting the flasher` |
| 无内容（eMMC 为空） | 启动 ROM 直接从卡片启动。无需跳线。我们已在板卡上验证过这种方式。 | 依次显示 `Trying to boot from MMC2`、`startup: boot medium SD card (mmc1)` 和 `startup: SDFLASH card; starting the flasher` |
| 其他固件的引导程序不检查 SD 卡，或已更换签名密钥 | 设置 J10 跳线，强制从卡片启动。请参阅[强制从 SD 卡启动](#core62l-getting-started-install-os--force-a-boot-from-the-sd-card)。 | 与 eMMC 为空时的输出相同 |

**1.** 断开 12 V 电源。
**2.** 如果 microSD 卡槽中有其他卡片，请先将其取出，再插入 SDFLASH 卡。
**3.** 重新接通电源。正常情况下，eMMC 中装有本产品的 A/B 引导程序，板卡会从 eMMC 启动，找到卡上的烧录程序并开始写入。串口控制台显示的过程如下。

![串口控制台上显示的 SDFLASH 安装过程](images/sdflash-install-1f9d.webp)

**4.** 保持供电，直到出现含有 `done:` 的一行，例如 `SDFLASH [92s]: done: V1.0.0 written to the eMMC; remove the SD card to restart`。在我们的板卡上，写入 432 MiB 的镜像约需 90 秒，随后板卡会等待你取出卡片。
**5.** 取出卡片。板卡会自动从 eMMC 重启，串口控制台会显示 `SD card removed; restarting from the eMMC`。

本页的安装日志记录于安装 V1.0.0 的过程中。使用 V1.0.1 安装卡时，`done:` 所在行会显示 V1.0.1。

如果仍在输出 `SDFLASH ...` 消息，请勿断电。

##### 强制从 SD 卡启动 {#core62l-getting-started-install-os--force-a-boot-from-the-sd-card}

只有当 eMMC 运行的其他固件的引导程序不检查 SD 卡，或已更换签名密钥时，才需要使用此方法。eMMC 为空时，板卡会自动从安装卡启动，无需跳线。

**1.** 断开 12 V 电源。
**2.** 在 2 × 20 排针 J10 上，将跳线帽插到标有 B9 的第 15 对引脚上（引脚 29 和 30）。其他跳线帽保持原位。
**3.** 插入 SDFLASH 卡，重新接通电源。串口控制台将依次显示 `Trying to boot from MMC2`、`startup: boot medium SD card (mmc1)` 和 `startup: SDFLASH card; starting the flasher`。
**4.** 按上文所述等待出现 `done:` 所在行，然后**先断开电源**，再取出卡片并拔下跳线帽。
**5.** 重新接通电源。板卡会从 eMMC 启动新系统。

#### 检查安装结果 {#core62l-getting-started-install-os--check-the-result}

重新启动后，等待出现登录提示，然后按[首次启动](#core62l-getting-started-first-boot)中的说明登录。接着检查已安装的版本。

**在开发板上执行**

```bash
cat /etc/som-release
```

**输出示例**

```text
SOM_PRODUCT=Core62L
SOM_VERSION=V1.0.0
SOM_BUILD_TIME=2026-12-23T03:25:49Z
SOM_LAYOUT=ab1
```

以上输出记录于安装 V1.0.0 之后。安装 V1.0.1 后会显示 `SOM_VERSION=V1.0.1`。

然后检查板卡是否从 eMMC 启动且 A 槽处于激活状态。

**在开发板上执行**

```bash
sudo rauc status
```

全新安装后，输出中应出现 `Booted from: rootfs.0 (A)`，A 槽显示 `good`。完整输出的含义及 B 槽显示 `bad` 的原因见[系统更新](#core62l-system-configuration-system-updates)。

#### 安装失败时的排查方法 {#core62l-getting-started-install-os--if-the-installation-fails}

| 现象 | 处理方法 |
| --- | --- |
| 板卡启动了旧系统，始终没有出现烧录程序的相关信息 | 如果板卡已在运行此 A/B 系统，请检查卡片是否插到位，并确认卡中已写入 SDFLASH 镜像。在串口输出中查找 `startup: SDFLASH card; starting the flasher`。如果 eMMC 中运行的是其他固件，且其引导程序不检查 SD 卡，请按[强制从 SD 卡启动](#core62l-getting-started-install-os--force-a-boot-from-the-sd-card)中的说明操作。 |
| 串口输出中出现 `SDFLASH card not used` | 安装程序签名未通过验证，板卡继续从 eMMC 启动。请用下载的镜像重新写卡。 |
| 安装停在含有 `FAILED:` 的一行 | 阅读 `FAILED:` 后面的文字，其中说明了后续操作。如果故障发生在开始擦除之前，eMMC 中的内容未变，可以重试。如果故障发生在擦除之后，eMMC 已被清空，请将镜像写入另一张完好的卡，再重新安装。 |
| 安装在出现 `done:` 之前停止，且未出现含有 `FAILED:` 的一行 | 保持供电。如果板卡曾经断电，请从[在板卡上安装系统](#core62l-getting-started-install-os--install-on-the-board)开始重新操作。 |
| 串口控制台没有输出 | 检查 12 V 电源、RX 和 TX 是否交叉连接、GND 是否接好，以及串口参数是否为 115200、8N1。 |
| 重启后新系统没有启动 | 确认 SDFLASH 卡已从卡槽中取出，再将板卡断电后重新上电。如果安装卡仍插在卡槽中，下次启动时会擦除 eMMC。 |

### 首次启动 {#core62l-getting-started-first-boot}

本页介绍如何首次启动 Core62L-EVK，包括连接板卡、首次登录和设置自己的密码。请备齐[准备工作](#core62l-getting-started-preparation)中列出的物品，包括套件、12 V 电源、带跳线的 USB 转串口适配器、网线和计算机。如果板卡尚未安装系统，请先按[安装操作系统](#core62l-getting-started-install-os)中的步骤操作。

#### 连接板卡 {#core62l-getting-started-first-boot--connect-the-board}

保持电源断开。将适配器接到 EVM 的 3 针排针 J3。排针上标有 RX、TX 和 GND。两根数据线需要交叉连接，具体接法见下表。

| 板上 J3 | 适配器 |
| --- | --- |
| RX | TX |
| TX | RX |
| GND | GND |

![将 USB 转串口适配器连接到 Core62L-EVM 的调试串口 J3](images/core62l-evm-j3-to-usb-serial-adapter-a87a.webp)

请勿连接适配器的电源引脚。请勿使用 RS-232 适配器或 5 V 信号。

打开串口终端，将波特率设为 115200，数据格式设为 8 个数据位、无校验、1 个停止位（8N1），关闭流控。以下是 Linux 上的示例。

```bash
picocom -b 115200 /dev/ttyUSB0
```

将第一个以太网接口连接到路由器。该接口为 CAN 接线端子 J18 旁边的 RJ45 网口。Linux 将其命名为 `end0`，通过 DHCP 获取地址。

#### 上电 {#core62l-getting-started-first-boot--power-on}

接通电源前，请先取出 SDFLASH 安装卡。

!!! warning "警告"

    如果启动板卡时插着 SDFLASH 卡，安装程序会擦除 eMMC。


将 12 V 电源接到 J5。D12 标识旁有两颗指示灯，下方的红灯在板卡通电时亮起，上方的绿灯是状态指示灯。串口终端会显示启动信息。

板卡会在启动时自动完成初始化。串口控制台会显示初始化进度、SSH 主机密钥生成过程和 ED25519 密钥指纹，最后显示以下内容。

```text
You will be asked for a new password at the first login.
256 SHA256:<fingerprint> root@core62l (ED25519)

Setup complete. Starting the system. Log in as debian on this console or over SSH.
```

记下该指纹，首次通过 SSH 连接时需要核对。

等待登录提示出现。内核消息有时会和登录提示出现在同一行，如果看不清提示，请按回车键。

```text
core62l login:
```

#### 首次设置密码 {#core62l-getting-started-first-boot--set-the-first-password}

初始账号为 `debian`，初始密码见[官方首次登录说明](https://developer.inhand.com/docs/core62l/getting-started/first-boot/)。首次通过串口控制台或 SSH 登录时，系统会要求设置新密码。改完密码后才能进入 shell。

**1.** 在登录提示符后输入 `debian`。
**2.** 输入[官方首次登录说明](https://developer.inhand.com/docs/core62l/getting-started/first-boot/)中的初始密码。系统会再次要求输入当前密码。
**3.** 再输入一次初始密码。
**4.** 输入新密码。密码至少需要 12 个字符，并且至少涵盖小写字母、大写字母、数字和符号中的三类。同一字符不得连续出现超过三次，尽量避免使用字典中的单词。输入时屏幕不会显示字符。
**5.** 再输入一次新密码。

如果通过 SSH 登录，修改密码后连接会断开。请用新密码重新连接，操作如下图所示。

![使用初始密码首次通过 SSH 登录，按要求修改密码，然后用新密码再次登录](images/ssh-first-login-c776.webp)

!!! warning "警告"

    初始密码是公开的，首个登录的人可以设置新密码。请在直连或可信网络环境下完成首次登录，也可以在安装前通过 `sysconfig.txt` 设置自己的密码，具体步骤见[安装操作系统](#core62l-getting-started-install-os)。


#### 登录 {#core62l-getting-started-first-boot--log-in}

##### 通过串口控制台登录 {#core62l-getting-started-first-boot--on-the-serial-console}

在 `core62l login:` 提示符后输入 `debian` 和密码，即可以 `debian@core62l` 身份进入 shell。首次登录时，须先按上文所述修改密码。

##### 通过 SSH 登录 {#core62l-getting-started-first-boot--with-ssh}

在计算机上执行以下命令，将 `BOARD_IP` 替换为 `end0` 的 IP 地址，不要包含 `/24`。

```bash
ssh debian@BOARD_IP
```

在串口控制台上执行以下命令查看地址。

**在开发板上执行**

```bash
ip -br address
```

`end0` 所在行的第三列是 IP 地址，例如 `192.0.2.97/24`。如果该列为空，请确认网线已插入 J18 旁边的网口，并检查路由器是否已提供 DHCP 服务。

首次连接时，请将主机密钥指纹与串口控制台上显示的指纹核对，确认一致后输入 `yes`。首次登录时，系统会要求先修改密码才能进入 shell。如果通过 SSH 登录，修改密码后连接会断开，请用新密码重新登录。

##### 没有路由器时登录 {#core62l-getting-started-first-boot--without-a-router}

第二个以太网接口的固定地址为 `192.168.4.100/24`。用网线将它直接连接到计算机，将计算机的 IP 地址设为 `192.168.4.10`，子网掩码设为 `255.255.255.0`，然后执行以下命令。

```bash
ssh debian@192.168.4.100
```

#### 检查配置 {#core62l-getting-started-first-boot--check-your-setup}

检查固件版本。

**在开发板上执行**

```bash
cat /etc/som-release
```

V1.0.0 的输出为 `SOM_VERSION=V1.0.0`。完整输出见[使用 Core OS](#core62l-core-os-using-core-os--identify-the-software)。

检查内核。

**在开发板上执行**

```bash
uname -r
```

**输出示例**

```text
6.18.38-core62l
```

检查板卡是否正在运行 A/B 布局中的 A 槽。

**在开发板上执行**

```bash
sudo rauc status
```

全新安装后，输出中会出现 `Booted from: rootfs.0 (A)`，A 槽显示 `good`。输出的含义及新板卡上 B 槽显示 `bad` 的原因见[系统更新](#core62l-system-configuration-system-updates)。

更多状态检查命令和完整输出见[板卡检查](#core62l-low-level-development-board-checks)。

#### 故障排查 {#core62l-getting-started-first-boot--if-something-goes-wrong}

| 现象 | 处理方法 |
| --- | --- |
| 串口终端没有任何输出 | 检查 12 V 电源、RX 和 TX 是否交叉连接、GND 是否接好，以及串口参数是否为 115200、8N1。 |
| 能看到输出，但无法输入 | 将适配器的 TX 接到板卡的 RX，并关闭流控。 |
| 新密码被拒绝 | 密码至少需要 12 个字符，涵盖至少三类字符。同一字符不得连续出现超过三次，尽量避免使用字典中的单词。 |
| 多次登录失败后账号被锁定 | 如果在 15 分钟内输错 5 次密码，该账号将被禁止登录 10 分钟。请等待 10 分钟，或请管理员执行 `sudo faillock --user NAME --reset`。 |
| 通过 SSH 登录时出现类似 `setlocale: LC_CTYPE: cannot change locale` 的警告 | 这些警告不影响使用。镜像仅包含 C 和 C.utf8 两种区域设置，命令仍可正常运行。 |
| 系统再次要求输入当前密码 | 再输入一次[官方首次登录说明](https://developer.inhand.com/docs/core62l/getting-started/first-boot/)中的初始密码，然后设置新密码。 |
| 修改密码后 SSH 立即断开 | 这是正常现象。请重新连接并用新密码登录。 |
| SSH 完全无法连接 | 检查 `end0` 的 IP 地址，或使用第二个以太网接口的固定地址 `192.168.4.100`。 |
| 启动信息中出现 `low voltage detected` | 实时时钟从未设置过或曾经断电。请连接网络并等待时间同步。 |

#### 后续步骤 {#core62l-getting-started-first-boot--next-steps}

- 按[硬件接口指南](#core62l-hardware-development-hardware-interfaces)尝试使用板卡上的各个接口。
- 按[网络](#core62l-core-os-network)中的说明配置网络。
- 使用 [Core62L SDK](https://github.com/inhandnet/Core62L) 构建自己的镜像。

### 后续步骤 {#core62l-getting-started-next-steps}

现在，Core62L-EVK 已能启动 Debian 13，你也可以登录系统了。请根据项目需要选择下一步要做的事。

#### 选择下一项任务 {#core62l-getting-started-next-steps--choose-your-next-task}

| 任务 | 从这里开始 |
| --- | --- |
| 配置以太网、Wi-Fi 或蜂窝网络 | [网络](#core62l-core-os-network)介绍网络配置。第一个以太网接口默认使用 DHCP，第二个接口的固定地址为 192.168.4.100/24。 |
| 试用板卡上的接口 | 请参阅[硬件接口](#core62l-hardware-development-hardware-interfaces)。接线前请核对接口位置、引脚定义和信号电压。 |
| 查阅完整的核心板规格 | [概述与规格](#core62l-hardware-development-overview)介绍 Core62L 核心板的处理器、内存、接口和连接器详情。 |
| 在容器中运行应用 | 请参阅[容器](#core62l-application-deployment-containers)。系统自带 Docker 支持。 |
| 在计算机上安装 SDK | [获取 SDK](#core62l-low-level-development-get-the-sdk)介绍代码仓库、主机要求和构建环境所需的下载项。 |
| 从源码编译固件 | [从源码构建](#core62l-low-level-development-build-from-source)介绍如何构建启动固件、Linux 内核和系统镜像。 |
| 为核心板设计底板 | 请从[硬件开发](#core62l-hardware-development)的概述开始，然后阅读接口和机械结构页面。 |

#### 核对当前版本 {#core62l-getting-started-next-steps--check-the-version-you-run}

在规划更新或构建前，请先确认板卡当前运行的版本。`cat /etc/som-release` 显示固件版本，`uname -r` 显示内核信息。对照[版本对照表](#core62l-resource-download-version-map)即可确定固件、SDK 和镜像的版本对应关系。

#### 获取帮助 {#core62l-getting-started-next-steps--get-help}

- 常见问题请见[常见问题解答](#core62l-faq)。
- 查看某次发布所对应的固件、SDK 和镜像版本，请参阅[版本对照表](#core62l-resource-download-version-map)。
- 联系技术支持时，请提供固件版本、操作步骤、预期结果和相关的串口控制台输出。分享前请删除密码和内部网络的详细信息。

## Core OS {#core62l-core-os}

Core OS 是运行在 Core62L 上的 Debian 13 系统。本章介绍日常使用、网络连接、显示与声音、远程访问及用户账户。

- [使用 Core OS](#core62l-core-os-using-core-os)
- [网络](#core62l-core-os-network)
- [显示与音频](#core62l-core-os-display-and-audio)
- [远程访问](#core62l-core-os-remote-access)
- [用户与安全设置](#core62l-core-os-users-and-security)

### 使用 Core OS {#core62l-core-os-using-core-os}

Core OS 基于 Debian 13（arm64），采用 Linux 6.18.38 内核。根文件系统为只读，由 dm-verity 保护。用户数据存储在可写层和独立分区中。本页介绍如何在终端中完成日常操作。开发板没有图形桌面，请使用串口控制台或 SSH。

#### 查看软件信息 {#core62l-core-os-using-core-os--identify-the-software}

排查问题或寻求支持前，请记录各项版本信息。

**在开发板上执行**

```bash
cat /etc/som-release
grep PRETTY_NAME /etc/os-release
uname -srmo
cat /proc/device-tree/model
```

在运行 V1.0.0 的 Core62L-EVK 上，这些命令输出如下。

**输出示例**

```text
SOM_PRODUCT=Core62L
SOM_VERSION=V1.0.0
SOM_BUILD_TIME=2026-12-23T03:25:49Z
SOM_LAYOUT=ab1
PRETTY_NAME="Debian GNU/Linux 13 (trixie)"
Linux 6.18.38-core62l aarch64 GNU/Linux
InHand Core62L on Core62L-EVM
```

`sudo somctl status` 同时显示固件版本和 RAUC A/B 槽位状态。

![Core62L 终端显示的固件版本、内核、运行失败的服务和时间同步状态](images/software-checks-6b5e.webp)

使用 `free -h` 和 `df -h` 检查内存和存储空间。

#### 管理文件与存储 {#core62l-core-os-using-core-os--work-with-files-and-storage}

请将自己的文件保存在用户主目录和 `/userdata` 下。eMMC 的布局如下。

| 路径 | 用途 | 更新后是否保留 |
| --- | --- | --- |
| `/` | 带可写叠加层的只读系统 | 修改过的文件在更新后保留，并会遮盖新版同名文件 |
| `/home` | 位于可写层的用户主目录 | 是 |
| `/userdata` | 用户数据，ext4 | 是 |
| `/persist` | 持久化系统数据 | 是 |
| `/audit` | 审计日志分区 | 是 |
| `/tmp` | 使用内存的 tmpfs | 否，重启时清空 |

根文件系统的叠加层写入 `/userdata`，因此已安装的文件和用户数据占用同一分区的空间。使用 `df -h /userdata` 查看剩余空间。

`/userdata` 下的新目录归 `root` 所有。请先创建目录，再将文件放入其中。

**在开发板上执行**

```bash
sudo install -d -o debian -g debian /userdata/app
```

使用以下命令列出存储设备。

**在开发板上执行**

```bash
lsblk -o NAME,SIZE,TYPE,FSTYPE,MOUNTPOINT
```

完整输出及各分区的用途见[存储与启动](#core62l-system-configuration-storage-and-boot)。

系统使用 RAUC A/B 槽位更新。更新时写入非活动槽位，可写层、`/userdata` 和 `/persist` 不会回滚。详见[系统更新](#core62l-system-configuration-system-updates)。

#### 安装 Debian 软件包 {#core62l-core-os-using-core-os--install-debian-packages}

系统已配置 Debian 软件仓库（trixie、trixie-updates 和 trixie-security）。使用以下命令刷新软件包索引并安装软件包。

**在开发板上执行**

```bash
sudo apt-get update
sudo apt-get install PACKAGE_NAME
```

软件包安装到 `/userdata` 上的可写层，系统更新后仍会保留。软件包与用户文件共用存储空间，请使用 `df -h /userdata` 查看。

用于产品时，建议使用 SDK 将所需软件包预先集成到自定义镜像中，省去逐板安装的步骤。详见[定制 SDK](#core62l-low-level-development-customize)。

#### 运行管理命令 {#core62l-core-os-using-core-os--run-administrative-commands}

首个用户为 `debian`。命令需要管理员权限时，请在命令前加上 `sudo`。

**在开发板上执行**

```bash
sudo somctl status
```

按提示输入密码。输入时不显示字符。

`debian` 用户无需 sudo 即可读取日志并使用串口、GPIO、I2C 和 SPI 设备。该用户未加入 `docker` 组，管理 Docker 需要使用 sudo。账户和密码设置见[用户与安全设置](#core62l-core-os-users-and-security)。

`somctl` 是板载工具，用于查看状态、管理安全设置和更新系统。

| 命令 | 显示内容或功能 |
| --- | --- |
| `sudo somctl status` | 固件版本和 RAUC A/B 槽位状态 |
| `sudo somctl security` | 安全策略和 RAUC 证书指纹 |
| `sudo somctl audit` | 最近 100 条审计记录 |
| `sudo somctl update FILE` | 安装 `.raucb` 更新包 |
| `sudo somctl efuse show` | eFuse 状态和加载程序签名密钥 |

#### 管理服务与日志 {#core62l-core-os-using-core-os--manage-services-and-logs}

开发板运行 systemd。使用以下命令列出运行失败的服务。

**在开发板上执行**

```bash
systemctl --failed --no-pager
```

`0 loaded units listed.` 表示所有服务均正常。使用以下命令检查某个服务并查看本次启动以来的日志。

**在开发板上执行**

```bash
systemctl status SERVICE_NAME --no-pager
sudo journalctl -u SERVICE_NAME -b -n 100 --no-pager
```

如果正在跟踪新消息，按 Ctrl+C 可停止 `journalctl -f`。

访问事件同时写入系统日志和 `/audit/som.log`，详见[用户与安全设置](#core62l-core-os-users-and-security--audit-log) 中的审计日志一节。

系统已安装 Docker 和 Docker Compose。Docker 会在首次使用时启动。如果已有容器，Docker 会随系统启动。

**在开发板上执行**

```bash
docker --version
docker compose version
```

容器部署见[容器](#core62l-application-deployment-containers)。

#### 设置时间和时区 {#core62l-core-os-using-core-os--set-the-time-and-time-zone}

开发板使用 PCF8563 实时时钟（`rtc0`）计时，并通过 NTP 进行网络对时。使用以下命令检查时钟。

**在开发板上执行**

```bash
timedatectl
chronyc tracking
```

开发板完成时间同步后，`timedatectl` 的输出如下。

**输出示例**

```text
               Local time: Wed 2026-12-23 05:52:25 UTC
           Universal time: Wed 2026-12-23 05:52:25 UTC
                 RTC time: Wed 2026-12-23 05:52:26
                Time zone: Etc/UTC (UTC, +0000)
System clock synchronized: yes
              NTP service: active
          RTC in local TZ: no
```

新板初始时区为 UTC。如需设置其他时区，请将 `Region/City` 替换为列表中的值。

**在开发板上执行**

```bash
timedatectl list-timezones
sudo timedatectl set-timezone Region/City
```

如果启动信息中出现 `low voltage detected, date/time is not reliable until set`，说明 RTC 曾经断电或从未设置过时间。请连接网络并等待时间同步。如果每次断电重启后都出现此信息，请检查底板上的 RTC 备用电池。

#### 重启与关机 {#core62l-core-os-using-core-os--restart-and-power-off}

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

等待系统完成关机后，再断开 12 V 电源。

#### 故障排查 {#core62l-core-os-using-core-os--troubleshooting}

| 现象 | 处理方法 |
| --- | --- |
| 找不到命令 | 检查拼写，确认当前镜像版本中有该命令。 |
| 服务无法启动 | 运行 `systemctl status SERVICE_NAME --no-pager` 和 `sudo journalctl -u SERVICE_NAME -b --no-pager`，然后修复出现的第一个错误。 |
| `apt-get update` 失败 | 检查网络、DNS 和系统时间，详见[网络](#core62l-core-os-network)。 |
| `/userdata` 已满 | 使用 `df -h` 和 `du` 查找大文件。根文件系统的叠加层也使用该分区。 |
| 系统更新后，修改过的系统文件遮盖了新版同名文件 | 将自己的修改移到系统路径之外，再从可写层中移除该文件。 |
| 每次启动都出现 `low voltage detected` | 检查底板上的 RTC 备用供电。 |
| 关机后开发板没有重新启动 | 断开电源，等待几秒钟，然后重新接通 12 V 电源。 |

### 网络 {#core62l-core-os-network}

Core62L-EVM 配备两个 10/100 Mbps 以太网端口、Wi-Fi、蓝牙，以及一个用于 4G 通信模块的 Mini PCIe 插槽。这些接口均由 NetworkManager 管理。本页介绍默认配置及其检查和修改方法。

#### 以太网 {#core62l-core-os-network--ethernet}

两个 RJ45 端口均位于 J15 接口组。Linux 将第一个端口命名为 `end0`，第二个端口命名为 `end1`。默认配置如下。

| 端口 | 默认配置 |
| --- | --- |
| `end0`（第一个端口） | IPv4 DHCP |
| `end1`（第二个端口） | 静态地址 `192.168.4.100/24`，无默认路由 |

将 `end0` 连接到通过 DHCP 分配地址的路由器。如需为 `end0` 设置静态地址，请将以下所有地址替换为适合本地网络的值。

**在开发板上执行**

```bash
sudo nmcli connection modify primary ipv4.method manual ipv4.addresses YOUR_ADDRESS/PREFIX ipv4.gateway YOUR_GATEWAY ipv4.dns YOUR_DNS
sudo nmcli connection up primary
```

!!! note "说明"

    修改当前 SSH 会话所用端口的连接配置可能导致会话中断。请尽量通过串口控制台修改地址。


使用固定地址 `192.168.4.100` 即可通过 `end1` 从计算机直连开发板，无需路由器。为计算机分配同一子网中尚未使用的地址，例如 `192.168.4.10`，子网掩码为 `255.255.255.0`。

!!! note "说明"

    如果开发板没有出厂身份记录，`end1` 会在每次启动时获取随机 MAC 地址，`end0` 则使用 SoC 中保存的地址。启动信息中会显示 `Use random MAC address`。


#### Wi-Fi {#core62l-core-os-network--wi-fi}

开发板上的 RTL8821CS Wi-Fi 模块通过 SDIO 连接。Linux 将此接口命名为 `wlan0`。

请先连接 Wi-Fi 天线。天线线缆一端接评估板的射频连接器 J21，另一端扣接到板载射频连接器 CON1。未接天线时，模块可能搜不到网络。连接或移动天线线缆前，请先断电。

运行以下命令连接网络。

**在开发板上执行**

```bash
sudo nmcli radio wifi on
sudo nmcli --ask device wifi connect "YOUR_WIFI_SSID" ifname wlan0
```

按提示输入 Wi-Fi 密码。输入时不显示字符。NetworkManager 会保存连接配置，并在重启后自动重新连接。

#### 蓝牙 {#core62l-core-os-network--bluetooth}

Wi-Fi 模块还通过 UART 提供蓝牙功能，蓝牙和 Wi-Fi 共用 J21 天线。请使用以下命令检查控制器。

**在开发板上执行**

```bash
bluetoothctl show
```

启动日志中 RTL8821CS 控制器对应的信息为 `hci0`。使用 `bluetoothctl` 扫描设备并配对。

#### 蜂窝网络 {#core62l-core-os-network--cellular}

Mini PCIe 插槽 U33 可安装 4G 通信模块。系统支持 EC200M、EC200S 和 EC200G USB 通信模块。

!!! warning "警告"

    Mini PCIe 插槽的供电电压约为 3.8 V，与标准的 3.3 V 供电不同。请仅使用支持约 3.8 V 供电的通信模块。


按以下步骤安装通信模块和 SIM 卡。

**1.** 断开 12 V 电源。
**2.** 将通信模块插入 Mini PCIe 插槽 U33 并固定。
**3.** 将 micro SIM 卡插入 SIM 卡槽 U35。
**4.** 将蜂窝天线连接到射频连接器 J22，然后重新接通电源。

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

这两项设置均在开发板重启后生效。

#### 检查连接 {#core62l-core-os-network--check-the-connection}

列出网络接口及其地址，然后检查 NetworkManager 已激活的设备。

**在开发板上执行**

```bash
ip -br address
nmcli device status
```

在运行 V1.0.0 的 Core62L-EVK 上，当 `end0` 接入 DHCP 网络时，这些命令输出如下。

**输出示例**

```text
lo               UNKNOWN        127.0.0.1/8 ::1/128
end0             UP             192.0.2.97/24 fe80::200:5eff:fe00:5301/64
end1             UP             192.168.4.100/24
can0             DOWN
can1             DOWN
wlan0            DOWN

DEVICE   TYPE      STATE                   CONNECTION
end0     ethernet  connected               primary
end1     ethernet  connected               direct
lo       loopback  connected (externally)  lo
wlan0    wifi      disconnected            --
ttyUSB5  gsm       unavailable             --
can0     can       unmanaged               --
can1     can       unmanaged               --
```

链路接通时，`end0` 显示 `connected` 及其 DHCP 地址。未插入 SIM 卡时，`ttyUSB5` 显示 `unavailable`。`can0` 和 `can1` 接口不由 NetworkManager 管理，请在应用中配置 CAN。仅凭链路状态无法确认能否访问互联网，请使用 `ip route` 检查路由。

![Core62L 终端显示的两个以太网端口、Wi-Fi 和蜂窝通信模块的状态](images/network-check-6c56.webp)

#### 故障排查 {#core62l-core-os-network--troubleshooting}

| 现象 | 处理方法 |
| --- | --- |
| `end0` 没有地址 | 检查网线是否接好，并确认路由器提供 DHCP 服务。 |
| 无法访问 `192.168.4.100` | 按上文示例为计算机分配同一子网中尚未使用的地址，并将网线连接到第二个 RJ45 端口。 |
| `wlan0` 显示 `disconnected` | 检查 Wi-Fi 天线是否已连接到 J21，然后运行 `sudo nmcli radio wifi on` 并使用 `sudo nmcli --ask device wifi connect` 连接。 |
| `ttyUSB5` 显示 `unavailable` | 将 SIM 卡插入 U35，确认通信模块型号受支持且可使用约 3.8 V 供电。 |
| 检测不到通信模块 | 检查通信模块是否已在 U33 插紧，天线是否已接到 J22。重启开发板。 |
| 开发板的 IP 地址发生变化 | `end0` 使用 DHCP。请按上文所述设置静态地址，或使用 `end1` 及其地址 `192.168.4.100`。 |

### 显示与音频 {#core62l-core-os-display-and-audio}

Core62L 通过 MIPI DSI 输出视频。在 Core62L-EVM 底板上，DSI 信号经 SN65DSI83 桥接芯片送至 LVDS 连接器，音频由 TLV320AIC3106 编解码器提供。以上为评估板的实现方式，自定义底板可采用其他方式使用 DSI 端口。

#### 连接显示屏 {#core62l-core-os-display-and-audio--connect-a-display}

将 LVDS 屏幕连接到 40 针 FPC 连接器 J11。设备树中配置的屏幕是 Formike KWH101FL06，分辨率为 1024 × 600，接口为 LVDS。评估板还支持通过同一组 FPC 排线连接 I2C 触摸屏。

更换其他型号的屏幕需要修改设备树。请编辑评估板设备树中的 `panel` 节点，然后重新构建镜像，具体步骤见[定制 SDK](#core62l-low-level-development-customize)。

连接 FPC 排线时请保持断电。将排线平直插入连接器并锁紧，然后再为 J5 接通 12 V 电源。

#### 检查显示功能 {#core62l-core-os-display-and-audio--check-the-display}

启动后，使用以下命令检查显示驱动是否已加载。

**在开发板上执行**

```bash
grep -Hs . /sys/class/drm/*/status
```

在运行 V1.0.0 的 Core62L-EVM 上，输出如下。

**输出示例**

```text
/sys/class/drm/card0-LVDS-1/status:connected
```

由于 LVDS 桥接芯片不报告热插拔信号，即使未连接屏幕，LVDS 连接器的状态也始终显示为 `connected`。这只能说明显示驱动已加载。请直接观察屏幕以确认其是否正常工作。内核启动时应出现画面。

#### 声音 {#core62l-core-os-display-and-audio--sound}

评估板的 3.5 mm 耳麦插孔 J12 连接到 TLV320AIC3106 编解码器，支持耳机播放和麦克风录音。请检查系统是否识别到声卡。

**在开发板上执行**

```bash
cat /proc/asound/cards
```

**输出示例**

```text
 0 [Core62LEVM     ]: simple-card - Core62L-EVM
                      Core62L-EVM
```

0 号声卡是板载编解码器。

![Core62L 终端显示的 LVDS 连接器状态和声卡信息](images/display-audio-check-0a87.webp)

V1.0.0 的软件包清单中没有 `alsa-utils`，因此系统未预装 `aplay`、`arecord` 和 `alsamixer` 等命令行工具。可以在应用中通过 ALSA 库（已安装 `libasound2`）播放和录音，也可以自行安装 `alsa-utils`，方法见[使用 Core OS](#core62l-core-os-using-core-os--install-debian-packages)。

#### 触摸 {#core62l-core-os-display-and-audio--touch}

显示组件可选配 I2C 触摸屏。内核会将已连接的触摸控制器注册为输入设备。请列出开发板上的输入设备，查找触摸设备条目。

**在开发板上执行**

```bash
cat /proc/bus/input/devices
```

如果没有触摸设备条目，请检查屏幕组件是否选配了 I2C 触摸功能，以及 FPC 排线是否已在 J11 插紧。

#### 故障排查 {#core62l-core-os-display-and-audio--troubleshooting}

| 现象 | 处理方法 |
| --- | --- |
| 屏幕没有画面 | 断电，重新插紧 J11 上的 FPC 排线，然后再次通电。检查屏幕是否符合系统支持的 1024 × 600 时序。 |
| `/proc/asound/cards` 中没有声卡 | 确认底板是 Core62L-EVM。编解码器位于评估板上。 |
| 输入设备列表中没有触摸设备 | 检查屏幕组件是否选配了 I2C 触摸功能，然后断电并重新插紧 J11 上的 FPC 排线。 |

### 远程访问 {#core62l-core-os-remote-access}

可以从同一网络中的另一台计算机通过 SSH 登录 Core62L。开发板运行 OpenSSH 服务器，从首次启动起就接受密码登录。新板首次使用初始密码登录后，系统会立即要求更改密码。完整的首次登录过程见[首次启动](#core62l-getting-started-first-boot--set-the-first-password)。Core OS 不提供远程桌面。

#### 通过 SSH 登录 {#core62l-core-os-remote-access--log-in-with-ssh}

**1.** 使用网线将开发板连接到网络。
**2.** 在串口控制台使用 `ip -br -4 addr show end0` 查看开发板地址。如果用网线直连第二个端口，请使用固定地址 `192.168.4.100`。
**3.** 在计算机上运行以下命令。

```bash
ssh debian@BOARD_IP
```

**4.** 首次连接时，SSH 会显示开发板的主机密钥指纹。每块开发板在首次启动配置期间都会生成自己的 SSH 主机密钥，串口控制台会同时打印 ED25519 密钥指纹。核对两个指纹后，输入 `yes`。
**5.** 输入 `debian` 的密码。输入时不显示字符。新板的初始密码见[首次登录说明](https://developer.inhand.com/docs/core62l/getting-started/first-boot/#set-the-first-password)，系统会要求先设置新密码，之后才能进入命令行，详见[首次启动](#core62l-getting-started-first-boot--set-the-first-password)。

`root` 账户已锁定，无法通过 SSH 登录。

输入 `exit` 或按 Ctrl+D 关闭会话。

!!! warning "警告"

    如果重新安装了系统，开发板会生成新的主机密钥，SSH 将拒绝连接并显示 `REMOTE HOST IDENTIFICATION HAS CHANGED` 警告。请仅移除旧条目，然后重新连接并核对新指纹。

    ```bash
    ssh-keygen -R BOARD_IP
    ```

    密钥意外变更可能表示连接到了另一台设备。


#### 使用 SSH 密钥 {#core62l-core-os-remote-access--use-ssh-keys}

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

确认所有需要远程访问的账户均可使用密钥登录后，可以在 SSH 策略中关闭密码登录。详见[用户与安全设置](#core62l-core-os-users-and-security)。更改 SSH 设置期间请保持串口控制台可用。

#### 传输文件 {#core62l-core-os-remote-access--transfer-files}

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

#### 故障排查 {#core62l-core-os-remote-access--troubleshooting}

| 现象 | 处理方法 |
| --- | --- |
| `Connection timed out` 或 `No route to host` | 检查开发板是否已通电并接入网络，计算机是否在同一网络。请使用串口控制台显示的地址。 |
| `Connection refused` | 检查开发板是否已完成启动，地址是否正确。在串口控制台使用 `systemctl status ssh --no-pager` 检查 SSH 服务。 |
| 登录后出现类似 `setlocale: LC_CTYPE: cannot change locale` 的警告 | 此警告不影响使用。镜像仅包含 C 和 C.utf8 两种区域设置，命令仍可正常运行。 |
| 使用密钥登录时仍提示输入密码 | 在计算机上运行 `ssh -v debian@BOARD_IP` 查看客户端使用的私钥。在开发板上检查 `~/.ssh` 的权限是否为 700，`~/.ssh/authorized_keys` 的权限是否为 600，并确认后者包含所用账户对应的密钥。 |
| `REMOTE HOST IDENTIFICATION HAS CHANGED` | 如已重装系统，使用 `ssh-keygen -R BOARD_IP` 移除旧条目。否则请检查是否连接到了正确的设备。 |
| 密码被拒绝 | 密码在首次启动时设置。如果忘记密码，请使用 SD 卡安装程序重置系统。此操作会擦除 eMMC。 |

### 用户与安全设置 {#core62l-core-os-users-and-security}

本页介绍 Core OS 的账户、密码和 SSH 访问设置。Core62L 出厂时提供一个账户 `debian`，初始密码见[首次登录说明](https://developer.inhand.com/docs/core62l/getting-started/first-boot/#set-the-first-password)。系统其余部分保持受限状态。`root` 已锁定，密码、SSH 和审计日志均由安全策略控制。

#### 首次启动时创建的账户 {#core62l-core-os-users-and-security--accounts-created-at-first-boot}

首次启动时系统会自动完成配置，无需连接串口控制台或重启。控制台会显示 `som-enroll.service` 正在注册首个本地管理员，随后显示开发板生成自己的 SSH 主机密钥并打印 ED25519 密钥指纹，最后输出以下信息。

```text
Setup complete. Starting the system. Log in as debian on this console or over SSH.
```

![Core62L 串口控制台显示的首次启动配置、ED25519 指纹和登录提示](images/serial-first-login-fb13.webp)

初始登录账户为 `debian`，密码见[首次登录说明](https://developer.inhand.com/docs/core62l/getting-started/first-boot/#set-the-first-password)。更改密码前，无法用初始密码进入命令行、执行命令或传输文件。请通过串口控制台或 SSH 完成首次登录，步骤见[首次启动](#core62l-getting-started-first-boot--set-the-first-password)。

!!! warning "警告"

    初始密码是公开的，首个登录的人可以设置新密码。请在直连或可信网络环境中完成首次登录，或在安装前将自己的密码写入 `sysconfig.txt`。在该处设置的密码只要符合规则，就会直接生效，系统不会强制更改。


`root` 账户保持锁定。`debian` 用户无需 sudo 即可读取日志并使用串口、GPIO、I2C 和 SPI 设备。该用户未加入 `docker` 组，管理 Docker 需要使用 sudo。

#### 密码规则与账户锁定 {#core62l-core-os-users-and-security--password-rules-and-lockout}

密码必须满足以下所有要求。

- 长度至少为 12 个字符。
- 至少包含小写字母、大写字母、数字和符号中的三类字符。
- 同一字符连续出现不得超过三次。
- 不得使用常见词典单词。

15 分钟内登录失败 5 次会将账户锁定 10 分钟。请等待 10 分钟，或请管理员使用以下命令解锁账户。

**在开发板上执行**

```bash
sudo faillock --user NAME --reset
```

通过 SSH 登录时，每次连接最多允许尝试 3 次密码。

密码和锁定规则在安全策略的 `[account]` 小节（`security.toml`）以及 PAM 配置文件（`faillock.conf`、`common-password`）中设置。安全策略作为系统 initramfs 的一部分参与签名。如需更改，请使用 SDK 构建自定义镜像，直接编辑开发板上的文件无法完成此项修改。

#### 更改密码 {#core62l-core-os-users-and-security--change-your-password}

以需要更改密码的用户身份运行 `passwd`。输入一次当前密码，再输入两次新密码。输入时不显示字符。

**在开发板上执行**

```bash
passwd
```

新密码同样须符合上述规则。如果密码被拒绝，请增加密码长度或使用更多种类的字符。

#### 添加用户 {#core62l-core-os-users-and-security--add-a-user}

创建用户，并设置符合上述规则的密码。

**在开发板上执行**

```bash
sudo adduser --gecos '' --disabled-password USERNAME
sudo passwd USERNAME
```

新用户可以通过串口控制台和 SSH 登录，但需要加入首个用户所属的相应用户组后才能访问设备。例如，使用以下命令允许新用户访问串口、GPIO 和 I2C。

**在开发板上执行**

```bash
sudo usermod -aG dialout,gpio,i2c USERNAME
```

用户组变更在下次登录时生效。

#### SSH 策略 {#core62l-core-os-users-and-security--ssh-policy}

SSH 密码登录由安全策略的 `[ssh]` 小节控制。安全策略文件 `security.toml` 经过签名并包含在系统 initramfs 中。请先按[远程访问](#core62l-core-os-remote-access) 中的说明设置密钥登录，确认每个账户均可用密钥登录后，再禁用密码登录。更改 SSH 设置期间请保持串口控制台可用。

#### 审计日志 {#core62l-core-os-users-and-security--audit-log}

访问事件同时写入系统日志和 `/audit/som.log`。日志文件达到 1 MiB 时轮转，共保留 16 个文件。日志中不记录 sudo 命令的参数。

使用 `sudo somctl audit` 查看最近 100 条审计记录，使用 `sudo somctl security` 查看安全策略和 RAUC 证书指纹。

**在开发板上执行**

```bash
sudo somctl audit
sudo somctl security
```

#### 故障排查 {#core62l-core-os-users-and-security--troubleshooting}

| 现象 | 处理方法 |
| --- | --- |
| 新密码被拒绝 | 密码长度至少为 12 个字符，且须包含小写字母、大写字母、数字和符号中的至少三类。同一字符连续出现不得超过三次，并请避免使用词典单词。 |
| 账户已锁定 | 15 分钟内输错密码 5 次会锁定登录 10 分钟。请等待解锁，或以管理员身份运行 `sudo faillock --user NAME --reset`。 |
| 通过 SSH 登录后立即提示更改密码 | 尚未更改密码的开发板会出现此提示，属于正常现象。请完成密码更改。SSH 连接随后会关闭，请使用新密码重新登录。 |
| 不使用 sudo 就无法运行 Docker 命令 | 这是预期行为。首个用户未加入 `docker` 组。 |
| 账户被锁定且忘记了密码 | 使用 SD 卡安装程序重新安装系统。此操作会擦除 eMMC。 |

## 系统配置 {#core62l-system-configuration}

本节介绍 Core62L 的数据存储方式和启动过程、设备运行时可修改的设置、签名 A/B 系统更新的工作原理，以及看门狗和实时时钟的运行方式。

### 本节内容 {#core62l-system-configuration--about-these-pages}

配置存储、修改设备设置、安装系统更新，或在产品中使用看门狗和实时时钟时，可查阅本节。请先阅读[存储与启动](#core62l-system-configuration-storage-and-boot)，了解数据存放位置和 A/B 槽位的工作方式。

- [存储与启动](#core62l-system-configuration-storage-and-boot)
- [系统设置](#core62l-system-configuration-system-settings)
- [系统更新](#core62l-system-configuration-system-updates)
- [看门狗与 RTC](#core62l-system-configuration-watchdog-and-rtc)

### 存储与启动 {#core62l-system-configuration-storage-and-boot}

Core62L 从板载 8 GB eMMC 启动。启动 ROM、U-Boot SPL 和 U-Boot 在运行镜像前对其进行验证。内核使用受 dm-verity 保护的只读根文件系统运行。本页介绍启动顺序、eMMC 布局、数据存放位置，以及如何从 SD 卡启动以安装或恢复系统。签名密钥及未锁定板卡上哪些检查会强制执行、哪些不会，详见[安全启动与签名密钥](#core62l-low-level-development-secure-boot)。

#### 启动顺序 {#core62l-system-configuration-storage-and-boot--boot-sequence}

**1.** 启动 ROM 启动 TF-A。BL1 初始化 1 GiB DDR4 内存，随后 BL31 启动。
**2.** U-Boot SPL 和 U-Boot 2026.01 从 eMMC 的 `loader` 分区（`mmc0`）加载。它们在启动各引导镜像之前使用 RSA-4096 签名验证镜像。
**3.** U-Boot 打印启动介质和当前槽位，例如 `startup: boot medium eMMC (mmc0)` 和 `startup: mmc0 slot A`。它还会检查 SD 卡（`mmc1`）上是否有安装程序。
**4.** U-Boot 加载包含 Linux 6.18.38 的签名内核 FIT 并启动内核。
**5.** 内核挂载当前槽位的只读根文件系统，并将系统可写层放在 `/userdata` 上。

![Core62L 的串口控制台启动消息，从 TF-A、U-Boot 到内核和登录提示](images/boot-sequence-cead.webp)

将[串口控制台](#core62l-low-level-development-serial-console)设为 115200 8N1，观察启动过程。

#### 完整启动日志 {#core62l-system-configuration-storage-and-boot--full-boot-log}

以下日志记录了从上电到出现登录提示的完整正常启动过程。日志采集自运行 V1.0.0 固件的 Core62L-EVM，记录于一次重启过程中。较长的哈希值已省略。

**输出示例**

```text
NOTICE:  Booting Trusted Firmware
NOTICE:  BL1: v2.14.0(release):12.01.00.05
NOTICE:  BL1: Built : 00:00:00, Jan  1 2026
NOTICE:  BL1: dram_class: 10
NOTICE:  BL1: dram_size: 0x40000000
NOTICE:  DDR init done
NOTICE:  ENTERING WFI - end of bl1
NOTICE:  BL31: v2.14.0(release):12.01.00.05
NOTICE:  BL31: Built : 00:00:00, Jan  1 2026
NOTICE:  SYSFW ABI: 4.0 (firmware rev 0x000c '12.1.2--v12.01.02 (Clever Cat)')

U-Boot SPL 2026.01-core62l-1.0.0 (Dec 23 2026 - 03:25:49 +0000)
SPL initial stack usage: 1888 bytes
WDT:   Started watchdog with servicing every 7500ms (30s timeout)
Trying to boot from MMC1
## Checking hash(es) for config conf-0 ... sha512,rsa4096:custMpk+ OK
## Checking hash(es) for Image uboot ... sha512+ OK
Authentication passed
## Checking hash(es) for Image fdt-0 ... sha512+ OK
Authentication passed


U-Boot 2026.01-core62l-1.0.0 (Dec 23 2026 - 03:25:49 +0000)

SoC:   AM62LX SR1.1 HS-FS
Model: InHand Core62L
DRAM:  1 GiB
Core:  46 devices, 23 uclasses, devicetree: separate
WDT:   Started watchdog with servicing every 7500ms (30s timeout)
MMC:   mmc@fa10000: 0, mmc@fa00000: 1
In:    nulldev
Out:   serial
Err:   serial
startup: boot medium eMMC (mmc0)
Loading Environment from MMC... Reading from MMC(0)... OK
startup: mmc0 slot A
## Loading kernel (any) from FIT Image at 85000000 ...
   Using 'conf-evm' configuration
   Verifying Hash Integrity ... sha512,rsa4096:custMpk+ OK
   Trying 'kernel' kernel subimage
     Description:  Linux
     Created:      2026-12-23   3:25:49 UTC
     Type:         Kernel Image
     Compression:  lz4 compressed
     Data Start:   0x850000b4
     Data Size:    9800971 Bytes = 9.3 MiB
     Architecture: AArch64
     OS:           Linux
     Load Address: 0x82400000
     Entry Point:  0x82400000
     Hash algo:    sha512
     Hash value:   [removed]
   Verifying Hash Integrity ... sha512+ OK
## Loading ramdisk (any) from FIT Image at 85000000 ...
   Using 'conf-evm' configuration
   Verifying Hash Integrity ... sha512,rsa4096:custMpk+ OK
   Trying 'ramdisk' ramdisk subimage
     Description:  initramfs
     Created:      2026-12-23   3:25:49 UTC
     Type:         RAMDisk Image
     Compression:  uncompressed
     Data Start:   0x85958ed0
     Data Size:    4455841 Bytes = 4.2 MiB
     Architecture: AArch64
     OS:           Linux
     Load Address: 0x84000000
     Entry Point:  unavailable
     Hash algo:    sha512
     Hash value:   [removed]
   Verifying Hash Integrity ... sha512+ OK
   Loading ramdisk from 0x85958ed0 to 0x84000000
## Loading fdt (any) from FIT Image at 85000000 ...
   Using 'conf-evm' configuration
   Verifying Hash Integrity ... sha512,rsa4096:custMpk+ OK
   Trying 'fdt-evm' fdt subimage
     Description:  Core62L evm
     Created:      2026-12-23   3:25:49 UTC
     Type:         Flat Device Tree
     Compression:  uncompressed
     Data Start:   0x85d98d78
     Data Size:    52811 Bytes = 51.6 KiB
     Architecture: AArch64
     Load Address: 0x84f00000
     Hash algo:    sha512
     Hash value:   [removed]
   Verifying Hash Integrity ... sha512+ OK
   Loading fdt from 0x85d98d78 to 0x84f00000
   Booting using the fdt blob at 0x84f00000
Working FDT set to 84f00000
   Uncompressing Kernel Image to 82400000
   Loading Ramdisk to bdf11000, end be350da1 ... OK
   Loading Device Tree to 00000000bdf01000, end 00000000bdf10e4a ... OK
Working FDT set to bdf01000

Starting kernel ...

[    0.000000] Booting Linux on physical CPU 0x0000000000 [0x410fd034]
[    0.000000] Linux version 6.18.38-core62l (builder@example) (aarch64-none-linux-gnu-gcc (Arm GNU Toolchain 15.2.Rel1 (Build arm-15.86)) 15.2.1 20251203, GNU ld (Arm GNU Toolchain 15.2.Rel1 (Build arm-15.86)) 2.45.1.20251203) #1 SMP PREEMPT_RT Wed Dec 23 03:25:49 UTC 2026
[    0.000000] KASLR enabled
[    0.000000] Machine model: InHand Core62L on Core62L-EVM
[    0.000000] efi: UEFI not found.
[    0.000000] OF: reserved mem: 0x0000000080200000..0x00000000819fffff (24576 KiB) nomap non-reusable optee@80200000
[    0.000000] OF: reserved mem: 0x0000000080000000..0x00000000801fffff (2048 KiB) nomap non-reusable tfa@80000000
[    0.000000] Zone ranges:
[    0.000000]   DMA      [mem 0x0000000080000000-0x00000000bfffffff]
[    0.000000]   DMA32    empty
[    0.000000]   Normal   empty
[    0.000000] Movable zone start for each node
[    0.000000] Early memory node ranges
[    0.000000]   node   0: [mem 0x0000000080000000-0x00000000819fffff]
[    0.000000]   node   0: [mem 0x0000000081a00000-0x00000000bfffffff]
[    0.000000] Initmem setup node 0 [mem 0x0000000080000000-0x00000000bfffffff]
[    0.000000] cma: Reserved 32 MiB at 0x00000000bbe00000
[    0.000000] psci: probing for conduit method from DT.
[    0.000000] psci: PSCIv1.1 detected in firmware.
[    0.000000] psci: Using standard PSCI v0.2 function IDs
[    0.000000] psci: Trusted OS migration not required
[    0.000000] psci: SMC Calling Convention v1.5
[    0.000000] psci: OSI mode supported.
[    0.000000] percpu: Embedded 21 pages/cpu s48816 r8192 d29008 u86016
[    0.000000] Detected VIPT I-cache on CPU0
[    0.000000] CPU features: detected: GICv3 CPU interface
[    0.000000] CPU features: kernel page table isolation disabled by kernel configuration
[    0.000000] CPU features: detected: ARM erratum 845719
[    0.000000] alternatives: applying boot alternatives
[    0.000000] Kernel command line: console=ttyS0,115200n8 rauc.slot=A som.bootdev=mmc0 som.device_type=HS-FS gpt
[    0.000000] printk: log buffer data + meta data: 131072 + 458752 = 589824 bytes
[    0.000000] Dentry cache hash table entries: 131072 (order: 8, 1048576 bytes, linear)
[    0.000000] Inode-cache hash table entries: 65536 (order: 7, 524288 bytes, linear)
[    0.000000] software IO TLB: SWIOTLB bounce buffer size adjusted to 1MB
[    0.000000] software IO TLB: area num 1.
[    0.000000] software IO TLB: mapped [mem 0x00000000beb00000-0x00000000bec00000] (1MB)
[    0.000000] Built 1 zonelists, mobility grouping on.  Total pages: 262144
[    0.000000] mem auto-init: stack:all(zero), heap alloc:off, heap free:off
[    0.000000] SLUB: HWalign=64, Order=0-3, MinObjects=0, CPUs=1, Nodes=1
[    0.000000] rcu: Preemptible hierarchical RCU implementation.
[    0.000000] rcu: 	RCU restricting CPUs from NR_CPUS=512 to nr_cpu_ids=1.
[    0.000000] rcu: 	RCU_SOFTIRQ processing moved to rcuc kthreads.
[    0.000000] 	No expedited grace period (rcu_normal_after_boot).
[    0.000000] 	Trampoline variant of Tasks RCU enabled.
[    0.000000] 	Tracing variant of Tasks RCU enabled.
[    0.000000] rcu: RCU calculated value of scheduler-enlistment delay is 100 jiffies.
[    0.000000] rcu: Adjusting geometry for rcu_fanout_leaf=16, nr_cpu_ids=1
[    0.000000] RCU Tasks: Setting shift to 0 and lim to 1 rcu_task_cb_adjust=1 rcu_task_cpu_ids=1.
[    0.000000] RCU Tasks Trace: Setting shift to 0 and lim to 1 rcu_task_cb_adjust=1 rcu_task_cpu_ids=1.
[    0.000000] NR_IRQS: 64, nr_irqs: 64, preallocated irqs: 0
[    0.000000] GICv3: GIC: Using split EOI/Deactivate mode
[    0.000000] GICv3: 960 SPIs implemented
[    0.000000] GICv3: 0 Extended SPIs implemented
[    0.000000] Root IRQ handler: gic_handle_irq
[    0.000000] GICv3: GICv3 features: 16 PPIs
[    0.000000] GICv3: GICD_CTLR.DS=0, SCR_EL3.FIQ=1
[    0.000000] GICv3: CPU0: found redistributor 0 region 0:0x0000000001840000
[    0.000000] ITS [mem 0x01820000-0x0182ffff]
[    0.000000] GIC: enabling workaround for ITS: Socionext Synquacer pre-ITS
[    0.000000] ITS@0x0000000001820000: Devices Table too large, reduce ids 20->19
[    0.000000] ITS@0x0000000001820000: allocated 524288 Devices @83800000 (flat, esz 8, psz 64K, shr 0)
[    0.000000] ITS: using cache flushing for cmd queue
[    0.000000] GICv3: using LPI property table @0x0000000081c30000
[    0.000000] GIC: using cache flushing for LPI property table
[    0.000000] GICv3: CPU0: using allocated LPI pending table @0x0000000081c40000
[    0.000000] rcu: srcu_init: Setting srcu_struct sizes based on contention.
[    0.000000] arch_timer: cp15 timer running at 200.00MHz (phys).
[    0.000000] clocksource: arch_sys_counter: mask: 0x3ffffffffffffff max_cycles: 0x2e2049d3e8, max_idle_ns: 440795210634 ns
[    0.000000] sched_clock: 58 bits at 200MHz, resolution 5ns, wraps every 4398046511102ns
[    0.000319] Console: colour dummy device 80x25
[    0.000382] Calibrating delay loop (skipped), value calculated using timer frequency.. 400.00 BogoMIPS (lpj=200000)
[    0.000393] pid_max: default: 32768 minimum: 301
[    0.000525] LSM: initializing lsm=capability
[    0.000667] Mount-cache hash table entries: 2048 (order: 2, 16384 bytes, linear)
[    0.000681] Mountpoint-cache hash table entries: 2048 (order: 2, 16384 bytes, linear)
[    0.003167] rcu: Hierarchical SRCU implementation.
[    0.003182] rcu: 	Max phase no-delay instances is 400.
[    0.003665] EFI services will not be available.
[    0.003756] smp: Bringing up secondary CPUs ...
[    0.003785] smp: Brought up 1 node, 1 CPU
[    0.003791] SMP: Total of 1 processors activated.
[    0.003794] CPU: All CPU(s) started at EL2
[    0.003801] CPU features: detected: 32-bit EL0 Support
[    0.003808] CPU features: detected: CRC32 instructions
[    0.003847] alternatives: applying system-wide alternatives
[    0.004422] Memory: 936268K/1048576K available (12288K kernel code, 1256K rwdata, 3908K rodata, 1280K init, 555K bss, 71900K reserved, 32768K cma-reserved)
[    0.005246] devtmpfs: initialized
[    0.015483] clocksource: jiffies: mask: 0xffffffff max_cycles: 0xffffffff, max_idle_ns: 1911260446275000 ns
[    0.015529] posixtimers hash table entries: 512 (order: 3, 20480 bytes, linear)
[    0.015566] futex hash table entries: 256 (16384 bytes on 1 NUMA nodes, total 16 KiB, linear).
[    0.016356] 2G module region forced by RANDOMIZE_MODULE_REGION_FULL
[    0.016395] 0 pages in range for non-PLT usage
[    0.016401] 519408 pages in range for PLT usage
[    0.016683] pinctrl core: initialized pinctrl subsystem
[    0.017386] DMI not present or invalid.
[    0.017992] NET: Registered PF_NETLINK/PF_ROUTE protocol family
[    0.019212] DMA: preallocated 128 KiB GFP_KERNEL pool for atomic allocations
[    0.019725] DMA: preallocated 128 KiB GFP_KERNEL|GFP_DMA pool for atomic allocations
[    0.020541] DMA: preallocated 128 KiB GFP_KERNEL|GFP_DMA32 pool for atomic allocations
[    0.020656] audit: initializing netlink subsys (disabled)
[    0.020984] audit: type=2000 audit(0.020:1): state=initialized audit_enabled=0 res=1
[    0.021664] thermal_sys: Registered thermal governor 'step_wise'
[    0.021668] thermal_sys: Registered thermal governor 'power_allocator'
[    0.021906] ASID allocator initialised with 65536 entries
[    0.029391] /bus@f0000/interrupt-controller@1800000: Fixed dependency cycle(s) with /bus@f0000/interrupt-controller@1800000
[    0.029589] /bus@f0000/i2c@20020000/bridge@2c: Fixed dependency cycle(s) with /bus@f0000/dsi@30500000
[    0.029676] /bus@f0000/dss@30200000: Fixed dependency cycle(s) with /bus@f0000/dsi@30500000
[    0.029699] /bus@f0000/dsi@30500000: Fixed dependency cycle(s) with /bus@f0000/dss@30200000
[    0.029715] /bus@f0000/dsi@30500000: Fixed dependency cycle(s) with /bus@f0000/i2c@20020000/bridge@2c
[    0.035160] /bus@f0000/i2c@20020000/bridge@2c: Fixed dependency cycle(s) with /bus@f0000/dsi@30500000
[    0.036381] /bus@f0000/dss@30200000: Fixed dependency cycle(s) with /bus@f0000/dsi@30500000
[    0.036654] /bus@f0000/dss@30200000: Fixed dependency cycle(s) with /bus@f0000/dsi@30500000
[    0.036728] /bus@f0000/i2c@20020000/bridge@2c: Fixed dependency cycle(s) with /bus@f0000/dsi@30500000
[    0.036797] /bus@f0000/dsi@30500000: Fixed dependency cycle(s) with /bus@f0000/dss@30200000
[    0.036970] /bus@f0000/dsi@30500000: Fixed dependency cycle(s) with /bus@f0000/i2c@20020000/bridge@2c
[    0.039821] /bus@f0000/i2c@20020000/bridge@2c: Fixed dependency cycle(s) with /panel
[    0.039942] /panel: Fixed dependency cycle(s) with /bus@f0000/i2c@20020000/bridge@2c
[    0.041374] HugeTLB: registered 1.00 GiB page size, pre-allocated 0 pages
[    0.041388] HugeTLB: 0 KiB vmemmap can be freed for a 1.00 GiB page
[    0.041394] HugeTLB: registered 32.0 MiB page size, pre-allocated 0 pages
[    0.041397] HugeTLB: 0 KiB vmemmap can be freed for a 32.0 MiB page
[    0.041401] HugeTLB: registered 2.00 MiB page size, pre-allocated 0 pages
[    0.041404] HugeTLB: 0 KiB vmemmap can be freed for a 2.00 MiB page
[    0.041408] HugeTLB: registered 64.0 KiB page size, pre-allocated 0 pages
[    0.041411] HugeTLB: 0 KiB vmemmap can be freed for a 64.0 KiB page
[    0.043398] k3-chipinfo 43000014.chipid: Family:AM62LX rev:SR1.1 JTAGID[0x1bba702f] Detected
[    0.045608] iommu: Default domain type: Translated
[    0.045623] iommu: DMA domain TLB invalidation policy: strict mode
[    0.046001] SCSI subsystem initialized
[    0.046638] usbcore: registered new interface driver usbfs
[    0.046687] usbcore: registered new interface driver hub
[    0.046725] usbcore: registered new device driver usb
[    0.047471] pps_core: LinuxPPS API ver. 1 registered
[    0.047476] pps_core: Software ver. 5.3.6 - Copyright 2005-2007 Rodolfo Giometti <giometti@linux.it>
[    0.047492] PTP clock support registered
[    0.047538] EDAC MC: Ver: 3.0.0
[    0.047998] scmi_core: SCMI protocol bus registered
[    0.048509] FPGA manager framework
[    0.050082] vgaarb: loaded
[    0.050559] clocksource: Switched to clocksource arch_sys_counter
[    0.050897] VFS: Disk quotas dquot_6.6.0
[    0.050920] VFS: Dquot-cache hash table entries: 512 (order 0, 4096 bytes)
[    0.059324] NET: Registered PF_INET protocol family
[    0.059589] IP idents hash table entries: 16384 (order: 5, 131072 bytes, linear)
[    0.060570] tcp_listen_portaddr_hash hash table entries: 512 (order: 3, 20480 bytes, linear)
[    0.060600] Table-perturb hash table entries: 65536 (order: 6, 262144 bytes, linear)
[    0.060612] TCP established hash table entries: 8192 (order: 4, 65536 bytes, linear)
[    0.060745] TCP bind hash table entries: 8192 (order: 8, 655360 bytes, linear)
[    0.061427] TCP: Hash tables configured (established 8192 bind 8192)
[    0.061703] UDP hash table entries: 512 (order: 5, 81920 bytes, linear)
[    0.061855] UDP-Lite hash table entries: 512 (order: 5, 81920 bytes, linear)
[    0.062185] NET: Registered PF_UNIX/PF_LOCAL protocol family
[    0.062901] RPC: Registered named UNIX socket transport module.
[    0.062913] RPC: Registered udp transport module.
[    0.062916] RPC: Registered tcp transport module.
[    0.062919] RPC: Registered tcp-with-tls transport module.
[    0.062922] RPC: Registered tcp NFSv4.1 backchannel transport module.
[    0.062939] PCI: CLS 0 bytes, default 64
[    0.063207] Unpacking initramfs...
[    0.065388] Initialise system trusted keyrings
[    0.066954] workingset: timestamp_bits=46 max_order=18 bucket_order=0
[    0.067471] squashfs: version 4.0 (2009/01/31) Phillip Lougher
[    0.068851] NFS: Registering the id_resolver key type
[    0.068919] Key type id_resolver registered
[    0.068924] Key type id_legacy registered
[    0.068953] nfs4filelayout_init: NFSv4 File Layout Driver Registering...
[    0.068974] nfs4flexfilelayout_init: NFSv4 Flexfile Layout Driver Registering...
[    0.182183] Key type asymmetric registered
[    0.182204] Asymmetric key parser 'x509' registered
[    0.182372] Block layer SCSI generic (bsg) driver version 0.4 loaded (major 243)
[    0.182378] io scheduler mq-deadline registered
[    0.182384] io scheduler kyber registered
[    0.182419] io scheduler bfq registered
[    0.191276] Freeing initrd memory: 4348K
[    0.191747] pinctrl-single 4084000.pinctrl: 147 pins, size 588
[    0.197669] ti-udma-v2 485c4000.dma-controller: Number of rings: 144
[    0.197765] ti-udma-v2 485c4000.dma-controller: Channels: 144 (bchan: 16, chan: 128)
[    0.206918] ti-udma-v2 485c0000.dma-controller: Number of rings: 112
[    0.207000] ti-udma-v2 485c0000.dma-controller: Channels: 97 (tchan + rchan: 97)
[    0.218780] Serial: 8250/16550 driver, 12 ports, IRQ sharing enabled
[    0.233017] loop: module loaded
[    0.234378] megasas: 07.734.00.00-rc1
[    0.239682] tun: Universal TUN/TAP device driver, 1.6
[    0.241046] VFIO - User Level meta-driver version: 0.3
[    0.242759] usbcore: registered new interface driver usb-storage
[    0.243788] i2c_dev: i2c /dev entries driver
[    0.245049] device-mapper: ioctl: 4.50.0-ioctl (2025-04-28) initialised: dm-devel@lists.linux.dev
[    0.245817] sdhci: Secure Digital Host Controller Interface driver
[    0.245827] sdhci: Copyright(c) Pierre Ossman
[    0.246069] sdhci-pltfm: SDHCI platform and OF driver helper
[    0.250079] arm-scmi arm-scmi.0.auto: Using scmi_smc_transport
[    0.250098] arm-scmi arm-scmi.0.auto: SCMI max-rx-timeout: 30ms / max-msg-size: 104bytes / max-msg: 20
[    0.250359] scmi_protocol scmi_dev.1: Enabled polling mode TX channel - prot_id:16
[    0.250958] arm-scmi arm-scmi.0.auto: SCMI RAW Mode initialized for instance 0
[    0.250969] arm-scmi arm-scmi.0.auto: SCMI RAW Mode COEX enabled !
[    0.251057] arm-scmi arm-scmi.0.auto: SCMI Notifications - Core Enabled.
[    0.251114] arm-scmi arm-scmi.0.auto: SCMI Protocol v2.0 'Texas:Instruments' Firmware version 0x0
[    0.251233] arm-scmi arm-scmi.0.auto: Enabling SCMI Quirk [quirk_clock_rates_triplet_out_of_spec]
[    0.281487] usbcore: registered new interface driver usbhid
[    0.281502] usbhid: USB HID core driver
[    0.282236] optee: probing for conduit method.
[    0.282280] optee: revision 4.10
[    0.282819] optee: dynamic shared memory is enabled
[    0.283780] random: crng init done
[    0.283920] optee: initialized driver
[    0.285196] NET: Registered PF_PACKET protocol family
[    0.285294] Key type dns_resolver registered
[    0.298980] Loading compiled-in X.509 certificates
[    0.382493] omap_i2c 2b200000.i2c: bus 0 rev0.12 at 400 kHz
[    0.404791] rtc-pcf8563 1-0051: registered as rtc0
[    0.405983] rtc-pcf8563 1-0051: setting system clock to 2026-12-23T04:58:55 UTC (1798001935)
[    0.407665] omap_i2c 20000000.i2c: bus 1 rev0.12 at 100 kHz
[    0.410050] omap_i2c 20010000.i2c: bus 2 rev0.12 at 100 kHz
[    0.412012] /panel: Fixed dependency cycle(s) with /bus@f0000/i2c@20020000/bridge@2c
[    0.412125] /bus@f0000/dsi@30500000: Fixed dependency cycle(s) with /bus@f0000/i2c@20020000/bridge@2c
[    0.412285] /bus@f0000/i2c@20020000/bridge@2c: Fixed dependency cycle(s) with /panel
[    0.412359] /bus@f0000/i2c@20020000/bridge@2c: Fixed dependency cycle(s) with /bus@f0000/dsi@30500000
[    0.412817] omap_i2c 20020000.i2c: bus 3 rev0.12 at 100 kHz
[    0.416348] 2b300000.serial: ttyS7 at MMIO 0x2b300000 (irq = 287, base_baud = 6000000) is a 8250
[    0.416801] serial serial0: tty port ttyS7 registered
[    0.420049] 2800000.serial: ttyS0 at MMIO 0x2800000 (irq = 288, base_baud = 3000000) is a 8250
[    0.420141] printk: legacy console [ttyS0] enabled
[    0.622608] 2810000.serial: ttyS1 at MMIO 0x2810000 (irq = 289, base_baud = 3000000) is a 8250
[    0.801504] 2840000.serial: ttyS4 at MMIO 0x2840000 (irq = 290, base_baud = 3000000) is a 8250
[    0.841272] am65-cpsw-nuss 8000000.ethernet: initializing am65 cpsw nuss version 0x6BA00103, cpsw version 0x6BA80103 Ports: 3 quirks:00000006
[    0.932920] am65-cpsw-nuss 8000000.ethernet: Use random MAC address
[    1.100554] davinci_mdio 8000f00.mdio: davinci mdio revision 17.7, bus freq 1000000
[    1.271641] davinci_mdio 8000f00.mdio: phy[4]: device 8000f00.mdio:04, driver Micrel KSZ8081 or KSZ8091
[    1.271658] davinci_mdio 8000f00.mdio: phy[7]: device 8000f00.mdio:07, driver Micrel KSZ8081 or KSZ8091
[    1.290741] am65-cpsw-nuss 8000000.ethernet: initialized cpsw ale version 1.5
[    1.290754] am65-cpsw-nuss 8000000.ethernet: ALE Table size 512, Policers 32
[    1.357597] am65-cpsw-nuss 8000000.ethernet: CPTS ver 0x4e8a010d, freq:200000000, add_val:4 pps:0
[    1.893724] am65-cpsw-nuss 8000000.ethernet: set new flow-id-base 96
[    1.907070] xhci-hcd xhci-hcd.4.auto: xHCI Host Controller
[    1.907105] xhci-hcd xhci-hcd.4.auto: new USB bus registered, assigned bus number 1
[    1.907254] xhci-hcd xhci-hcd.4.auto: USB3 root hub has no ports
[    1.907268] xhci-hcd xhci-hcd.4.auto: hcc params 0x0258fe6d hci version 0x110 quirks 0x0000808020000010
[    1.928568] xhci-hcd xhci-hcd.4.auto: irq 301, io mem 0x31000000
[    1.943133] hub 1-0:1.0: USB hub found
[    1.943177] hub 1-0:1.0: 1 port detected
[    1.954296] xhci-hcd xhci-hcd.5.auto: xHCI Host Controller
[    1.954329] xhci-hcd xhci-hcd.5.auto: new USB bus registered, assigned bus number 2
[    1.954485] xhci-hcd xhci-hcd.5.auto: USB3 root hub has no ports
[    1.954499] xhci-hcd xhci-hcd.5.auto: hcc params 0x0258fe6d hci version 0x110 quirks 0x0000808020000010
[    1.967602] xhci-hcd xhci-hcd.5.auto: irq 302, io mem[    3.177570] usb 2-1: new high-speed USB device number 2 using xhci-hcd
[    3.909484] usb 2-1: USB disconnect, device number 2
[    4.183568] usb 2-1: new high-speed USB device number 3 using xhci-hcd
[    4.306791] usb 2-1: config 1 has an invalid interface number: 8 but max is 7
[    4.306801] usb 2-1: config 1 has no interface number 6
[    4.306830] usb 2-1: config 1 interface 0 altsetting 0 endpoint 0x81 has an invalid bInterval 32, changing to 9
[    5.001262] rtc-ti-k3 2b1f0000.rtc: registered as rtc1
[    5.013340] clk: Disabling unused clocks
[    5.015711] mmc0: CQHCI version 5.10
[    5.027590] PM: genpd: Disabling unused power domains
[    5.034097] mmc2: CQHCI version 5.10
[    5.034541] mmc1: CQHCI version 5.10
[    5.065504] mmc0: SDHCI controller on fa10000.mmc [fa10000.mmc] using ADMA 64-bit
[    5.073072] mmc1: SDHCI controller on fa00000.mmc [fa00000.mmc] using ADMA 64-bit
[    5.137607] mmc0: Command Queue Engine enabled
[    5.137640] mmc0: new HS200 MMC card at address 0001
[    5.138423] mmcblk0: mmc0:0001 8GTF4R 7.28 GiB
[    5.155345]  mmcblk0: p1 p2 p3 p4 p5 p6 p7 p8
[    5.161283] mmcblk0boot0: mmc0:0001 8GTF4R 4.00 MiB
[    5.168440] mmcblk0boot1: mmc0:0001 8GTF4R 4.00 MiB
[    5.175396] mmcblk0rpmb: mmc0:0001 8GTF4R 512 KiB, chardev (238:0)
[    5.194400] mmc2: SDHCI controller on fa20000.mmc [fa20000.mmc] using ADMA 64-bit
[    5.197309] Freeing unused kernel memory: 1280K
[    5.197444] Run /init as init process
[    5.245124] mmc2: new UHS-I speed DDR50 SDIO card at address 0001
[    5.293364] device-mapper: verity: sha256 using "sha256-lib"
[    5.317994] erofs (device dm-0): mounted with root inode @ nid 37.
[    5.320877] som-init: slot A rootfs verified (/dev/mmcblk0p3)
[    5.481081] EXT4-fs (mmcblk0p8): mounted filesystem 00000000-0000-4000-8000-000000000001 r/w with ordered data mode. Quota mode: none.
[    5.576336] EXT4-fs (mmcblk0p7): mounted filesystem 00000000-0000-4000-8000-000000000002 r/w with ordered data mode. Quota mode: none.
[    5.658969] EXT4-fs (mmcblk0p6): mounted filesystem 00000000-0000-4000-8000-000000000003 r/w with ordered data mode. Quota mode: none.
[    6.014818] NET: Registered PF_INET6 protocol family
[    6.021161] Segment Routing with IPv6
[    6.021203] In-situ OAM (IOAM) with IPv6

Welcome to Debian GNU/Linux 13 (trixie)!

[  OK  ] Created slice system-serial\x2dget…slice - Slice /system/serial-getty.
[  OK  ] Created slice user.slice - User and Session Slice.
         Expecting device dev-ttyS0.device - /dev/ttyS0...
[  OK  ] Reached target paths.target - Path Units.
[  OK  ] Reached target remote-fs.target - Remote File Systems.
[  OK  ] Reached target slices.target - Slice Units.
[  OK  ] Reached target swap.target - Swaps.
[  OK  ] Listening on systemd-creds.socket - Credential Encryption/Decryption.
[  OK  ] Listening on systemd-initctl.socke…- initctl Compatibility Named Pipe.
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
[  OK  ] Mounted sys-kernel-debug.mount - Kernel Debug File System.
[  OK  ] Mounted run-lock.mount - Legacy Locks Directory /run/lock.
[  OK  ] Mounted tmp.mount - Temporary Directory /tmp.
[  OK  ] Finished kmod-static-nodes.service…Create List of Static Device Nodes.
         Starting systemd-tmpfiles-setup-de… Device Nodes in /dev gracefully...
[  OK  ] Finished systemd-remount-fs.servic…mount Root and Kernel File Systems.
[  OK  ] Finished systemd-modules-load.service - Load Kernel Modules.
         Starting systemd-random-seed.service - Load/Save OS Random Seed...
         Starting systemd-sysctl.service - Apply Kernel Variables...
[  OK  ] Finished systemd-udev-load-credent…- Load udev Rules from Credentials.
[    9.193994] systemd-journald[221]: Collecting audit messages is disabled.
[  OK  ] Finished systemd-tmpfiles-setup-de…ic Device Nodes in /dev gracefully.
         Starting systemd-tmpfiles-setup-de…eate Static Device Nodes in /dev...
[  OK  ] Finished systemd-random-seed.service - Load/Save OS Random Seed.
[  OK  ] Finished systemd-sysctl.service - Apply Kernel Variables.
[  OK  ] Started systemd-journald.service - Journal Service.
[  OK  ] Finished systemd-tmpfiles-setup-de…Create Static Device Nodes in /dev.
[  OK  ] Reached target local-fs-pre.target…Preparation for Local File Systems.
[  OK  ] Reached target local-fs.target - Local File Systems.
[  OK  ] Listening on systemd-sysext.socket… System Extension Image Management.
         Starting som-exitrd.service - Prep…t that unmounts the overlay root...
         Starting som-ota-config.service - …onfiguration for the boot medium...
         Starting systemd-journal-flush.ser…sh Journal to Persistent Storage...
         Starting systemd-udevd.service - R…ager for Device Events and Files...
[  OK  ] Finished som-exitrd.service - Prep…oot that unmounts the overlay root.
[   10.400968] systemd-journald[221]: Received client request to flush runtime journal.
[  OK  ] Finished systemd-journal-flush.ser…lush Journal to Persistent Storage.
         Starting systemd-tmpfiles-setup.se…ate System Files and Directories...
[  OK  ] Finished systemd-tmpfiles-setup.se…reate System Files and Directories.
[  OK  ] Finished som-ota-config.service - … configuration for the boot medium.
[  OK  ] Started systemd-udevd.service - Ru…anager for Device Events and Files.
[  OK  ] Finished systemd-udev-trigger.service - Coldplug All udev Devices.
[  OK  ] Reached target sysinit.target - System Initialization.
[  OK  ] Started fstrim.timer - Discard unused filesystem blocks once a week.
[  OK  ] Started logrotate.timer - Daily rotation of log files.
[  OK  ] Started systemd-tmpfiles-clean.tim…y Cleanup of Temporary Directories.
[  OK  ] Reached target timers.target - Timer Units.
[  OK  ] Listening on dbus.socket - D-Bus System Message Bus Socket.
         Starting docker.socket - Docker Socket for the API...
[  OK  ] Listening on sshd-unix-local.socke…temd-ssh-generator, AF_UNIX Local).
[  OK  ] Listening on systemd-hostnamed.socket - Hostname Service Socket.
[  OK  ] Listening on docker.socket - Docker Socket for the API.
[  OK  ] Reached target sockets.target - Socket Units.
[  OK  ] Reached target basic.target - Basic System.
         Starting chrony.service - chrony, an NTP client/server...
[  OK  ] Started cron.service - Regular background program processing daemon.
         Starting dbus.service - D-Bus System Message Bus...
         Starting polkit.service - Authorization Manager...
         Starting som-audit-boot.service - boot-time audit records...
         Starting systemd-logind.service - User Login Management...
         Starting systemd-user-sessions.service - Permit User Sessions...
[  OK  ] Finished systemd-user-sessions.service - Permit User Sessions.
[  OK  ] Started dbus.service - D-Bus System Message Bus.
         Starting NetworkManager.service - Network Manager...
         Starting wpa_supplicant.service - WPA supplicant...
[  OK  ] Started wpa_supplicant.service - WPA supplicant.
[  OK  ] Finished som-audit-boot.service - boot-time audit records.
[  OK  ] Started som-audit-access.service -… (logins, account locks, sudo, su).
[  OK  ] Started chrony.service - chrony, an NTP client/server.
[  OK  ] Started systemd-logind.service - User Login Management.
[  OK  ] Started polkit.service - Authorization Manager.
         Starting ModemManager.service - Modem Manager...
         Starting systemd-hostnamed.service - Hostname Service...
[   16.208499] am65-cpsw-nuss 8000000.ethernet end1: renamed from eth1
[   16.296700] am65-cpsw-nuss 8000000.ethernet end0: renamed from eth0
[  OK  ] Found device dev-ttyS0.device - /dev/ttyS0.
[  OK  ] Started serial-getty@ttyS0.service - Serial Getty on ttyS0.
[  OK  ] Reached target getty.target - Login Prompts.
[   17.882917] NET: Registered PF_QIPCRTR protocol family
[  OK  ] Started ModemManager.service - Modem Manager.

Debian GNU/Linux 13 core62l ttyS0

core62l login: [  OK  ] Started systemd-hostnamed.service - Hostname Service.
```

内核输出中的 `Fixed dependency cycle(s)` 行仅为提示信息，表示内核已解析显示设备之间的引用关系。

#### 分区布局 {#core62l-system-configuration-storage-and-boot--partition-layout}

eMMC 分为 A/B 系统槽位和共享数据分区：

| 分区 | 设备 | 大小 | 内容 |
| --- | --- | --- | --- |
| `loader` | `mmcblk0p1` | 15 MiB | `tiboot3.bin`、`tispl.bin`、`u-boot.img`，FAT |
| `boot_a` | `mmcblk0p2` | 32 MiB | A 槽签名内核 FIT |
| `rootfs_a` | `mmcblk0p3` | 384 MiB | A 槽只读 EROFS 根文件系统和 dm-verity 数据 |
| `boot_b` | `mmcblk0p4` | 32 MiB | B 槽签名内核 FIT |
| `rootfs_b` | `mmcblk0p5` | 384 MiB | B 槽只读 EROFS 根文件系统和 dm-verity 数据 |
| `audit` | `mmcblk0p6` | 32 MiB | 审计日志，挂载在 `/audit` |
| `persist` | `mmcblk0p7` | 32 MiB | 持久化系统数据，挂载在 `/persist` |
| `userdata` | `mmcblk0p8` | 剩余空间 | 系统可写层和用户数据，挂载在 `/userdata` |

全新安装后，A 槽为已确认的系统，B 槽在首次更新前保持为空。

初始出厂镜像仅包含 `loader` 分区。U-Boot 在首次启动时创建完整分区表，此时串口控制台显示 `startup: creating complete GPT on mmc0`。

在运行中的板卡上，使用 `lsblk -o NAME,SIZE,TYPE,FSTYPE,MOUNTPOINT` 即可查看此布局。8 GB eMMC 显示为 `mmcblk0`，共有八个分区（`mmcblk0p1` 到 `mmcblk0p8`）：

**在开发板上执行**

```bash
lsblk -o NAME,SIZE,TYPE,FSTYPE,MOUNTPOINT
```

**输出示例**

```text
NAME           SIZE TYPE FSTYPE MOUNTPOINT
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

`mmcblk0boot0` 和 `mmcblk0boot1` 是 eMMC 的两个小型启动分区。U-Boot 从这里读取板卡序列号和以太网地址。底板上的 4 MB SPI NOR 闪存显示为 `mtdblock0`。

#### 数据存放位置 {#core62l-system-configuration-storage-and-boot--where-data-is-kept}

| 挂载点 | 存储位置 | 存储内容 | 更新后的状态 |
| --- | --- | --- | --- |
| `/` | 只读槽位与 `/userdata` 叠加形成的文件系统 | 系统文件及你写入的所有内容 | 非活动槽位中的内容被替换，修改过的文件保留在可写层中。 |
| `/userdata` | `mmcblk0p8`，全新系统上总容量为 6.2G，可用空间为 5.9G | 用户数据和系统可写层 | 保留 |
| `/persist` | `mmcblk0p7`，32 MiB | 持久化系统数据 | 保留 |
| `/audit` | `mmcblk0p6`，32 MiB | 审计日志 | 保留 |

正在运行的系统使用受 dm-verity 保护的只读 EROFS 镜像。底层为只读，修改过的文件保存在 `/userdata` 上的可写层中。更新时只写入非活动槽位的分区。`/userdata`、`/persist` 和 `/audit` 在更新时保持不变，也不会随系统回滚。

使用 `df -h` 检查剩余空间：

**在开发板上执行**

```bash
df -h / /userdata /persist /audit
```

#### 从其他设备启动 {#core62l-system-configuration-storage-and-boot--boot-from-another-device}

正常情况下，板卡从 eMMC 启动。U-Boot 会检查 SD 卡上是否有安装程序，因此无需更改任何跳线，即可使用 SDFLASH 安装卡恢复或重新安装系统。如果 eMMC 为空，启动 ROM 会直接从卡上启动安装程序，同样无需跳线。

!!! warning "警告"

    使用通过验证的 SDFLASH 卡启动板卡会直接擦除 eMMC 用户区，且不会提示确认。请事先备份数据，并妥善存放安装卡，避免误插。


请按[在板卡上安装](#core62l-getting-started-install-os--install-on-the-board)中的说明制作安装卡并安装系统。安装过程中，串口控制台会显示：

```text
startup: boot medium eMMC (mmc0)
startup: checking SD for flasher.itb
startup: SDFLASH card; starting the flasher
```

保持供电，直到安装程序报告 `done:` 和 `written to the eMMC`，然后取出安装卡。板卡会自动从 eMMC 重启。

空卡槽或普通数据卡不会影响 eMMC 启动。如果安装程序签名未通过验证，U-Boot 会输出 `SDFLASH card not used` 并继续从 eMMC 启动。安装程序运行时报告的型号为 `InHand Core62L (core only)`，安装后的系统报告的型号为 `InHand Core62L on Core62L-EVM`。

##### 强制从 SD 卡启动 {#core62l-system-configuration-storage-and-boot--force-a-boot-from-the-sd-card}

仅在以下两种情况下使用跳线方式：eMMC 中运行的是其他固件，且其引导程序不检查 SD 卡，或者你已更换签名密钥。使用旧密钥签名的固件会拒绝使用新密钥签名的安装程序，并输出 `SDFLASH card not used`。如果 eMMC 为空，板卡会自动从安装卡启动，无需跳线。下述跳线位置适用于采用 2×20 针启动模式排针 J10、默认从 eMMC 启动的 Core62L-EVM V1.0。

**1.** 断开电源。从 J10 的引脚 1 和 2 所在的一端开始数，在第 15 对引脚（引脚 29–30）上装上跳线帽，将 BOOTMODE[9] 置为高电平。其他跳线帽保持原位。
**2.** 插入安装卡并上电。串口控制台显示：

```text
Trying to boot from MMC2
startup: boot medium SD card (mmc1)
startup: SDFLASH card; starting the flasher
```

**3.** 等待出现 `done:` 和 `written to the eMMC`。
**4.** 先断开电源，取下安装卡和跳线帽，再重新上电。
**5.** 检查是否显示 `startup: boot medium eMMC (mmc0)` 和新的固件版本号。

#### 故障排查 {#core62l-system-configuration-storage-and-boot--if-something-does-not-work}

| 现象 | 处理方法 |
| --- | --- |
| 串口控制台显示 `SDFLASH card not used` | 安装程序签名未通过验证，板卡继续从 eMMC 启动。请检查引导程序版本和卡中内容，然后重新写卡。如果已更换签名密钥，或 eMMC 中运行的是其他固件且其引导程序不检查 SD 卡，请按上述方法使用 J10 跳线安装。 |
| 板卡从卡上启动，但烧写程序未运行 | 查看串口控制台上的启动介质信息。如果已更换密钥，或 eMMC 中运行的是其他固件且其引导程序不检查 SD 卡，请按上述方法用跳线帽短接 J10 的引脚 29–30。 |
| B 槽显示 `boot status: bad`，见 `rauc status` | 全新安装后出现这种情况是正常的。B 槽在首次更新前保持为空。 |

### 系统设置 {#core62l-system-configuration-system-settings}

Core62L 系统采用带有可写层的只读镜像。设备运行期间可以修改主机名、时区、网络设置和自己的密码，这些修改在重启和更新后仍会保留。只有内核、设备树和安全策略固定在镜像中，修改后需要重新构建。

#### 主机名 {#core62l-system-configuration-system-settings--host-name}

查看当前主机名：

**在开发板上执行**

```bash
hostnamectl
```

设置新的主机名：

**在开发板上执行**

```bash
sudo hostnamectl set-hostname core62l-01
```

重新登录或运行 `hostnamectl`，确认新的主机名。重启后此设置仍会保留。

#### 时区 {#core62l-system-configuration-system-settings--time-zone}

板卡的出厂时区为 `Etc/UTC`。查看当前设置：

**在开发板上执行**

```bash
timedatectl
```

**输出示例**

```text
                Time zone: Etc/UTC (UTC, +0000)
```

`timedatectl` 的完整输出和 RTC 相关行见[使用 Core OS](#core62l-core-os-using-core-os)。

设置其他时区：

**在开发板上执行**

```bash
sudo timedatectl set-timezone Europe/Berlin
```

再次运行 `timedatectl` 并查看 `Time zone` 行，确认设置。请让 RTC 保持使用 UTC，`RTC in local TZ: no` 行显示了推荐设置。

#### 网络连接配置 {#core62l-system-configuration-system-settings--network-profiles}

第一个以太网口 `end0` 通过 DHCP 获取 IPv4 地址，第二个以太网口 `end1` 使用固定地址 `192.168.4.100/24`。

[网络](#core62l-core-os-network)一节介绍如何使用 `nmcli` 和 `ip` 检查连接以及如何修改连接配置。更改网络设置可能需要 sudo。接入受支持的蜂窝通信模块并插入 SIM 卡后，模块会自动拨号。“网络”一节还介绍了如何停止自动拨号以及设置 APN。

#### 其他设置 {#core62l-system-configuration-system-settings--other-settings}

- **个人密码**：运行 `passwd` 修改密码。密码长度至少为 12 个字符，且须包含小写字母、大写字母、数字和符号四类中的至少三类。
- **审计日志**：访问事件写入系统日志和日志文件，详见[用户与安全设置](#core62l-core-os-users-and-security)。
- **设备**：首个用户无需 sudo 即可读取日志，并使用串口、GPIO、I2C 和 SPI 设备。该用户未加入 `docker` 组。
- **系统服务**：在设备上使用 `systemctl` 启用和禁用服务，详见[作为服务运行](#core62l-application-development-build-applications--run-as-a-service)。

#### 需要重新生成镜像的设置 {#core62l-system-configuration-system-settings--settings-that-need-a-new-image}

在设备上修改的文件保存在可写层中，重启和更新后仍会保留，详见[存储与启动](#core62l-system-configuration-storage-and-boot)。以下内容固定在镜像中，只能使用 SDK 修改：

- 内核配置，位于 `hardware.config` 和 `runtime.config` 两个配置片段中。
- 设备树。
- 安全策略，包括 SSH 密码登录、密码规则和登录锁定。

使用 SDK 构建新镜像，再以签名更新包的形式安装。详见[系统更新](#core62l-system-configuration-system-updates)。

### 系统更新 {#core62l-system-configuration-system-updates}

Core62L 使用 RAUC 执行带签名的 A/B 更新。系统保持运行，更新包写入非活动槽位。重启后，新槽位成为活动槽位。如果启动失败，板卡会自动切回原槽位。

!!! note "说明"

    本发行版尚未在板卡上测试此流程。以下步骤依据 SDK 中的更新脚本编写。


#### 开始前的准备 {#core62l-system-configuration-system-updates--before-you-start}

**1.** 检查当前运行的版本：

**在开发板上执行**

```bash
cat /etc/som-release
```

**输出示例**

```text
SOM_PRODUCT=Core62L
SOM_VERSION=V1.0.0
SOM_BUILD_TIME=2026-12-23T03:25:49Z
SOM_LAYOUT=ab1
```

**2.** 获取 Core62L 更新包，文件名格式为 `Core62L-<version>.raucb`，例如 `Core62L-V1.0.1.raucb`。同时下载配套的 `SHA256SUMS` 文件，并用它校验更新包。
**3.** 将更新包复制到板卡：

```bash
scp Core62L-V1.0.1.raucb debian@BOARD_IP:/tmp/
```

**4.** 确保板卡在更新和随后的重启过程中供电稳定。

更新只写入非活动槽位，因此 `rauc install` 运行期间不会修改正在运行的系统。

!!! note "说明"

    本页展示的槽位状态来自运行 V1.0.0 的板卡，采集于首次更新之前。无论使用下面哪条命令，RAUC 都会检查每个更新包的签名、产品和版本。


#### 安装更新 {#core62l-system-configuration-system-updates--install-an-update}

**在开发板上执行**

```bash
sudo rauc install /tmp/Core62L-V1.0.1.raucb
sudo reboot
```

`rauc install` 将更新包写入非活动槽位并报告结果。新版本在重启后才会运行。

也可运行 `sudo somctl update /tmp/Core62L-V1.0.1.raucb`。该命令执行与 `rauc install` 相同的操作，还会将结果写入审计日志。

#### 检查当前运行的版本 {#core62l-system-configuration-system-updates--check-the-active-version}

重启后，检查槽位：

**在开发板上执行**

```bash
sudo rauc status
```

**输出示例**

```text
=== System Info ===
Compatible:  Core62L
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

全新安装后，板卡从 A 槽（`Booted from: rootfs.0 (A)`）运行。B 槽在首次更新前为空，因此显示 `boot status: bad`。更新后，`Booted from` 表示新槽位，其 `boot status` 必须为 `good`。

只有在首次启动初始化完成、挂载正常且 dm-verity 状态良好时，新槽位才会被确认。U-Boot 会记录新槽位的启动次数。如果连续三次启动都未获确认，就会返回原槽位。

`sudo somctl status` 会同时显示固件版本和 RAUC 状态：

**在开发板上执行**

```bash
sudo somctl status
```

#### 回滚 {#core62l-system-configuration-system-updates--rollback}

回滚会自动执行。如果新槽位连续三次尝试启动都未获确认，下次启动会返回原槽位。无需手动执行命令。

共享引导程序和用户数据不会回滚。更新时保留的数据见[数据存放位置](#core62l-system-configuration-storage-and-boot--where-data-is-kept)。

#### 更新被拒绝时的处理方法 {#core62l-system-configuration-system-updates--if-the-update-is-rejected}

`rauc install` 拒绝更新包时只会报告 `Pre-install handler error`。拒绝原因会写入状态输出。请先执行以下命令：

**在开发板上执行**

```bash
sudo somctl status
```

| 现象 | 处理方法 |
| --- | --- |
| 更新包版本低于当前运行版本 | 默认策略拒绝降级。请改用 SDFLASH 安装卡安装旧版本，详见[降级](#core62l-system-configuration-system-updates--downgrade)。 |
| 更新包适用于其他产品 | 请使用为 Core62L 构建的更新包。RAUC 会比对更新包中的产品信息与板卡信息。 |
| 更新包签名不受信任 | 更新包的签名密钥与板卡上的密钥不匹配。请使用由板卡信任的密钥签名的更新包。 |

#### 降级 {#core62l-system-configuration-system-updates--downgrade}

默认策略拒绝安装低于当前运行版本的固件。`rauc install` 和 `somctl update` 均执行此限制。

!!! warning "警告"

    如需安装旧版本，请用 SDFLASH 安装卡将其写入板卡。使用验证通过的安装卡启动板卡会擦除 eMMC 用户区。请先备份数据，详见[存储与启动](#core62l-system-configuration-storage-and-boot)。


降级策略是镜像中已签名的 `security.toml` 的一部分（`[ota]` 的取值为 `current`、`minimum` 或 `none`），需要使用 SDK 修改，无法在设备上直接修改。

仅当更新包的 `LOADER_VERSION` 更高时才会替换共享引导程序。

### 看门狗与 RTC {#core62l-system-configuration-watchdog-and-rtc}

Core62L 配有外部硬件看门狗和实时时钟，EVM 上设有实时时钟的备用电池座。本页介绍它们的工作原理、检查方法以及启动时时钟相关消息的含义。

#### 看门狗 {#core62l-system-configuration-watchdog-and-rtc--watchdog}

看门狗为外部 GPIO 看门狗。内核将超时时间设为 30 秒，启动固件每 7.5 秒喂狗一次。

可以通过[串口控制台](#core62l-low-level-development-serial-console)的启动消息确认看门狗是否正在运行。SPL 启动阶段和 U-Boot 都会输出：

```text
WDT:   Started watchdog with servicing every 7500ms (30s timeout)
```

“存储与启动”页的[完整启动日志](#core62l-system-configuration-storage-and-boot)中也有相同的输出。如果启动输出中缺少这行信息，请先联系技术支持，再决定是否在应用中依赖看门狗。

##### Linux 下的看门狗 {#core62l-system-configuration-watchdog-and-rtc--watchdog-in-linux}

内核启动后，由 systemd 负责喂狗，超时时间为 30 秒。此时你自己的程序无法同时打开 `/dev/watchdog0`，尝试打开时会返回 `Device or resource busy`。

!!! note "说明"

    要让看门狗也监控你的程序，请让 systemd 监管该程序。在单元文件中添加 `WatchdogSec=30`，放在 `[Service]` 段中。程序必须在规定时间内向 systemd 发送 `WATCHDOG=1`，例如使用 `sd_notify(0, "WATCHDOG=1")`。如果程序停止发送，systemd 会重启该服务，硬件看门狗仍会监控整个系统。


在 Core62L-EVM 上，可通过复位按钮旁标有 `DIS WTD` 的跳线排针 J9 禁用外部看门狗。保持开路时，看门狗处于启用状态。用跳线帽短接引脚 1 和 2 时，看门狗被禁用。

#### 实时时钟 {#core62l-system-configuration-watchdog-and-rtc--real-time-clock}

板卡上有两个时钟：

| 设备 | 时钟 |
| --- | --- |
| `rtc0` | 兼容 PCF8563 的实时时钟 |
| `rtc1` | SoC 实时时钟 |

Core62L-EVM 底板为实时时钟配有 CR1220 电池座。请装入一枚 CR1220 电池，以便板卡断电后时钟仍能运行。

使用 `timedatectl` 读取时间，其中 `RTC time` 行显示实时时钟：

**在开发板上执行**

```bash
timedatectl
```

**输出示例**

```text
                 RTC time: Wed 2026-12-23 02:24:17
                Time zone: Etc/UTC (UTC, +0000)
System clock synchronized: yes
```

`timedatectl` 的完整输出见[使用 Core OS](#core62l-core-os-using-core-os)。

无需手动设置实时时钟。系统时间同步后会用于更新实时时钟。请让 RTC 保持使用 UTC，如 `RTC in local TZ: no` 所示。

#### 时间同步 {#core62l-system-configuration-watchdog-and-rtc--time-synchronization}

板卡使用 NTP 通过网络同步时钟。板卡联网时，`timedatectl` 会显示 `System clock synchronized: yes` 和 `NTP service: active`。

详细查看同步状态：

**在开发板上执行**

```bash
chronyc tracking
date -u
```

#### 与时钟相关的启动消息 {#core62l-system-configuration-watchdog-and-rtc--boot-messages-about-the-clock}

| 现象 | 含义及处理方法 |
| --- | --- |
| `low voltage detected, date/time is not reliable until set` | 实时时钟曾经断电或从未设置过。请将板卡连接到网络并等待时间同步。如果每次断电重启后都出现此消息，请检查电池座中的 CR1220 电池。 |

## 应用部署 {#core62l-application-deployment}

本章介绍如何在 Core62L 上部署应用，包括运行以 Docker 容器形式打包的软件，以及查看哪些软件、模块和外设已在该核心板上经过测试。

### 阅读指引 {#core62l-application-deployment--about-these-pages}

如果以 Docker 镜像交付应用，请先阅读[容器](#core62l-application-deployment-containers)。要了解哪些项目已在开发板上验证、哪些尚未测试，请查看 [Core62L 兼容性清单](#core62l-application-deployment-works-with)。

- [容器](#core62l-application-deployment-containers)
- [合作伙伴应用](#core62l-application-deployment-partner-applications)
- [Core62L 兼容性清单](#core62l-application-deployment-works-with)

### 容器 {#core62l-application-deployment-containers}

Core62L 预装 Docker Engine 和 Docker Compose。可以在计算机上将应用打包成容器，再将镜像复制或拉取到开发板运行，无需在系统中额外安装软件。

![Core62L 终端中 docker --version 和 docker compose version 的输出](images/containers-on-core62l-615b.webp)

!!! note "说明"

    以下 Docker Engine 和 Docker Compose 版本已在运行 V1.0.0 固件的 Core62L-EVM 上使用 `docker --version` 和 `docker compose version` 核实。本页示例介绍 Docker 的通用用法。从镜像仓库拉取镜像需要访问互联网。


#### 预装组件 {#core62l-application-deployment-containers--what-is-included}

| 工具 | 开发板上的版本 |
|---|---|
| Docker Engine | 26.1.5+dfsg1 |
| Docker Compose | 2.26.1-4 |

Core62L 采用 Arm 64 位架构（`arm64`，也称为 `aarch64`）。请选择提供 `arm64` 版本的镜像。仅为 `amd64` 构建的镜像无法运行。

执行 Docker 命令需要 `sudo`。首个用户 `debian` 不属于 `docker` 组。

#### 运行第一个容器 {#core62l-application-deployment-containers--run-your-first-container}

运行 hello-world 测试镜像。首次使用时需要从 Docker Hub 拉取该镜像，因此开发板需要能访问互联网。

**在开发板上执行**

```bash
sudo docker run --rm hello-world
```

输出此消息说明 Docker 客户端、守护进程和镜像仓库连接均工作正常。使用 `--rm` 后，容器退出时会自动移除。

#### 使用 Compose {#core62l-application-deployment-containers--use-compose}

Compose 通过 `compose.yaml` 文件定义一个或多个服务，并使其保持运行。下面的示例使用 nginx 在端口 8080 提供静态页面。

**在开发板上执行**

```bash
mkdir -p ~/web/html && cd ~/web
printf '<h1>Served from Core62L</h1>\n' > html/index.html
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

`ports` 将容器的 80 端口映射到开发板的 8080 端口，`volumes` 使容器内部可以访问 `html` 目录。请在同一网络的另一台计算机上打开 `http://BOARD_IP:8080/`。

在 `compose.yaml` 所在目录下运行以下 Compose 命令。

**在开发板上执行**

```bash
sudo docker compose logs -f
sudo docker compose down
```

#### 数据存储位置 {#core62l-application-deployment-containers--where-data-is-stored}

根文件系统为只读，由 dm-verity 保护。可写区域是 `userdata` 分区，这是一个大小为 6.4G 的 ext4 分区，挂载在 `/userdata`（`mmcblk0p8`）。

Docker 将镜像、容器和卷保存在 `/userdata/docker` 中，重启和系统更新后都会保留。

重新创建容器时，直接写在容器内部的内容会丢失。请使用绑定挂载保存应用数据，例如挂载用户主目录下的文件夹。使用 `df -h /userdata` 查看剩余空间。

#### 从容器访问设备 {#core62l-application-deployment-containers--access-devices-from-a-container}

容器默认看不到开发板的设备文件。请使用 `--device` 将需要的设备传递给容器。

**在开发板上执行**

```bash
sudo docker run --rm -it --device /dev/ttyS1 debian:trixie-slim bash
```

在宿主机上，`debian` 用户无需 `sudo` 即可使用串口、GPIO、I2C 和 SPI 设备。在容器内，访问权限取决于镜像中配置的用户。如果容器未以 root 身份运行，请使用 `--group-add` 添加相应的用户组。

开发板上的其他字符设备也可使用同样的方法，例如 I2C、SPI 和 GPIO 设备文件。设备名称见 [GPIO 与外设](#core62l-application-development-gpio-and-peripherals)。请避免使用 `--privileged`，该选项会暴露所有设备并取消大部分隔离措施。

#### 开机自启动 {#core62l-application-deployment-containers--start-at-boot}

开发板上已有容器时，Docker 会随系统启动。将 `restart: unless-stopped` 写入 `compose.yaml` 后，只需执行 `docker compose up -d`，容器就会在每次重启后恢复运行，直到使用 `docker compose down` 将其停止。

#### 故障排查 {#core62l-application-deployment-containers--troubleshooting}

| 现象 | 处理方法 |
|---|---|
| 访问 Docker 套接字时出现 `permission denied` | 使用 `sudo` 运行命令。首个用户不属于 `docker` 组。 |
| `Cannot connect to the Docker daemon` | 使用 `sudo systemctl status docker --no-pager` 检查服务。 |
| `no matching manifest for linux/arm64` | 该镜像没有 Arm 64 位版本。请选择多架构镜像，或自行针对 `arm64` 构建镜像。 |
| 拉取镜像超时 | 开发板无法访问镜像仓库。检查互联网连接和 DNS。 |
| 无法访问已映射的端口 | 使用 `sudo docker compose ps` 查看端口映射，并使用 `ip -br -4 addr` 检查开发板地址。 |
| 可写区域已满 | 使用 `sudo docker system prune` 删除不再使用的镜像和容器。将大容量数据保存在 `/userdata` 下的绑定挂载目录中。 |
| 更改后开发板运行异常 | 使用 `systemctl --failed --no-pager` 检查是否有运行失败的服务。正常情况下会显示 `0 loaded units listed.`。 |

#### 相关页面 {#core62l-application-deployment-containers--related-pages}

- [GPIO 与外设](#core62l-application-development-gpio-and-peripherals) 列出 `--device` 所需的设备名称。

### 合作伙伴应用 {#core62l-application-deployment-partner-applications}

本页列出已在实物开发板上操作过的第三方应用。每项均提供版本、安装步骤、实际观察结果和所用开发板型号。

!!! note "测试条件"

    本页步骤在运行 V1.0.0 固件的 Core67-EVM 上执行。Core62L V1.0.1 固件安装了相同的 350 个 Debian 软件包，各软件包的版本也相同，包括 Docker 26.1.5，因此可使用相同的命令。尚未在 Core62L 实板上运行 Node-RED。由于内核和处理器不同，启动时间和内存占用预计会有差异。


#### Node-RED {#core62l-application-deployment-partner-applications--node-red}

Node-RED 是基于浏览器的编辑器，可用于连接设备、API 和在线服务。Node-RED 使用官方 `nodered/node-red` 镜像在 Docker 容器中运行。测试使用的 `latest` 镜像于 2026-12-26 下载。该镜像包含 Node-RED 5.0.12 和 Node.js 24.24.0，面向 arm64 架构构建，摘要为 `sha256:00fffe22270e5d7428240f1ba249dcb5ef7559e2744ffe0878d6d5eb94d032c8`。

执行 Docker 命令需要 `sudo`，原因见[容器](#core62l-application-deployment-containers)。开发板需要能访问 Docker Hub。如果下载超时，请按 Docker 文档的说明配置镜像加速器或代理。

##### 启动容器 {#core62l-application-deployment-partner-applications--start-the-container}

**1.** 创建用于保存流程的命名卷。
**2.** 启动容器，映射端口 1880，并将卷挂载到 `/data`。
**3.** 检查容器状态。

**在开发板上执行**

```bash
sudo docker volume create node_red_data
sudo docker run -d --name nodered --restart unless-stopped \
    -p 1880:1880 -v node_red_data:/data nodered/node-red
sudo docker ps
```

首次运行时会从 Docker Hub 下载镜像。`docker images` 显示镜像大小为 695 MB，镜像总共占用约 800 MB 存储空间。编辑器约 9 秒后就绪。`docker ps` 起初显示 `health: starting`，约 31 秒后显示 `healthy`（在 Core67-EVM 上实测）。

**输出示例**

```text
CONTAINER ID   IMAGE              COMMAND             CREATED          STATUS                    PORTS                                       NAMES
94c2ee6a1979   nodered/node-red   "./entrypoint.sh"   33 seconds ago   Up 31 seconds (healthy)   0.0.0.0:1880->1880/tcp, :::1880->1880/tcp   nodered
```

`--restart unless-stopped` 会在 Docker 服务重启时恢复容器运行。

##### 打开编辑器 {#core62l-application-deployment-partner-applications--open-the-editor}

在同一网络中的计算机上，用浏览器打开 `http://BOARD_IP:1880/`。请先使用以下命令查看开发板地址。

**在开发板上执行**

```bash
ip -br -4 address
```

首次访问时，系统会询问是否开启更新通知，并显示欢迎向导。两者均可关闭。

##### 部署第一个流程 {#core62l-application-deployment-partner-applications--deploy-a-first-flow}

创建一个包含两个 HTTP 端点的流程。第一个端点返回固定的问候语，第二个端点读取开发板温度。

**1.** 将一个 http in 节点拖到画布上，将请求方法设为 GET，URL 设为 `/hello`。
**2.** 添加一个 template 节点，内容设为 `Hello from Node-RED on this board`，并将 http in 节点连接到该节点。
**3.** 添加一个 http response 节点，并将 template 节点连接到该节点。
**4.** 将第二个 http in 节点拖到画布上，将请求方法设为 GET，URL 设为 `/temperature`。
**5.** 添加一个 read file 节点，将文件名设为 `/sys/class/thermal/thermal_zone0/temp`，输出设为 `a single utf8 string`。
**6.** 添加一个 function 节点，写入以下两行代码。

```js
msg.payload = { celsius: Number(msg.payload) / 1000 };
return msg;
```

**7.** 将第二个 http in 节点连接到 read file 节点，再将 read file 节点连接到 function 节点，最后将 function 节点连接到第二个 http response 节点。
**8.** 单击 Deploy（部署）。

![Core67-EVM 上运行的 Node-RED 编辑器，显示包含两个 HTTP 端点的流程](images/node-red-editor-1fa5.webp)

在计算机上调用这两个端点（以下结果在 Core67-EVM 上实测）。

```bash
curl http://BOARD_IP:1880/hello
curl http://BOARD_IP:1880/temperature
```

**输出示例**

```text
Hello from Node-RED on this board
{"celsius":50.158}
```

温度端点通过 `/sys/class/thermal/thermal_zone0/temp` 读取芯片内部传感器的数据。每次调用时，数值都会变化。

##### 保护编辑器 {#core62l-application-deployment-partner-applications--protect-the-editor}

!!! warning "编辑器默认无需登录"

    整个网络都可访问 1880 端口。在让开发板持续运行前，请配置登录验证，或限制该端口仅供本机访问。


**配置登录验证。** 以下步骤已在 Core67-EVM 上执行并验证。

**1.** 生成密码哈希值。

**在开发板上执行**

```bash
sudo docker exec -it nodered npx node-red admin hash-pw
```

输入密码。命令会输出一行以 `$2` 开头的哈希值。

**2.** 将设置文件从容器中复制出来。

**在开发板上执行**

```bash
sudo docker cp nodered:/data/settings.js settings.js
```

**3.** 编辑 `settings.js`。移除每行开头的 `//`，处理范围为 `adminAuth` 代码块。将 `password` 的值设为第 1 步生成的哈希值。

**4.** 将文件复制回容器并重启容器。

**在开发板上执行**

```bash
sudo docker cp settings.js nodered:/data/settings.js
sudo docker restart nodered
```

启用登录验证后，未登录时请求 `/flows` 会返回 `401`（在 Core67-EVM 上实测）。流程自身的 HTTP 端点（如 `/hello`）不受编辑器登录验证保护，仍可直接访问。

Node-RED 官方安全指南见[保护 Node-RED](https://nodered.org/docs/user-guide/runtime/securing-node-red)。

**限制端口仅供本机访问。** 在 `docker run` 命令中，将 `-p 1880:1880` 替换为 `-p 127.0.0.1:1880:1880`。这样可以拒绝来自网络的连接。要继续访问编辑器，请在计算机上建立 SSH 隧道。

```bash
ssh -N -L 18800:127.0.0.1:1880 debian@BOARD_IP
```

然后在浏览器中打开 `http://127.0.0.1:18800/`。

##### 更新或移除 {#core62l-application-deployment-partner-applications--update-or-remove}

按以下步骤更新 Node-RED。

**1.** 拉取新镜像。

**在开发板上执行**

```bash
sudo docker pull nodered/node-red
```

**2.** 移除容器。

**在开发板上执行**

```bash
sudo docker rm -f nodered
```

**3.** 运行 `docker run` 命令，与[启动容器](#core62l-application-deployment-partner-applications--start-the-container) 中的命令相同。流程保留在 `node_red_data` 卷中。

流程持久性已在 Core67-EVM 上测试。执行 `docker restart`、移除容器后使用同一个卷重新创建容器，以及重启 Docker 服务后，流程均得到保留，端点也能像之前一样响应。尚未测试整板断电重启后的恢复情况。

如需彻底移除 Node-RED，请执行以下命令。

**在开发板上执行**

```bash
sudo docker rm -f nodered
sudo docker volume rm node_red_data
```

!!! warning "删除卷会同时删除流程"

    `sudo docker volume rm node_red_data` 会将卷和其中的流程一并删除。


##### 资源占用 {#core62l-application-deployment-partner-applications--resource-use}

在 Core67-EVM 上实测，容器空闲时占用 64 MB 内存，CPU 使用率接近 0%。该板可用内存总量为 887 MB，容器运行时仍有 647 MB 空闲。Core62L 采用主频为 1.25 GHz 的单核 Cortex-A53，测试所用的 Core67 则配备四个主频为 1.4 GHz 的核心。以上资源占用数据尚未在 Core62L 上实测。

#### 相关页面 {#core62l-application-deployment-partner-applications--related-pages}

- [容器](#core62l-application-deployment-containers) 介绍执行 Docker 命令需要 `sudo` 的原因，以及开发板上的 Docker 配置。
- [Core62L 兼容性清单](#core62l-application-deployment-works-with) 列出 Node-RED 在 Core62L 上的当前验证状态。

### Core62L 兼容性清单 {#core62l-application-deployment-works-with}

本页列出 Core62L 已测试和尚未测试的项目。所有已检查项均来自一块运行 V1.0.0 固件的 Core62L-EVM 的测试结果。列入清单不代表通过合作伙伴认证或获得其他项目的官方支持。

#### 已在 Core62L 上检查 {#core62l-application-deployment-works-with--checked-on-core62l}

| 项目 | 检查内容 | 指南 |
|---|---|---|
| Docker Engine 26.1.5+dfsg1 | 仅在开发板上使用 `docker --version` 核实了版本。本次测试未运行容器。 | [容器](#core62l-application-deployment-containers) |
| Docker Compose 2.26.1-4 | 仅在开发板上使用 `docker compose version` 核实了版本。本次测试未运行容器。 | [容器](#core62l-application-deployment-containers) |
| RS-485 端口 1 和端口 4，J17 | 将 `/dev/ttyS1` 和 `/dev/ttyS4` 环回接线，波特率设为 115200。两个方向各发送 20 条消息，接收内容均与发送内容一致。 | [GPIO 与外设](#core62l-application-development-gpio-and-peripherals) |
| CAN `can0` 和 `can1`，J18 | 以 500 kbit/s 进行环回接线测试。两个方向收到的帧均与发送的帧一致，两个控制器均保持 ERROR-ACTIVE 状态。 | [GPIO 与外设](#core62l-application-development-gpio-and-peripherals) |
| 以太网 `end0` 和 `end1` | 两路链路均接通，`end0` 通过 DHCP 获取地址，`end1` 使用固定地址 192.168.4.100/24。 | [网络](#core62l-core-os-network) |

RS-485 和 CAN 的环回接线方法与测试命令见 [GPIO 与外设](#core62l-application-development-gpio-and-peripherals)。此次测试记录的结果如下。

- RS-485 在 `/dev/ttyS1` 和 `/dev/ttyS4` 之间双向各发送 20 条消息，接收内容均与发送内容一致。
- CAN 在 `can0` 和 `can1` 之间双向各发送一帧，收到的帧均与发送的帧一致。在 `bitrate 500000` 下，两个控制器均保持 ERROR-ACTIVE 状态。

#### 尚未验证 {#core62l-application-deployment-works-with--not-verified-yet}

以下项目在开发板上存在，但尚无相应测试记录。仅检测到接口无法证明其功能正常，检查范围见[硬件接口](#core62l-hardware-development-hardware-interfaces)。

| 项目 | 状态 |
|---|---|
| Wi-Fi 和蓝牙模块 | 评估板配有 `wlan0`，尚无连接测试记录。 |
| 蜂窝通信模块，Mini PCIe 插槽 | 通信模块显示为 `ttyUSB5`（`gsm`），在 `nmcli device status` 中可见，但报告 `unavailable`。未测试数据连接。 |
| USB 2.0 主机端口，J16 | 尚无设备测试记录。 |
| CAN FD | 控制器支持 CAN FD，但尚无 CAN FD 测试记录。仅测试了 500 kbit/s 的经典 CAN。 |
| LVDS 显示输出与触摸 | 即使未连接屏幕，LVDS 连接器也始终报告 `connected`，可在 `card0-LVDS-1` 中查看。此状态只表明显示驱动已加载，请直接查看屏幕是否有画面。未测试画面渲染和触摸。 |
| JP1 上的 MIPI DSI | 标准评估板上的 DSI 数据引脚未接通。串联电阻未装配，DSI 信号送至 J11 对应的 LVDS 桥接芯片。未测试。 |
| 第三方 RS-485 和 CAN 设备 | 仅进行了环回接线测试，未测试现场设备。 |
| 在容器中运行 Node-RED | 已在 Core67-EVM 上执行相关步骤，尚未在 Core62L 上执行。详见[合作伙伴应用](#core62l-application-deployment-partner-applications)。 |

## 应用开发 {#core62l-application-development}

为 Core62L 构建应用并在开发板上运行。编写使用核心板接口的代码，在计算机上为 Arm 64 位平台编译，将应用复制到开发板，并作为服务持续运行。

- [GPIO 与外设](#core62l-application-development-gpio-and-peripherals)
- [构建应用](#core62l-application-development-build-applications)

### GPIO 与外设 {#core62l-application-development-gpio-and-peripherals}

Core62L 上的应用通过标准 Linux 设备文件与硬件通信。本页列出设备名称，为 Core62L-EVM 底板上的每类接口提供一个最简示例，并说明哪些访问操作需要 `sudo`。连接器位置和完整引脚定义见[硬件接口](#core62l-hardware-development-hardware-interfaces)。

#### 查找设备名称 {#core62l-application-development-gpio-and-peripherals--find-device-names}

运行 V1.0.0 固件的 Core62L-EVM 上显示的设备名称如下。

| 功能 | 设备节点 | 评估板上的位置 |
|---|---|---|
| 调试控制台 | `ttyS0`（UART0） | J3，3 针排针 |
| RS-485 端口 1 | `/dev/ttyS1`（UART1） | J17 的 1A、1B 引脚 |
| RS-485 端口 4 | `/dev/ttyS4`（UART4） | J17 的 4A、4B 引脚 |
| CAN 0 | `can0`（MCAN0） | J18 的 CAN0_H、CAN0_L 引脚 |
| CAN 1 | `can1`（MCAN2） | J18 的 CAN2_H、CAN2_L 引脚 |
| I2C | `i2c-0` 至 `i2c-3` | 核心板总线，触摸控制器位于 `i2c-2`（I2C1） |
| GPIO | `gpiochip0` 至 `gpiochip4` | J6、J7、J8 和 J10 排针 |
| SPI 闪存 | SPI0 | 评估板上的 4 MB SPI NOR 闪存 |

核心板提供的接口多于评估板实际引出的接口。不同接口通过引脚复用共享引脚，因此无法同时使用所有接口。

#### GPIO {#core62l-application-development-gpio-and-peripherals--gpio}

使用 `gpiodetect` 列出 GPIO 控制器。V1.0.0 镜像中的五个控制器及各自的信号线数量见[硬件接口](#core62l-hardware-development-hardware-interfaces)。`gpiochip1` 对应处理器的 GPIO0 组（`600000.gpio`）。评估板排针与该组的映射关系如下。

| 排针 | 电平 | 引脚示例（gpiochip1 偏移量） |
|---|---|---|
| J6，8 针 | 1.8 V | 引脚 1 = 58，引脚 2 = 57 |
| J7，8 针 | 1.8 V | 引脚 1 = 4，引脚 2 = 3 |
| J8，8 针 | 3.3 V，引脚 7 为 1.8 V | 引脚 6 = 79，引脚 5 = 123 |
| J10，2 × 20 针 | 偶数引脚为 3.3 V | 引脚 2 = 22，引脚 4 = 21 |

使用 `gpioset` 无法读取其他进程已占用的信号线，工具会报告线路忙。要检查输出，请将两个引脚连接起来，从另一个引脚读取电平。在 J8 上，将引脚 6（`MCASP0_AXR3`，偏移量 79）连接到引脚 5（`MMC1_SDWP`，偏移量 123）。两者均为 3.3 V GPIO。

![J8 上的 GPIO 环回接线，将引脚 6 接到引脚 5](images/gpio-j8-loopback-17ad.webp)

在一个终端中保持引脚 6 的输出电平。

**在开发板上执行**

```bash
gpioset -c gpiochip1 79=1
```

在第二个终端中读取引脚 5。

**在开发板上执行**

```bash
gpioget --numeric -c gpiochip1 123
```

!!! note "说明"

    此版本尚未在实板上运行该 GPIO 示例。


!!! warning "警告"

    J6 和 J7 使用 1.8 V 逻辑电平，J8 的引脚 7 是 1.8 V 唤醒输入。请勿向这些引脚施加 3.3 V 或 5 V 电压。J6、J7、J8 和 J10 均无接地引脚，请从 J3 的引脚 3 接地。J10 与树莓派排针不兼容，也没有电源引脚。J10 的奇数引脚通过 1 kΩ 电阻设置启动模式。启动后，SDK 将编号 2 至 32 的偶数引脚设置为输入。


#### UART 与 RS-485 {#core62l-application-development-gpio-and-peripherals--uart-and-rs-485}

调试控制台为 `ttyS0`，串口参数为 115200 8N1。两路 RS-485 端口共用一个 5 位接线端子 J17。

| 引脚 | 端口 | Linux 设备 | 发送方向控制 |
|---|---|---|---|
| 1A、1B | 端口 1 | `/dev/ttyS1`（UART1） | 通过 UART1 的 RTS 信号和内核 RS-485 模式自动控制 |
| 4A、4B | 端口 4 | `/dev/ttyS4`（UART4） | 硬件自动切换 |

每个端口均有板载 120 Ω 终端电阻和 750 Ω 偏置电阻，因此请将开发板放在总线的一端。引脚 3 为公共地，端口未隔离。

要检查两个端口，请将端口 1 和端口 4 环回接线。将 1A 接到 4A，1B 接到 4B。GND 引脚保持悬空。

![J17 上的 RS-485 环回接线](images/rs-485-loopback-on-j17-40a0.webp)

配置两个端口，从一个端口发送，在另一个端口接收。

**在开发板上执行**

```bash
stty -F /dev/ttyS1 115200 raw -echo
stty -F /dev/ttyS4 115200 raw -echo
(timeout 2 cat /dev/ttyS4 &) ; sleep 0.5; echo "hello from port 1" > /dev/ttyS1
```

**输出示例**

```text
hello from port 1
```

文本会出现在运行 `cat` 的终端中。这说明发送方向自动控制工作正常。根据测试记录，两个方向各发送 20 条消息，接收内容均与发送内容一致。

#### CAN {#core62l-application-development-gpio-and-peripherals--can}

评估板引出了核心板的两个 CAN FD 控制器。两者启动时均处于 `DOWN` 状态。

**在开发板上执行**

```bash
ip -details link show type can
```

```text
4: can0: <NOARP,ECHO> mtu 16 qdisc noop state DOWN mode DEFAULT group default qlen 10
    can state STOPPED (berr-counter tx 0 rx 0) restart-ms 0
```

接线端子上标为 CAN2 的端口在 Linux 中对应 `can1`。每个端口在板上均采用 2 × 60.4 Ω 的分离式终端电阻，请将开发板放在总线的一端。引脚 3 为板上地，端口未隔离。

要检查两个端口，请在 J18 上环回接线。将 CAN0_H 接到 CAN2_H，CAN0_L 接到 CAN2_L。GND 引脚保持悬空。

![J18 上的 CAN 环回接线](images/can-loopback-on-j18-388a.webp)

以 500 kbit/s 启用两个端口，在每个方向各发送一帧，然后再次关闭两个端口。

**在开发板上执行**

```bash
sudo ip link set can0 up type can bitrate 500000
sudo ip link set can1 up type can bitrate 500000
timeout 2 candump -n 1 can1 & sleep 0.5; cansend can0 123#DEADBEEF; wait
timeout 2 candump -n 1 can0 & sleep 0.5; cansend can1 321#C0FFEE; wait
sudo ip link set can0 down; sudo ip link set can1 down
```

**输出示例**

```text
  can1  123   [4]  DE AD BE EF
  can0  321   [3]  C0 FF EE
```

收到的帧显示在 `candump` 命令下方。根据测试记录，两个控制器均保持 ERROR-ACTIVE 状态。环回测试仅使用了 500 kbit/s 的经典 CAN，未测试 CAN FD。

#### I2C 与 SPI {#core62l-application-development-gpio-and-peripherals--i2c-and-spi}

开发板提供四个 I2C 适配器，编号为 `i2c-0` 至 `i2c-3`。使用 `i2cdetect -l` 可列出开发板上的适配器，实测输出见[硬件接口](#core62l-hardware-development-hardware-interfaces)。Linux 总线编号与处理器的 I2C 编号相差一位，对应关系如下。

| Linux 总线 | 处理器 I2C 接口 | 设备 |
|---|---|---|
| `i2c-0` | I2C3 | 核心板的电源管理芯片。请勿向此总线写入数据。`debian` 用户无需 `sudo` 即具备写入权限。 |
| `i2c-1` | I2C0 | 实时时钟地址为 `0x51`，音频编解码器地址为 `0x1b` |
| `i2c-2` | I2C1 | 显示连接器 J11 和 JP1，触摸控制器地址为 `0x38` |
| `i2c-3` | I2C2 | LVDS 桥接芯片地址为 `0x2c` |

I2C1 连接到显示连接器 J11 和 JP1，两个连接器共用该总线，因此无法同时驱动显示屏。向总线写入数据前，请检查设备电压和地址。

SDK 设备树将 SPI0 分配给评估板上的 4 MB SPI NOR 闪存。

#### ADC {#core62l-application-development-gpio-and-peripherals--adc}

核心板提供 4 路 1.8 V 模拟输入通道。在 Core62L-EVM 上，四路通道均用于测量板载电压，未引出到外部连接器。可以从内核的 IIO 设备文件读取各通道的原始值。

#### 权限 {#core62l-application-development-gpio-and-peripherals--permissions}

首个用户 `debian` 无需 `sudo` 即可使用串口、GPIO、I2C 和 SPI 设备并读取日志。Docker 是例外。该用户未加入 `docker` 组，因此执行容器命令需要 `sudo`。更改网络设置（例如启用 CAN 端口）也需要 `sudo`。

#### 相关页面 {#core62l-application-development-gpio-and-peripherals--related-pages}

- [硬件接口](#core62l-hardware-development-hardware-interfaces) 列出连接器位置和完整引脚定义。
- [容器](#core62l-application-deployment-containers) 介绍如何将这些设备传递给容器。

### 构建应用 {#core62l-application-development-build-applications}

在计算机上为 Arm 64 位目标平台编译应用，将其复制到开发板，并作为服务持续运行。Python 程序也可直接在开发板上运行。

#### 在开发板上构建 {#core62l-application-development-build-applications--build-on-the-board}

开发板运行 Python 3.13.5，已预装 `venv` 模块和 pip。请在开发板的用户主目录中创建虚拟环境并安装软件包。

**在开发板上执行**

```bash
python3 -m venv ~/venv
~/venv/bin/pip install PACKAGE
```

用户主目录位于可写层，因此重启和固件更新后都会保留虚拟环境。

也可将应用保存在 `/userdata` 下。该路径下的新目录归 root 所有，请先使用以下命令创建目录。

**在开发板上执行**

```bash
sudo install -d -o debian -g debian /userdata/app
```

系统 Python 已安装 `python3-can`、`python3-libgpiod` 和 `python3-serial` 模块，无需安装额外的软件包即可通过 Python 使用 CAN、GPIO 和串口。

镜像未包含 C 或 C++ 编译器。请在计算机上使用 SDK 交叉编译器编译 C 程序。

#### 交叉编译 {#core62l-application-development-build-applications--cross-compile}

在计算机上安装交叉编译器并导出 `CROSS_COMPILE`，操作方法见[获取 SDK](#core62l-low-level-development-get-the-sdk)。然后使用该前缀编译。

```bash
${CROSS_COMPILE}gcc -O2 -o myapp myapp.c
```

#### 复制到开发板 {#core62l-application-development-build-applications--copy-to-the-board}

在[首次启动](#core62l-getting-started-first-boot) 时设置密码后，即可使用 SSH。在计算机上运行以下命令复制二进制文件。

```bash
scp myapp debian@BOARD_IP:~
```

用户主目录位于开发板的可写层，重启和固件更新后都会保留二进制文件。

#### 远程调试 {#core62l-application-development-build-applications--debug-remotely}

开发板已安装 `gdbserver`。请在开发板上启动该工具并指定要调试的程序。

**在开发板上执行**

```bash
gdbserver :2345 ./myapp
```

在计算机上使用交叉工具链的 gdb，通过 `target remote BOARD_IP:2345` 连接到开发板的地址和端口。

#### 作为服务运行 {#core62l-application-development-build-applications--run-as-a-service}

开发板使用 systemd。要让程序在后台持续运行并在开机时重新启动，请在 `/etc/systemd/system/` 中创建单元文件，然后启用并启动该服务。

**在开发板上执行**

```bash
sudo tee /etc/systemd/system/myapp.service > /dev/null <<'EOF'
[Unit]
Description=My application

[Service]
ExecStart=/home/debian/myapp
User=debian
Restart=on-failure

[Install]
WantedBy=multi-user.target
EOF
sudo systemctl enable --now myapp.service
```

`ExecStart` 指定要执行的命令，`User=debian` 让命令以首个用户的身份运行，`Restart=on-failure` 使 systemd 在程序退出后重新启动程序。该单元通过 `WantedBy=multi-user.target` 随系统启动。使用以下命令检查结果。

**在开发板上执行**

```bash
systemctl status myapp.service --no-pager
```

`systemctl --failed --no-pager` 列出所有在系统启动时运行失败的单元。

!!! note "说明"

    在开发板上修改过的文件（包括用户主目录中的文件）会在更新后保留在可写层中，并遮盖新版同名系统文件。请将自己的文件保存在可写层，避免覆盖系统文件。详见[存储与启动](#core62l-system-configuration-storage-and-boot)。


#### 相关页面 {#core62l-application-development-build-applications--related-pages}

- [容器](#core62l-application-deployment-containers) 介绍如何改用容器运行应用。
- [GPIO 与外设](#core62l-application-development-gpio-and-peripherals) 列出应用使用的设备名称。
- [获取 SDK](#core62l-low-level-development-get-the-sdk) 介绍如何克隆 SDK 仓库并安装工具链。

## 硬件开发 {#core62l-hardware-development}

本节介绍如何基于 Core62L 核心板和 Core62L-EVM 底板进行硬件设计，涵盖接口与引脚定义、供电与温度、尺寸、原理图和硬件版本。

请先阅读[概述与规格](#core62l-hardware-development-overview)，了解核心板的主要器件和评估套件。

- [概述与规格](#core62l-hardware-development-overview)
- [硬件接口](#core62l-hardware-development-hardware-interfaces)
- [供电与散热](#core62l-hardware-development-power-and-thermal)
- [机械结构](#core62l-hardware-development-mechanical)
- [原理图](#core62l-hardware-development-schematics)
- [硬件版本](#core62l-hardware-development-hardware-revisions)

### 概述与规格 {#core62l-hardware-development-overview}

Core62L 是一款基于 TI AM62L31 SoC 的低功耗、高性价比核心板。它采用单个 Arm Cortex-A53 内核，运行 Debian 13，适用于人机界面（HMI）、工业控制和边缘网关设计。

![Core62L 核心板元器件面](images/core62l-top-2300.webp)

#### 主要器件 {#core62l-hardware-development-overview--main-components}

| 器件或项目 | 型号或参数 |
|---|---|
| SoC | TI AM62L31，单核 Arm Cortex-A53，1.25 GHz，BGA 封装 |
| 内存 | 1 GB DDR4，可升级 |
| 存储 | 8 GB eMMC 5.1，可升级 |
| 电源管理 | TPS6521402 电源架构 |
| 核心板电源输入 | 3.3 V / 1 A |
| 板对板连接器 | 2 个 HRS DF40C-100DP-0.4V，间距 0.4 mm，2 × 100 针，共 200 针 |
| 安全启动 | 硬件和软件均支持安全启动。公开镜像使用 TI 公开的开发密钥 `custMpk` 签名，仅供评估使用。产品出货前，请使用自己的密钥构建镜像。支持此功能并不意味着设备已经锁定。 |

核心板提供 1 路带 4 条数据通道的 MIPI DSI 显示输出。底板上的桥接芯片可用于连接 LVDS 显示屏。核心板和评估板的完整规格表见本页末尾。

#### 评估套件 {#core62l-hardware-development-overview--evaluation-kit}

Core62L-EVK 套件中的 Core62L 核心板已安装在 Core62L-EVM 评估板上。EVM 通过标准连接器引出核心板的各个接口，无需先设计底板即可评估核心板。

| 套件组成 | 功能和接口 |
|---|---|
| Core62L 核心板 | 本文档介绍的核心板 |
| Core62L-EVM 评估板 | 12 V 直流输入、双以太网接口、调试 UART、2 路 RS-485、2 路 CAN FD、带触控的 LVDS 显示接口、耳麦插孔、USB 主机接口、microSD 卡槽、Wi-Fi 和蓝牙，以及用于 4G 模块的 Mini PCIe 插槽 |

![Core62L-EVM 评估板](images/core62l-evm-9571.webp)

EVM 的连接器位置、引脚表和检查命令见[硬件接口](#core62l-hardware-development-hardware-interfaces)。

#### 延伸阅读 {#core62l-hardware-development-overview--where-to-go-next}

- [硬件接口](#core62l-hardware-development-hardware-interfaces)介绍连接器位置、引脚表、电平和检查命令。
- [供电与散热](#core62l-hardware-development-power-and-thermal)介绍供电要求和温度传感器。
- [机械结构](#core62l-hardware-development-mechanical)介绍尺寸、安装孔和连接器。
- [硬件版本](#core62l-hardware-development-hardware-revisions)列出已发布的文档版本。当前 SDK 版本为 V1.0.1。
- [资源下载](#core62l-resource-download)提供规格书、引脚定义文档和固件文件。

#### 规格 {#core62l-hardware-development-overview--specifications}

| 规格项 | 参数 |
| --- | --- |
| 处理器 | TI AM62L，单核 Arm Cortex-A53，1.25 GHz |
| 内存 | 1 GB DDR4 |
| 存储 | 8 GB eMMC 5.1 |
| 操作系统 | Debian 13，Linux 6.18 |
| 接口 | 3 路 CAN FD、2 路以太网、8 路 UART、2 路 USB 2.0、4 路 I2C、4 路 SPI、1 路 MIPI DSI |
| 尺寸 | 45 mm × 40 mm |
| 供电 | 3.3 V 直流 |
| 工作温度 | -25 至 85 °C |
| 应用场景 | 人机界面（HMI）、工业控制、边缘网关 |
| 连接器 | 2 个 100 针 DF40 板对板连接器，间距 0.4 mm |
| 以太网 | 2 路 RGMII/RMII |
| USB | 2 路 USB 2.0 |
| UART | 8 路 UART |
| CAN | 3 路 CAN FD |
| I2C | 4 路 I2C |
| SPI | 4 路 SPI |
| ADC | 4 路模拟输入，1.8 V |
| GPIO | 20 路或更多 |
| 显示 | 1 路 MIPI DSI，4 条数据通道 |
| 音频 | 3 路 McASP |
| SD 和 SDIO | 2 路 MMC，支持 SD 3.0 和 SDIO 3.0 |
| PWM | 3 路 ePWM |
| 捕获和编码器输入 | 3 路 eCAP、3 路 eQEP |
| 引脚复用 | 接口共用引脚，无法全部同时使用 |
| 连接器型号 | HRS DF40C-100DP-0.4V |
| 底板连接器 | 2 个 HRS DF40HC(3.0)-100DS-0.4V，对接高度 3 mm |
| 安装孔 | 4 个，孔径 2.5 mm，间距 40 mm × 35 mm |
| 板厚 | 1.6 mm |

#### 软件 {#core62l-hardware-development-overview--software}

| 项目 | 参数 |
| --- | --- |
| SDK 版本 | V1.0.1 |
| SDK 仓库 | https://github.com/inhandnet/Core62L |
| Linux 内核 | 6.18.38，TI Linux RT |
| 引导程序 | U-Boot 2026.01 |
| 可信固件 | TF-A 2.14、OP-TEE 4.10 |
| 根文件系统 | Debian 13（arm64），只读根文件系统叠加可写层 |
| 系统更新 | 使用 RAUC 进行带签名的 A/B 更新 |
| 容器支持 | Docker |
| 系统完整性 | 签名启动镜像和 dm-verity |
| 镜像安装 | 使用 SD 卡安装程序将镜像写入 eMMC |
| 构建主机 | Ubuntu 24.04 LTS（x86&#95;64） |

#### 评估板 {#core62l-hardware-development-overview--evaluation-board}

| 项目 | 参数 |
| --- | --- |
| 评估板 | Core62L-EVM |
| 套件 | Core62L-EVK |
| 套件内容 | Core62L 核心板和 Core62L-EVM 评估板 |
| 电源输入 | 12 V 直流，直流电源插座（J5） |
| 以太网 | 2 路 10/100 Mbps，RJ45（J15） |
| 无线通信 | Wi-Fi 和蓝牙模块、用于 4G 模块的 Mini PCIe 插槽 |
| USB | 1 个 USB 2.0 Type-A 主机接口（J16） |
| 串口 | 1 路 3.3 V 调试 UART（J3）、2 路 RS-485（J17） |
| CAN | 2 路 CAN FD，接线端子（J18） |
| 显示 | LVDS，40 针 FPC（J11），1024 × 600，I2C 触控 |
| 音频 | 3.5 mm 耳麦插孔（J12）、TLV320AIC3106 编解码器 |
| 存储 | microSD 卡槽、4 MB SPI NOR 闪存 |
| 扩展 | 40 针启动模式排针（J10）、5 组 8 针排针 |
| 实时时钟 | 兼容 PCF8563，配有 CR1220 电池座 |

### 硬件接口 {#core62l-hardware-development-hardware-interfaces}

本页介绍如何连接和检查 Core62L-EVM 底板及 Core62L 核心板的各个接口。请先在接口位置图中找到连接器，核对信号电平后再接线，然后执行检查命令。

![Core62L-EVM 接口位置图](images/core62l-evm-interfaces-e7d3.webp)

!!! warning "接线前请断电"

    核心板的 J1 和 J2 上同时有 1.8 V 和 3.3 V 信号。请勿用 3.3 V 驱动 1.8 V 引脚，也不要在任何信号引脚上施加 5 V 电压。EVM 的 J6、J7 以及 J8 的引脚 7 使用 1.8 V 逻辑电平。两端电压不同时，请使用电平转换器。


#### 接口位置图 {#core62l-hardware-development-hardware-interfaces--connector-map}

| 位号 | 接口 | 连接器 |
|---|---|---|
| J5 | 12 V 直流电源输入 | 直流电源插座 |
| J4 | 12 V 备用电源输入 | 2 位接线端子焊盘，间距 3.81 mm |
| J15 | 2 路 10/100 Mbps 以太网 | 双 RJ45 |
| J16 | USB 2.0 主机 | USB Type-A |
| J3 | 调试 UART（UART0） | 1 × 3 排针，间距 2.54 mm |
| J17 | 2 路 RS-485 | 5 位接线端子，间距 3.5 mm |
| J18 | 2 路 CAN | 5 位接线端子，间距 3.5 mm |
| J12 | CTIA 标准耳麦 | 3.5 mm 插孔 |
| J11 | LVDS 显示与触控 | 40 针 FPC，间距 0.5 mm |
| JP1 | MIPI DSI 显示屏 | 22 针 FPC，间距 0.5 mm，立式 |
| U33 / U35 | 蜂窝通信模块（Mini PCIe）/ SIM 卡 | Mini PCIe 插槽 / 按压弹出式 Micro SIM 卡槽 |
| U7 | microSD 卡 | 卡槽 |
| J10 | 启动模式与 GPIO 排针 | 2 × 20 排针，间距 2.54 mm |
| J6、J7 | 1.8 V GPIO 排针 | 1 × 8 排针，间距 2.54 mm |
| J8 | 3.3 V GPIO 与控制排针 | 1 × 8 排针，间距 2.54 mm |
| J19、J20 | 带缓冲器的 8 位端口 | 1 × 8 排针，间距 2.54 mm |
| J9 | 看门狗禁用跳线 | 1 × 2 排针，间距 2.54 mm |
| SW1 / SW2 | 冷复位 / 热复位按钮 | 轻触按钮 |
| BT1 | RTC 备用电池，CR1220 | 电池座 |
| J21、J22、CON1 | Wi-Fi 和蜂窝天线 | 射频连接器 |
| D12 | 上方绿色状态指示灯，下方红色电源指示灯 | LED |
| D22、D23 | 两路 3.3 V 电源的指示灯 | LED |

板卡通电时，D12 下方的红灯亮起，上方的绿灯是状态指示灯。如果板卡看起来没有反应，请先检查这两颗指示灯。

下文 V1.0.0 的命令和输出均来自一块运行 V1.0.0 镜像的 Core62L-EVM。

#### Core62L 核心板 {#core62l-hardware-development-hardware-interfaces--the-core62l-module}

核心板通过 J1 和 J2 两个 HRS DF40 板对板连接器与底板相连，每个连接器有 100 个引脚。[引脚定义文档](#core62l-resource-download)列出了所有引脚及其电平、复用功能和启动模式。

设计底板时请注意以下几点。

- 核心板通过 VCC_3V3_MAIN 接入 3.3 V 电源，对应 J2 的引脚 1、3、5、7 和 9。请参阅[供电与散热](#core62l-hardware-development-power-and-thermal)。
- 启动模式引脚为 J2.34 至 J2.48 和 J2.52 至 J2.66 范围内的偶数引脚。SoC 在复位时读取这些引脚。按核心板上拉、下拉电阻的默认配置，核心板优先从 eMMC 启动，SD 卡作为备用启动介质。
- 保留引脚 J2.63、J2.69 和 J2.73 必须悬空，NC 引脚也必须悬空。
- 核心板上的 I2C0、I2C1 和 I2C2 已配有 4.7 kΩ 上拉电阻，I2C2 还通过 22 pF 电容接地。在底板上增加上拉电阻前，请考虑这些器件的影响。
- VDD_MMC1_SD（J1.88）是 SD 卡接口的电源输入端。VDDSHV_SD_IO（J1.86）是为 MMC1 上拉电阻供电的输出端，请勿向该引脚供电。
- USB VBUS 检测引脚 J1.76 和 J1.80 不得直接接入 5 V。请参考 Core62L-EVM 原理图中的 USB0 电路，使用电阻分压器。
- VCC_3V3_SYS_EN（J1.77）是核心板的输出信号。在 EVM 上，该信号用于开启底板电路的 3.3 V 电源。

#### 调试控制台 {#core62l-hardware-development-hardware-interfaces--debug-console}

J3 为 1 × 3 排针，引出 3.3 V 调试 UART 信号。控制台设备为 `ttyS0`，波特率为 115200，8 个数据位，无校验，1 个停止位。请使用 3.3 V USB-UART 适配器，切勿使用 RS-232 适配器，也不要连接适配器的电源引脚。

| J3 引脚 | 板上标识 | 信号 | 电平 |
|---|---|---|---|
| 1 | RX | UART0_RX_3V3 | 3.3 V |
| 2 | TX | UART0_TX_3V3 | 3.3 V |
| 3 | GND | GND | — |

适配器接线表、Windows 和 Linux 的终端操作步骤及首次登录示例见[串口控制台](#core62l-low-level-development-serial-console)。

#### 以太网 {#core62l-hardware-development-hardware-interfaces--ethernet}

J15 提供两个 10/100 Mbps RJ45 网口。靠近 CAN 接线端子 J18 的网口为 `end0`，默认通过 DHCP 获取地址。第二个网口为 `end1`，固定地址为 `192.168.4.100/24`，未设置默认路由。

检查地址。

**在开发板上执行**

```bash
ip -br address
```

在已联网的板卡上，`end0` 会显示 DHCP 分配的地址，`end1` 会显示固定地址。包含 `can0`、`can1` 和 `wlan0` 的完整输出及网络配置步骤见[网络](#core62l-core-os-network)。

#### RS-485 {#core62l-hardware-development-hardware-interfaces--rs-485}

J17 是 5 位接线端子，提供 2 路 RS-485。板上两路均配有 120 Ω 终端电阻和 750 Ω 偏置电阻，因此请将板卡接在总线一端。两个端口均未隔离，引脚 3 为板卡地。

| 引脚 | 板上标识 | 信号 | Linux 设备 |
|---|---|---|---|
| 1 | 1A | 端口 1，A 线 | `/dev/ttyS1`（UART1） |
| 2 | 1B | 端口 1，B 线 | `/dev/ttyS1`（UART1） |
| 3 | G | 公共地 | — |
| 4 | 4A | 端口 4，A 线 | `/dev/ttyS4`（UART4） |
| 5 | 4B | 端口 4，B 线 | `/dev/ttyS4`（UART4） |

![RS-485 接线图，J17 引脚 1 的 1A 接设备 A 端，引脚 2 的 1B 接设备 B 端，引脚 3 的 G 接设备地](images/rs-485-wiring-on-j17-2ac1.webp)

收发方向自动切换。端口 1 使用内核的 RS-485 模式和 UART1 的 RTS 信号控制方向，端口 4 通过硬件切换方向。在 V1.0.0 上，串口设备列表中包括 `ttyS1` 和 `ttyS4`。

**在开发板上执行**

```bash
ls /dev | grep -E '^tty[A-Z]'
```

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
ttyS8
ttyS9
ttyUSB0
ttyUSB1
ttyUSB2
ttyUSB3
ttyUSB4
ttyUSB5
```

只有 `ttyS0`（调试控制台）、`ttyS1` 和 `ttyS4` 已引出到连接器。`ttyS7` 预留给蓝牙模块。其余 `ttyS` 设备由内核创建，但没有对外连接。

#### CAN {#core62l-hardware-development-hardware-interfaces--can}

J18 是 5 位接线端子，提供 2 路 CAN FD。板上每路均采用 2 × 60.4 Ω 的分裂式终端电阻，因此请将板卡接在总线一端。两个端口均未隔离，引脚 3 为板卡地。标有 CAN2 的端口在 Linux 中对应 `can1`。

| 引脚 | 板上标识 | 信号 | Linux 设备 |
|---|---|---|---|
| 1 | CAN0_H | MCAN0 高线 | `can0` |
| 2 | CAN0_L | MCAN0 低线 | `can0` |
| 3 | G | 公共地 | — |
| 4 | CAN2_H | MCAN2 高线 | `can1` |
| 5 | CAN2_L | MCAN2 低线 | `can1` |

![CAN 接线图，J18 引脚 1 的 CAN0_H 接设备 CAN H，引脚 2 的 CAN0_L 接设备 CAN L，引脚 3 的 G 接设备地](images/can-wiring-on-j18-f2d0.webp)

检查系统能否识别两个控制器。

**在开发板上执行**

```bash
ip -details link show type can
```

```text
4: can0: <NOARP,ECHO> mtu 16 qdisc noop state DOWN mode DEFAULT group default qlen 10
    link/can  promiscuity 0 allmulti 0 minmtu 16 maxmtu 16
    can state STOPPED (berr-counter tx 0 rx 0) restart-ms 0
	  m_can: tseg1 2..256 tseg2 2..128 sjw 1..128 brp 1..512 brp_inc 1
	  m_can: dtseg1 1..32 dtseg2 1..16 dsjw 1..16 dbrp 1..32 dbrp_inc 1
	  clock 80000000 numtxqueues 1 numrxqueues 1 gso_max_size 65536 gso_max_segs 65535 gro_max_size 65536 gro_ipv4_max_size 65536 parentbus platform parentdev 20701000.can
5: can1: <NOARP,ECHO> mtu 16 qdisc noop state DOWN mode DEFAULT group default qlen 10
    link/can  promiscuity 0 allmulti 0 minmtu 16 maxmtu 16
    can state STOPPED (berr-counter tx 0 rx 0) restart-ms 0
	  m_can: tseg1 2..256 tseg2 2..128 sjw 1..128 brp 1..512 brp_inc 1
	  m_can: dtseg1 1..32 dtseg2 1..16 dsjw 1..16 dbrp 1..32 dbrp_inc 1
	  clock 80000000 numtxqueues 1 numrxqueues 1 gso_max_size 65536 gso_max_segs 65535 gro_max_size 65536 gro_ipv4_max_size 65536 parentbus platform parentdev 20721000.can
```

#### USB 主机和蜂窝通信模块 {#core62l-hardware-development-hardware-interfaces--usb-host-and-cellular-modem}

J16 是一个 USB 2.0 Type-A 主机接口。请用 `lsblk` 检查系统是否检测到 U 盘，镜像中不含 `lsusb`。

**在开发板上执行**

```bash
lsblk
```

Mini PCIe 插槽 U33 引出蜂窝通信模块的 USB 2.0 和 SIM 信号，未连接 PCI Express 通道。SIM 卡插入按压弹出式 micro SIM 卡槽 U35。

!!! warning "Mini PCIe 插槽的工作电压约为 3.8 V"

    U33 的供电电压约为 3.8 V，高于标准的 3.3 V。请仅使用能接受约 3.8 V 供电的通信模块。接入要求 3.3 V 供电的卡可能会损坏该卡。


#### 存储 {#core62l-hardware-development-hardware-interfaces--storage}

U7 是 microSD 卡槽。板上另有一颗 4 MB SPI NOR 闪存，在 Linux 中显示为 `mtdblock0`。eMMC 的设备名为 `mmcblk0`。分区布局和挂载点见[存储与启动](#core62l-system-configuration-storage-and-boot)。

eMMC 为空时，启动 ROM 会自动从安装卡启动，无需跳线。只有当 eMMC 中装有其他引导程序时，才需要用跳线帽短接 J10 的引脚 29 和 30（标有 B9），强制从 SD 卡启动。请参阅[强制从 SD 卡启动](#core62l-getting-started-install-os--force-a-boot-from-the-sd-card)。

!!! warning "启动跳线仅供安装卡使用"

    没有可直接从存储卡运行的系统。卡上的镜像是安装程序，插着这张卡启动板卡会直接擦除 eMMC 用户区，不会提示确认。


#### GPIO 排针 {#core62l-hardware-development-hardware-interfaces--gpio-headers}

J6 和 J7 使用 1.8 V 逻辑电平。J8 除引脚 7 为 1.8 V 外，其他引脚使用 3.3 V 逻辑电平。这些排针没有接地引脚，请从 J3 的引脚 3 接地。下表的信号名表示处理器的默认功能，实际使用的功能可能不同。启动时，SDK 将 GPIO 引脚设置为输入。如何通过软件控制 GPIO 线，请参阅 [GPIO 与外设](#core62l-application-development-gpio-and-peripherals)。

##### J6，1.8 V GPIO 排针 {#core62l-hardware-development-hardware-interfaces--j6-18-v-gpio-header}

| 引脚 | 信号 | 电平 | GPIO 控制器 / 偏移量 |
|---|---|---|---|
| 1 | CPSW_RGMII1_TD3 | 1.8 V | gpiochip1 / 58 |
| 2 | CPSW_RGMII1_TD2 | 1.8 V | gpiochip1 / 57 |
| 3 | CPSW_RGMII1_RD3 | 1.8 V | gpiochip1 / 64 |
| 4 | CPSW_RGMII1_RD2 | 1.8 V | gpiochip1 / 63 |
| 5 | CPSW_RGMII2_TD3 | 1.8 V | gpiochip1 / 72 |
| 6 | CPSW_RGMII2_TD2 | 1.8 V | gpiochip1 / 71 |
| 7 | CPSW_RGMII2_RD3 | 1.8 V | gpiochip1 / 78 |
| 8 | CPSW_RGMII2_RD2 | 1.8 V | gpiochip1 / 77 |

##### J7，1.8 V GPIO 排针 {#core62l-hardware-development-hardware-interfaces--j7-18-v-gpio-header}

| 引脚 | 信号 | 电平 | GPIO 控制器 / 偏移量 |
|---|---|---|---|
| 1 | OSPI0_DQ1 | 1.8 V | gpiochip1 / 4 |
| 2 | OSPI0_DQ0 | 1.8 V | gpiochip1 / 3 |
| 3 | OSPI0_CLK | 1.8 V | gpiochip1 / 0 |
| 4 | OSPI0_CSN0 | 1.8 V | gpiochip1 / 11 |
| 5 | NC | — | — |
| 6 至 8 | 请勿连接 | — | 保留 |

##### J8，3.3 V GPIO 与控制排针 {#core62l-hardware-development-hardware-interfaces--j8-33-v-gpio-and-control-header}

| 引脚 | 信号 | 电平 | GPIO 控制器 / 偏移量 | 说明 |
|---|---|---|---|---|
| 1 | GPMC0_CSN1 | 3.3 V | gpiochip1 / 42 | GPIO，低电平时使能 J20 缓冲器 |
| 2 | GPMC0_CSN0 | 3.3 V | gpiochip1 / 41 | GPIO，低电平时使能 J19 缓冲器 |
| 3 | GPMC0_DIR | 3.3 V | gpiochip1 / 40 | GPIO，控制 J19 缓冲器的方向 |
| 4 | GPMC0_WPN | 3.3 V | gpiochip1 / 39 | GPIO，控制 J20 缓冲器的方向 |
| 5 | MMC1_SDWP | 3.3 V | gpiochip1 / 123 | GPIO |
| 6 | MCASP0_AXR3 | 3.3 V | gpiochip1 / 79 | GPIO |
| 7 | nWAKEUP | 1.8 V | — | 唤醒输入，低电平有效。请勿施加 3.3 V 电压 |
| 8 | 请勿连接 | — | — | 保留 |

检查系统中的 GPIO 控制器名称。

**在开发板上执行**

```bash
gpiodetect
```

```text
gpiochip0 [4201000.gpio] (7 lines)
gpiochip1 [600000.gpio] (126 lines)
gpiochip2 [610000.gpio] (79 lines)
gpiochip3 [tps65214-gpio] (2 lines)
gpiochip4 [2b1f0000.rtc] (3 lines)
```

`gpiochip1` 对应 `600000.gpio`，即处理器的 GPIO0 引脚组。请使用 `gpiodetect` 核对，不要直接假定控制器编号。

##### J19 和 J20，带缓冲器的 8 位端口 {#core62l-hardware-development-hardware-interfaces--j19-and-j20-buffered-8-bit-ports}

J19 引出 GPMC0_AD 信号的第 15 至 8 位，J20 引出第 7 至 0 位，两者均经过 3.3 V 的 SN74ALVC245 缓冲器。这些信号与 J10 的偶数引脚相同。启动后两个端口都处于关闭状态，将使能信号拉低即可接通排针。方向信号为高电平时，数据从处理器传向排针，为低电平时则从排针传向处理器。使能缓冲器前，请将处理器引脚的方向设置为与缓冲器一致。

J19 和 J20 使用 3.3 V 逻辑电平，均无接地引脚。请从 J3 的引脚 3 接地。

| 排针 | 使能信号，低电平有效 | 方向信号 | 无软件控制时的方向 |
|---|---|---|---|
| J19 | GPMC0_CSN0，gpiochip1 / 41 | GPMC0_DIR，gpiochip1 / 40 | 输出，从处理器到排针 |
| J20 | GPMC0_CSN1，gpiochip1 / 42 | GPMC0_WPN，gpiochip1 / 39 | 输入，从排针到处理器 |

J19 和 J20 的完整引脚表见 [EVM 引脚定义文档](#core62l-resource-download)。

#### 启动模式排针 J10 {#core62l-hardware-development-hardware-interfaces--boot-mode-header-j10}

J10 是 2 × 20 排针，引出核心板的 16 个启动模式引脚，各对引脚分别标有 B0 至 B15。未插跳线帽时，核心板从 eMMC 启动。如果 eMMC 为空，启动 ROM 会转而从 microSD 卡启动。用跳线帽短接引脚 29 和 30（B9）会将 BOOTMODE09 拉高，核心板将优先从 microSD 卡启动。插拔跳线帽前请先断电。要恢复从 eMMC 启动，请拔下跳线帽。

引脚 11、13 和 15 标有 Do not connect（请勿连接），请保持悬空。J10 的完整引脚表见 [EVM 引脚定义文档](#core62l-resource-download)。

此排针与树莓派排针不兼容，未提供 3.3 V、5 V 电源引脚或接地引脚。请勿连接 HAT 扩展板。偶数引脚使用 3.3 V 逻辑电平，板卡启动期间不得通过这些引脚驱动启动信号。启动后，SDK 将 2 至 32 号引脚中的偶数引脚设置为 GPIO 输入。

#### I2C 总线 {#core62l-hardware-development-hardware-interfaces--i2c-buses}

V1.0.0 提供 4 个 I2C 适配器。

**在开发板上执行**

```bash
i2cdetect -l
```

```text
i2c-0	i2c      	OMAP I2C adapter               	I2C adapter
i2c-1	i2c      	OMAP I2C adapter               	I2C adapter
i2c-2	i2c      	OMAP I2C adapter               	I2C adapter
i2c-3	i2c      	OMAP I2C adapter               	I2C adapter
```

Linux 的总线编号比处理器的 I2C 编号大 1。

| Linux 总线 | 处理器总线 | 设备 |
|---|---|---|
| `i2c-0` | 核心板上的电源管理芯片 | 请勿向该总线写入数据。核心板的电源管理芯片连接在这条总线上，`debian` 用户无需 sudo 即可向其写入数据 |
| `i2c-1` | I2C0 | 实时时钟地址为 0x51，音频编解码器地址为 0x1b |
| `i2c-2` | I2C1 | 连接器 J11 和 JP1，触控控制器地址为 0x38 |
| `i2c-3` | I2C2 | LVDS 桥接芯片地址为 0x2c |

底板上的 LVDS 连接器 J11 和 DSI 连接器 JP1 共用 I2C1。

#### 显示 {#core62l-hardware-development-hardware-interfaces--display}

J11 是 40 针 FPC 连接器，用于连接带 I2C 触控的 LVDS 显示屏。SDK 按 1024 × 600 分辨率和 VESA 24 位数据映射配置。核心板的 MIPI DSI 输出通过 SN65DSI83 桥接芯片驱动显示屏。触控控制器的 I2C 地址为 0x38。

| J11 引脚 | 信号 | 电平 |
|---|---|---|
| 1 至 3 | VCC_5V_LCD，显示屏电源 | 5 V |
| 5 | BL_EN，背光使能 | 3.3 V |
| 6 | BL_PWM，背光 PWM | 3.3 V |
| 11 | CTP_RST，触控复位，低电平有效 | 3.3 V |
| 12 | CTP_INT，触控中断 | 3.3 V |
| 20、21、23、24、26、27、29、30、32、33 | LVDS 数据差分对和时钟差分对 | LVDS |
| 34、35 | 触控 I2C 数据和时钟 | 3.3 V |
| 37 至 39 | VCC3V3_LCD，显示屏电源 | 3.3 V |
| 8, 9, 10, 13, 16, 19, 22, 25, 28, 31 | GND | — |

连接前请核对显示屏排线方向。连接器的金属卡脚已接地，反接排线可能损坏显示屏。

检查显示状态。

**在开发板上执行**

```bash
grep -Hs . /sys/class/drm/*/status
```

在 V1.0.0 上，即使没有接入显示屏，状态行也始终显示 `connected`。这只说明显示驱动已经加载。请直接查看屏幕上的实际画面。显示检查的输出及其含义见[显示与音频](#core62l-core-os-display-and-audio)。

JP1 是用于连接 MIPI DSI 显示屏的 22 针 FPC 连接器。标准板上未连接 JP1 的 DSI 数据和时钟引脚，串联电阻 R90 至 R92 和 R95 至 R101 均未装配，DSI 信号接到用于 J11 的 LVDS 桥接芯片。通过电阻配置，可以在 JP1 的 DSI 输出和 J11 的 LVDS 输出之间二选一。J11 和 JP1 共用 I2C1，无法同时驱动显示屏。

#### 音频 {#core62l-hardware-development-hardware-interfaces--audio}

J12 是 3.5 mm 耳麦插孔，触点按 CTIA 标准排列（L、R、GND、MIC），由 TLV320AIC3106 编解码器驱动。请使用 `cat /proc/asound/cards` 检查声卡，输出见[显示与音频](#core62l-core-os-display-and-audio)。

#### Wi-Fi、蓝牙和蜂窝网络 {#core62l-hardware-development-hardware-interfaces--wi-fi-bluetooth-and-cellular}

EVM 上装有 Wi-Fi 和蓝牙模块。Wi-Fi 天线连接器为 J21，模块的天线连接器为 CON1，蜂窝天线连接器为 J22。在 V1.0.0 上，系统会显示 `wlan0` 这一 Wi-Fi 接口。配置方法见[网络](#core62l-core-os-network)。

#### 实时时钟与复位 {#core62l-hardware-development-hardware-interfaces--rtc-and-reset}

RTC 的备用电池为装在 BT1 电池座中的 CR1220。外置 RTC 兼容 PCF8563。如果 RTC 曾经断电，启动日志会显示 `low voltage detected`。请连接网络并等待时间同步。

SW1（Cold RST）将冷复位输入拉低，SW2（Warm RST）将热复位输入拉低。板上这两个输入均上拉至 3.3 V。

#### 看门狗 {#core62l-hardware-development-hardware-interfaces--watchdog}

核心板带有外置看门狗。J9 是标有 DIS WTD 的 2 针跳线。开路时，外置看门狗保持启用。用跳线帽短接引脚 1 和 2 可禁用外置看门狗。

#### 检查范围 {#core62l-hardware-development-hardware-interfaces--check-scope}

以上检查反映了一块运行 V1.0.0 镜像的 Core62L-EVM 所识别的设备。RS-485 和 CAN 各自的两个端口均通过了收发数据的回环测试，详见 [Core62L 兼容性清单](#core62l-application-deployment-works-with)。USB 主机和蜂窝网络的数据传输尚未测试。驱动运行并不能证明接口功能正常，请在自己的底板上逐一测试所需接口。

### 供电与散热 {#core62l-hardware-development-power-and-thermal}

本页介绍 Core62L 核心板和 Core62L-EVM 底板的供电要求，以及读取板卡温度的方法。

#### 供电 {#core62l-hardware-development-power-and-thermal--power-supply}

##### Core62L 核心板 {#core62l-hardware-development-power-and-thermal--core62l-module}

| 项目 | 参数 |
|---|---|
| 输入电压 | 通过 VCC_3V3_MAIN 接入 3.3 V 直流电源 |
| 输入电流 | 3.3 V / 1 A |
| 输入引脚 | J2 的引脚 1、3、5、7 和 9 |
| 电源架构 | TPS6521402 |

核心板通过板对板连接器供电。底板必须向 J2 的引脚 1、3、5、7 和 9 提供稳定的 3.3 V 电源。VCC_3V3_SYS_EN（J1.77）是核心板的输出信号，可控制底板 3.3 V 电源的通断。在 EVM 上，该信号用于开启底板电路的 3.3 V 电源。

##### Core62L-EVM 评估板 {#core62l-hardware-development-power-and-thermal--core62l-evm-evaluation-board}

| 项目 | 参数 |
|---|---|
| 输入电压 | 12 V 直流 |
| 输入连接器 | 直流电源插座 J5，中心触点为正极 |
| 备用连接器 | J4，2 位接线端子焊盘，间距 3.81 mm |

J5 的引脚 1 和 2 为地，引脚 3 为 12 V 的 VIN+。J4 的引脚 1 为 VIN+，引脚 2 为地。J4 和 J5 接入同一路电源输入，每次只能使用其中一个。你的板卡上可能未装配 J4 接线端子。J5 旁边标有 12V。

#### 上电注意事项 {#core62l-hardware-development-power-and-thermal--power-up-notes}

**1.** 上电前请取出 SDFLASH 安装卡。

!!! warning "SDFLASH 卡会擦除 eMMC"

    插着通过验证的 SDFLASH 卡启动板卡时，安装程序会直接擦除 eMMC 用户区，不会提示确认。


**2.** 检查看门狗跳线 J9（标有 DIS WTD）。开路时，外置看门狗保持启用。用跳线帽短接引脚 1 和 2 可禁用外置看门狗。
**3.** 将 12 V 电源接到 J5。调试控制台会显示启动信息。
**4.** 板卡默认从 eMMC 启动。如果 eMMC 为空，启动 ROM 会自动从安装卡启动，无需跳线。只有当 eMMC 中的引导程序不检查 SD 卡，或已更换签名密钥时，才需要用跳线帽短接 J10 的引脚 29 和 30，强制从 microSD 卡启动。插拔跳线帽前请先断电。请参阅[安装操作系统](#core62l-getting-started-install-os)中的*强制从 SD 卡启动*。

!!! warning "启动跳线仅供安装卡使用"

    没有可直接从存储卡运行的系统。卡上的镜像是安装程序，插着跳线帽启动板卡会擦除 eMMC 用户区。


复位按钮会将复位输入拉低。SW1（Cold RST）用于冷复位，SW2（Warm RST）用于热复位。

如果启动日志显示 `low voltage detected, date/time is not reliable until set`，说明 RTC 曾经断电或从未设置过。请连接网络并等待时间同步。如果断电后重新上电又出现该信息，请检查 RTC 备用电源（BT1 电池座中的 CR1220 电池）。

#### 读取温度 {#core62l-hardware-development-power-and-thermal--read-the-temperature}

内核在 `/sys/class/thermal` 中提供温区信息。执行以下命令读取温区类型和温度。

**在开发板上执行**

```bash
grep -Hs . /sys/class/thermal/thermal_zone*/type /sys/class/thermal/thermal_zone*/temp
```

```text
/sys/class/thermal/thermal_zone0/type:wkup0-thermal
/sys/class/thermal/thermal_zone0/temp:42693
```

`temp` 的数值单位为毫摄氏度。温区 `wkup0-thermal` 显示的是片上传感器读数，不能代表环境温度。

V1.0 未随附功耗数据和散热设计指南。如需功耗数据和散热设计指导，请联系我们。确定底板电源容量时，请按核心板的额定供电要求 3.3 V / 1 A，另加底板电路自身的供电需求进行计算。

### 机械结构 {#core62l-hardware-development-mechanical}

本页提供核心板的外形尺寸、安装孔和连接器高度信息，供规划底板和外壳时参考。

核心板照片见[概述与规格](#core62l-hardware-development-overview)。

#### 尺寸与安装 {#core62l-hardware-development-mechanical--dimensions-and-mounting}

| 项目 | 参数 |
|---|---|
| 板卡外形尺寸 | 45 mm × 40 mm |
| 板厚 | 1.6 mm |
| 安装孔 | 4 个，孔径 2.5 mm |
| 安装孔间距 | 40 mm × 35 mm |
| 板对板连接器 | 2 个 HRS DF40，间距 0.4 mm，2 × 100 针，共 200 针 |

!!! warning "尺寸仅供参考"

    规格书注明，所有尺寸均为近似值，仅供参考，不得用于生产或机械加工。尺寸如有变更，恕不另行通知。规格书中的尺寸仅可用于空间规划。如需经确认的核心板机械图，请联系我们。


#### 连接器与堆叠高度 {#core62l-hardware-development-mechanical--connectors-and-stacking-height}

| 项目 | 参数 |
|---|---|
| 核心板连接器 | 2 个 HRS DF40C-100DP-0.4V，间距 0.4 mm |
| 底板连接器 | 2 个 HRS DF40HC(3.0)-100DS-0.4V |
| 对接高度 | 3 mm |

请根据 3 mm 的对接高度和两块板上元器件的高度，在核心板上方和下方预留足够空间。

#### 设计文件 {#core62l-hardware-development-mechanical--design-files}

以下文件可从[资源下载页](#core62l-resource-download)获取。

- 核心板 DXF 文件，包含板卡外形、安装孔和两个连接器的焊盘。请用它确定底板上的连接器和安装孔位置。
- EVM 尺寸图，标注 Core62L-EVM 的连接器位置及外形。
- EVM 的 STEP 3D 模型，用于检查外壳和底板是否适配。
- 含有核心板尺寸图的 Core62L 规格书，以及引脚定义文档。

请使用 EVM 图纸和 STEP 模型规划连接器开孔并检查外壳适配情况。规格书中的核心板尺寸图仅供参考，不可作为生产图纸使用。如需经确认的核心板图纸，请联系我们。引脚定义文档要求按机械图确定封装尺寸。

### 原理图 {#core62l-hardware-development-schematics}

本页列出已发布的原理图文件，并介绍如何在 Core62L-EVM 原理图中查找各部分电路。

#### 文件 {#core62l-hardware-development-schematics--files}

| 文档 | 版本 | 获取方式 |
|---|---|---|
| Core62L-EVM 原理图 | V1.0 | [资源下载](#core62l-resource-download) |
| Core62L-EVM 元器件位号图 | V1.0 | [资源下载](#core62l-resource-download) |

Core62L 核心板本身的原理图尚未公开。核心板信号、电平和启动模式引脚见 [Core62L 引脚定义文档](#core62l-resource-download)。

#### 图纸页码索引 {#core62l-hardware-development-schematics--sheet-index}

下表是 Core62L-EVM V1.0 原理图的页码索引。完整的图纸目录请查阅原理图。

| 页码 | 电路 |
|---|---|
| 5 | 直流电源输入 J5、备用电源输入 J4、调试 UART J3 |
| 7 | GPIO 排针 J6、J7、J8，看门狗禁用跳线 J9 |
| 8 | 启动模式与 GPIO 排针 J10，带缓冲器的 8 位端口 J19 和 J20 |
| 11、12 | LVDS 显示接口 J11、MIPI DSI 显示接口 JP1 |
| 19 | 复位按钮 SW1 和 SW2 |
| 21 | RS-485 接口 J17 |
| 22 | CAN 接口 J18 |

#### 使用方法 {#core62l-hardware-development-schematics--how-to-use-them}

**1.** 确认原理图版本与板卡版本一致。V1.0 文档适用于 Core62L-EVM V1.0。请参阅[硬件版本](#core62l-hardware-development-hardware-revisions)。
**2.** 在[硬件接口](#core62l-hardware-development-hardware-interfaces)的接口位置图中找到连接器，再根据上表的页码追踪对应电路。
**3.** 引脚表未列出的电路设计细节请查阅原理图。例如，核心板引脚定义文档中关于 USB VBUS 检测的说明引用了 Core62L-EVM 原理图中 USB0 电路的电阻分压器。
**4.** 原理图中画出了电路，并不代表该功能已通过测试。请在目标底板上逐一测试各个接口。

### 硬件版本 {#core62l-hardware-development-hardware-revisions}

本页列出已发布的 V1.0 文档，并介绍如何识别板卡及其软件版本。

#### 已发布的文档 {#core62l-hardware-development-hardware-revisions--published-documents}

| 文档 | 版本 | 说明 |
|---|---|---|
| Core62L 规格书 | V1.0 | 产品概述、硬件和软件规格 |
| Core62L 引脚定义 | V1.0，2026-12-22 发布 | 核心板 J1/J2 的引脚、电平、复用功能和启动模式 |
| Core62L-EVM 引脚定义 | V1.0，2026-12-22 发布 | EVM 连接器和引脚表，适用于 V1.0 版评估板 |
| Core62L SDK | V1.0.1 | 固件镜像、更新包和源码，详见 [SDK 仓库](https://github.com/inhandnet/Core62L) |

所有文档均可从[资源下载页](#core62l-resource-download)获取。

#### 识别板卡 {#core62l-hardware-development-hardware-revisions--identify-your-board}

- 核心板型号为 Core62L31，采用 TI AM62L31 处理器，配有单个 Cortex-A53 内核、1 GB DDR4 和 8 GB eMMC 5.1。
- EVM 引脚定义文档适用于 V1.0 版 Core62L-EVM。SDK 中的 SD 卡启动说明仅适用于配有 2 × 20 排针 J10 的 Core62L-EVM V1.0。如果你的板卡有所不同，请查阅相应的底板文档。
- 如需了解板卡版本标识的位置和读取方法，请联系我们。
- 已安装的系统会在设备树中标明底板型号。在 Core62L-EVM 上，该型号显示为 `InHand Core62L on Core62L-EVM`。SD 卡安装程序只使用核心板上的硬件，因此显示的型号是 `InHand Core62L (core only)`。

#### 识别软件版本 {#core62l-hardware-development-hardware-revisions--identify-the-software}

检查固件版本和产品信息。

**在开发板上执行**

```bash
cat /etc/som-release
```

输出中包含 `SOM_PRODUCT=Core62L` 和 `SOM_VERSION=V1.0.0`。`sudo somctl status` 会同时显示固件版本和 RAUC 状态。

!!! note "说明"

    含有 `SOM_VERSION=V1.0.0` 的一行是从早期构建版本中截取的示例。当前发行版本为 V1.0.1。板卡显示的是本机实际运行的版本。


检查操作系统和内核。

**在开发板上执行**

```bash
grep PRETTY_NAME /etc/os-release
uname -srmo
```

操作系统信息所在行显示 `PRETTY_NAME="Debian GNU/Linux 13 (trixie)"`。两条命令的完整输出见[使用 Core OS](#core62l-core-os-using-core-os)。

启动时，串口控制台输出的前几行会显示 U-Boot 版本，例如 `2026.01-core62l-1.0.0`。请将固件版本与[资源下载页](#core62l-resource-download)上的镜像文件名进行对照。

## 合规 {#core62l-compliance}

本节介绍 Core62L 核心板的合规信息，包括认证、声明、测试报告，以及将核心板集成到最终产品中的注意事项。本节还汇总了 Core62L 核心板和 Core62L-EVM 评估板的供电及操作安全信息。

- [认证](#core62l-compliance-certifications)
- [声明与测试报告](#core62l-compliance-declarations)
- [集成注意事项](#core62l-compliance-integration-notes)
- [法规与安全信息](#core62l-compliance-regulatory-and-safety)

### 认证 {#core62l-compliance-certifications}

即将发布。

### 声明与测试报告 {#core62l-compliance-declarations}

即将发布。

### 集成注意事项 {#core62l-compliance-integration-notes}

本页面向将 Core62L 核心板集成到自有产品中的客户，列出了该产品认证时的注意事项。本文未提供核心板的任何认证结果。

截至 2026-12-26，Core62L 核心板尚未发布任何认证证书或测试报告。请勿假定核心板已获得任何批准。

#### 核心板的认证定位 {#core62l-compliance-integration-notes--what-the-module-is-and-is-not}

Core62L 核心板是一种带有两个板对板连接器的部件，没有外壳、独立电源或天线。产品认证的范围包括你所使用的底板、外壳、电源和线缆。

核心板本身没有无线电收发功能。Wi-Fi 和蓝牙模块（RTL8821CS）位于 Core62L-EVM 底板上。因此，Core62L 核心板本身没有无线电认证编号，也没有天线要求。

Core62L-EVM 仅供评估使用。请勿将其布局、连接器和测试结果作为判断最终产品或认证样机是否合规的依据。

#### 规划产品认证 {#core62l-compliance-integration-notes--plan-the-certification-of-your-product}

作为产品制造商，你需要对整机进行最终产品认证。请根据最终使用的硬件和软件制定认证计划。

- 先确定目标市场，适用的测试范围取决于目标市场。
- 在项目计划中为测试预留时间。
- 准备好核心板文档，以便随时查阅。如果产品认证需要核心板数据，请[联系我们](https://developer.inhand.com/contact/)。

本页仅提供规划建议，不能替代目标市场的测试实验室或主管机构提出的要求。

#### 影响电磁兼容性（EMC）和安全的设计要点 {#core62l-compliance-integration-notes--design-points-that-affect-emc-and-safety}

以下核心板参数来自硬件文档。请在自己的底板上逐项核对。

| 项目 | 参数 | 参考页面 |
|---|---|---|
| 主电源 | 3.3 V、1 A，通过 VCC_3V3_MAIN 输入，对应 J2 的引脚 1、3、5、7 和 9 | [供电与散热](#core62l-hardware-development-power-and-thermal) |
| 工作温度 | -25 至 85 °C | [供电与散热](#core62l-hardware-development-power-and-thermal) |
| 板对板连接器 | 2 × 100 针，对接高度 3 mm | [机械结构](#core62l-hardware-development-mechanical) |
| 信号电平 | J1 和 J2 上同时有 1.8 V 和 3.3 V 信号 | [硬件接口](#core62l-hardware-development-hardware-interfaces) |

由于 1.8 V 和 3.3 V 信号共用连接器，底板布线时请将两个电压域分开，并遵守每个引脚的电平限制。

底板设计的一般建议如下。

- 将核心板连接器的所有接地引脚连接到完整的地平面。
- 对高速差分对进行阻抗控制布线。
- 在外部接口上设置静电放电（ESD）和浪涌保护器件，尽量靠近连接器放置。
- 在核心板周围预留散热余量。

#### 产品配有无线电设备时 {#core62l-compliance-integration-notes--if-your-product-has-a-radio}

核心板本身没有无线电收发功能。如果在底板上增加无线模块，请注意以下事项。

- 使用无线模块供应商为该模块提供的认证文件。
- 按照供应商的集成说明选择天线、确定模块安装位置并布线。
- 按照供应商集成说明的要求为产品加贴标签。

#### 标签和文档 {#core62l-compliance-integration-notes--labels-and-documents}

请确保产品各处的标识信息一致。

- 记录核心板型号和硬件版本，以及板卡上的固件版本。
- 使用自己的产品名称和标识制作产品标签。仅凭核心板上的标识无法识别你的产品。
- 归档底板原理图、物料清单以及认证样机所运行的固件版本。

#### 向测试实验室送样前的准备工作 {#core62l-compliance-integration-notes--before-you-send-samples-to-a-test-lab}

请确认已备齐以下信息和材料。

- 核心板型号和硬件版本
- 固件版本，可通过 `cat /etc/som-release` 查看
- 底板原理图
- 电源适配器型号
- 测试中使用的所有线缆和外设的清单
- 最终产品采用的外壳和散热方式
- 如果产品配有无线电设备，还需准备无线模块的认证文件
- 能同时运行所有接口的测试程序

#### 相关页面 {#core62l-compliance-integration-notes--related-pages}

- [硬件接口](#core62l-hardware-development-hardware-interfaces)介绍接口位置图、信号电平，以及 J1 和 J2 上 1.8 V 与 3.3 V 信号的分布。
- [供电与散热](#core62l-hardware-development-power-and-thermal)介绍供电要求和工作温度。
- [机械结构](#core62l-hardware-development-mechanical)介绍核心板尺寸和连接器高度。

### 法规与安全信息 {#core62l-compliance-regulatory-and-safety}

本页列出 Core62L 核心板和 Core62L-EVM 评估板的供电、操作及电气安全信息。

#### 供电 {#core62l-compliance-regulatory-and-safety--power-supply}

核心板通过 `VCC_3V3_MAIN`（J2 的引脚 1、3、5、7 和 9）接入 3.3 V 直流电源，额定供电规格为 3.3 V / 1 A。核心板使用 TPS6521402 进行电源管理。

Core62L-EVM 通过直流电源插座 J5 接入 12 V 直流电源。另外还预留了 2 位接线端子焊盘（J4，间距 3.81 mm），可作为备用电源输入。

核心板的额定工作温度范围为 -25 至 85 °C。

#### 信号电平 {#core62l-compliance-regulatory-and-safety--signal-levels}

核心板的连接器 J1 和 J2 上同时有 1.8 V 和 3.3 V 信号。

!!! warning "警告"

    请勿在任何信号引脚上施加 5 V 电压。请勿用 3.3 V 驱动 1.8 V 引脚。两端电压不同时，请使用电平转换器。


USB 数据信号和 MIPI DSI 信号使用差分对，不可用作通用 I/O。ADC0 输入为 1.8 V 模拟信号。

评估板上的 GPIO 排针 J6 和 J7，以及 J8 的引脚 7 使用 1.8 V 逻辑电平。请勿在这些引脚上施加 3.3 V 或 5 V 电压。

J3 上的调试 UART 使用 3.3 V 信号。请勿使用 RS-232 适配器或 5 V 信号，也不要连接 USB 转串口适配器的电源引脚。

请勿将 5 V VBUS 直接接到 USB VBUS 检测引脚 J1.76 和 J1.80。请参考 Core62L-EVM 原理图中的 USB0 电路，使用电阻分压器。

`VDDSHV_SD_IO`（J1.86）是为底板上的 MMC1 上拉电阻供电的输出端。请勿向该引脚供电。

#### 连接设备 {#core62l-compliance-regulatory-and-safety--connecting-equipment}

!!! warning "警告"

    连接或移动导线、跳线或排线前，请先断开电源。


请勿连接保留引脚 J2.63、J2.69 和 J2.73，标有 NC 的引脚也应悬空。

复位时，SoC 会读取启动模式引脚（J2.34 至 J2.48 和 J2.52 至 J2.66 范围内的偶数引脚）的电平，以选择启动设备。此时底板电路不得改变这些引脚的电平。

#### 安装卡与数据丢失风险 {#core62l-compliance-regulatory-and-safety--installer-cards-and-data-loss}

!!! warning "警告"

    插着通过验证的 SDFLASH 卡启动板卡时，安装程序会直接擦除 eMMC 用户区，不会提示确认。正常上电前请取出安装卡并妥善保管。


## 底层开发 {#core62l-low-level-development}

本节介绍如何使用 SDK 从源码构建 Core62L 固件、连接串口控制台，以及在部署前检查板卡。本节还介绍安全启动所用的签名密钥。

如果要自行编译启动固件、内核或根文件系统，请从[获取 SDK](#core62l-low-level-development-get-the-sdk)开始。如果只需检查正在运行的板卡，请从[串口控制台](#core62l-low-level-development-serial-console)或[板卡检查](#core62l-low-level-development-board-checks)开始。

- [获取 SDK](#core62l-low-level-development-get-the-sdk)
- [从源码构建](#core62l-low-level-development-build-from-source)
- [定制 SDK](#core62l-low-level-development-customize)
- [串口控制台](#core62l-low-level-development-serial-console)
- [安全启动与签名密钥](#core62l-low-level-development-secure-boot)
- [板卡检查](#core62l-low-level-development-board-checks)

### 获取 SDK {#core62l-low-level-development-get-the-sdk}

Core62L SDK 用于为 Core62L 核心板和 Core62L-EVM 底板构建启动固件、Linux 内核和 Debian 根文件系统。本页介绍如何为 SDK 配置构建主机。

#### SDK 的内容 {#core62l-low-level-development-get-the-sdk--what-is-in-the-sdk}

| 目录 | 内容 |
| --- | --- |
| `board-support/` | TF-A、OP-TEE、U-Boot 和内核源码，以及 TI 固件 |
| `configs/` | 内核配置片段和 `security.toml` |
| `filesystem/` | 基础软件包列表、系统覆盖层、initramfs 和 SD 卡安装程序 |
| `layout/` | A/B 分区布局 |
| `rootfs/` | 账户设置和独立 SD 卡镜像文件 |
| `scripts/` | 构建、生成镜像、签名和检查的入口 |
| `tests/` | 主机端测试 |

构建入口位于 `scripts/`。SDK 没有顶层 Makefile。

#### 主机要求 {#core62l-low-level-development-get-the-sdk--host-requirements}

| 项目 | 要求 |
| --- | --- |
| 操作系统 | Ubuntu 24.04 LTS（x86_64） |
| 文件系统 | 区分大小写，支持符号链接。 |
| 路径 | 源码、工具和输出路径中不能包含空白字符。 |
| 权限 | 使用普通用户进行构建。安装软件包和组装根文件系统时使用 sudo。 |

使用 Bash 和系统自带的 Python。请退出所有已激活的 Python 虚拟环境。

#### 克隆仓库 {#core62l-low-level-development-get-the-sdk--clone-the-repository}

生成变更日志需要完整的 Git 历史记录，请勿使用浅克隆。克隆完成后检出发布标签：

```bash
git clone https://github.com/inhandnet/Core62L.git
cd Core62L
git checkout --detach V1.0.1
git config --local core.hooksPath .githooks
git config --local commit.template .github/commit-template.txt
```

本页后续命令均在仓库根目录执行。

#### 安装主机软件包 {#core62l-low-level-development-get-the-sdk--install-the-host-packages}

运行前请先阅读软件包安装脚本。第二个脚本会构建用于制作更新包的 RAUC 1.13 主机端工具：

```bash
cat scripts/ci-prepare-host.sh
bash scripts/ci-prepare-host.sh
export RAUC=$(bash scripts/setup-rauc.sh "$PWD/out/rauc")
```

如需在新终端中继续使用 RAUC，请执行 `export RAUC="$PWD/out/rauc/bin/rauc"`。

#### 安装工具链 {#core62l-low-level-development-get-the-sdk--install-the-toolchain}

安装程序会下载适用于 AArch64 的 Arm GNU Toolchain 15.2.Rel1，并校验其 SHA-256：

```bash
export PATH="/usr/bin:/bin:/usr/sbin:/sbin:$PATH"
gcc=$(bash scripts/setup-toolchain.sh "$PWD/out/compiler")
export CROSS_COMPILE="${gcc%gcc}"
"${CROSS_COMPILE}gcc" -dumpmachine
"${CROSS_COMPILE}gcc" -dumpfullversion
```

第一项检查输出 `aarch64-none-linux-gnu`，第二项输出 15.2.x 版本号。要在新终端中使用该编译器，请执行：

```bash
export PATH="/usr/bin:/bin:/usr/sbin:/sbin:$PATH"
export CROSS_COMPILE="$PWD/out/compiler/arm-gnu-toolchain-15.2.rel1-x86_64-aarch64-none-linux-gnu/bin/aarch64-none-linux-gnu-"
```

!!! note "说明"

    如需离线安装，请将 Arm 原始归档包作为第二个参数传给 `setup-toolchain.sh`。如需离线构建启动固件，请将 `SOM_FIXTURE_CACHE` 指向包含 `scripts/prepare-dev-inputs.sh` 所列公开输入文件的目录。两种情况都会按预先指定的摘要进行检查。


#### 下载基础根文件系统 {#core62l-low-level-development-get-the-sdk--download-the-base-root-file-system}

Debian 13 arm64 基础归档包 `filesystem/debian/debian13-arm64-base.tar.zst` 使用 Git LFS 存储。克隆仓库后请下载该文件：

```bash
git lfs install --skip-repo
git lfs pull
```

如果该文件仍为 LFS 指针，构建流程会停止，并提示你执行 `git lfs pull`。

#### 检查构建环境 {#core62l-low-level-development-get-the-sdk--check-the-setup}

开始构建前，以下两个工具都必须能够正常响应：

```bash
"${CROSS_COMPILE}gcc" -dumpfullversion
"$RAUC" --version
cat filesystem/debian/base.sha256
```

编译器会输出 15.2.x 版本号，RAUC 会输出自身版本号。`base.sha256` 是构建过程用于校验基础归档包的摘要。在新终端中运行任何构建命令前，请先按以上步骤重新设置 `PATH`、`CROSS_COMPILE` 和 `RAUC`。

### 从源码构建 {#core62l-low-level-development-build-from-source}

本页介绍如何使用 SDK 构建 Core62L 固件。请先按[获取 SDK](#core62l-low-level-development-get-the-sdk)中的说明配置构建主机。所有命令均在仓库根目录执行。

#### 完整构建 {#core62l-low-level-development-build-from-source--build-everything}

默认构建使用 TI 公开的 `custMpk` 开发密钥为启动链、FIT 镜像和更新包签名。默认镜像仅供评估和开发。产品出货前，请按[安全启动与签名密钥](#core62l-low-level-development-secure-boot)中的说明，使用自己的密钥构建固件。

每次完整构建都要使用新的 `OUT` 目录。构建过程会自行创建该目录，如果目录已存在则会停止：

```bash
export PATH="/usr/bin:/bin:/usr/sbin:/sbin:$PATH"
export CROSS_COMPILE="$PWD/out/compiler/arm-gnu-toolchain-15.2.rel1-x86_64-aarch64-none-linux-gnu/bin/aarch64-none-linux-gnu-"
export RAUC="$PWD/out/rauc/bin/rauc"
unset BASE KEYS BUILD_DIR FACTORY_RECORD POLICY SDFLASH_LEGACY_PREFIX LOADER_VERSION
export OUT="$HOME/som-build-01"
export VER=V1.0.1 JOBS=4
bash scripts/build-ab.sh
(cd "$OUT/build/package/images" && sha256sum -c SHA256SUMS)
```

修改安全策略或根文件系统后，如果只需重新生成镜像，请保留 `OUT`、`BASE`、`VER` 以及已有的 `KEYS` 设置，并使用新的 `BUILD_DIR`：

```bash
export BUILD_DIR="$HOME/som-images-02"
export POLICY="$PWD/configs/security.toml"
bash scripts/build-ab.sh images
(cd "$BUILD_DIR/package/images" && sha256sum -c SHA256SUMS)
```

`VER` 用于设置固件版本。已发布的 V1.0.0 固件经过了板上测试。新构建的 V1.0.1 固件尚未经过板上测试，在通过测试前，其镜像中会包含 `PENDING-VALIDATION.txt` 文件。

#### 构建启动固件 {#core62l-low-level-development-build-from-source--build-the-boot-firmware}

完整构建已包含以下步骤。本节用于单独检查启动固件的改动。请先设置 `CROSS_COMPILE`，方法见[获取 SDK](#core62l-low-level-development-get-the-sdk)：

```bash
export OUT="$PWD/out/steps-1"
export JOBS=4
mkdir -p "$OUT"
bash scripts/prepare-dev-inputs.sh "$OUT/fixtures"
bash scripts/build-atf.sh
bash scripts/build-optee.sh
u="$PWD/board-support/ti-u-boot-2026.01+git"
bash scripts/build-uboot.sh "$u" "$OUT/uboot" AM62L31
/usr/bin/python3 -I scripts/check-uboot.py "$OUT/uboot" AM62L31
bash scripts/build-boot.sh
```

!!! warning "警告"

    这些文件仅用于独立的 SD 卡开发镜像，不适用于板卡上运行的 A/B 系统。请勿将这些文件复制到板卡，板卡无法用它们启动。板卡使用的引导程序由 `build-ab-uboot.sh` 构建，再由上述完整固件构建流程打包。


| `$OUT/boot` 下的文件 | 内容 |
| --- | --- |
| `tiboot3.bin` | BL1、TI 系统固件、板级配置和证书 |
| `tispl.bin` | BL31、BL32、SPL、TI 系统固件、板级配置和证书 |
| `u-boot.img` | U-Boot、其设备树和 FIT 哈希值 |

TF-A 负责初始化 1 GiB DDR4 内存模块。只修改 Linux 内存节点无法支持其他内存容量。

#### 构建内核 {#core62l-low-level-development-build-from-source--build-the-kernel}

在同一终端中继续执行：

```bash
bash scripts/build-linux.sh
dtb="$OUT/linux/arch/arm64/boot/dts/ti/k3-am62l3-evm.dtb"
/usr/bin/python3 -I scripts/check-linux.py "$dtb" AM62L31
cat "$OUT/linux/include/config/kernel.release"
```

| `$OUT/linux` 下的文件 | 内容 |
| --- | --- |
| `arch/arm64/boot/Image` | 内核镜像 |
| `arch/arm64/boot/dts/ti/k3-am62l3-*.dtb` | Core62L 设备树 |
| `modules.order`、`**/*.ko` | 模块列表和内核模块 |

如果只需检查设备树的改动，请在独立目录中构建设备树。该目录的构建产物不能用于组装镜像：

```bash
(
  set -e
  export OUT="$PWD/out/dtb-only"
  bash scripts/build-linux.sh dtb
  /usr/bin/python3 -I scripts/check-linux.py \
    "$OUT/linux/arch/arm64/boot/dts/ti/k3-am62l3-evm.dtb" AM62L31
)
```

#### 构建产物 {#core62l-low-level-development-build-from-source--build-output}

| 文件 | 用途 |
| --- | --- |
| `Core62L-SDFLASH-*.img.xz` | SD 卡安装程序。先检查板卡、目标设备和待写入内容，再写入 eMMC。 |
| `Core62L-BURN-*.img` | eMMC 用户区初始镜像。SDFLASH 中也包含同一镜像。 |
| `Core62L-*.raucb` | 适用于已采用此 A/B 分区布局的系统的签名更新包。 |
| `SHA256SUMS` | 用于检测传输错误的校验和。 |

构建过程中会检查分区表、U-Boot 环境、启动证书、FIT 签名、dm-verity 和 RAUC 包内容。

#### 将自行构建的固件写入板卡 {#core62l-low-level-development-build-from-source--write-your-build-to-the-board}

自行构建的固件与发布镜像使用相同的 `Core62L-SDFLASH-*.img.xz` 安装程序，可按[安装操作系统](#core62l-getting-started-install-os)中的步骤写卡。

##### 在运行 A/B 引导程序的板卡上安装 {#core62l-low-level-development-build-from-source--install-on-a-board-that-runs-the-ab-loader}

如果板卡运行默认固件，请插入安装卡，保持正常的 eMMC 启动设置并上电。引导程序会检查安装卡并启动烧写程序。

如果使用自己的签名密钥，板上使用默认密钥构建的引导程序会拒绝这张安装卡。U-Boot 会输出 `SDFLASH card not used`，然后继续从 eMMC 启动，不会写入任何数据。此时请改用启动模式跳线安装自行构建的固件：

**1.** 断开电源。
**2.** 在 2 x 20 针的启动模式排针 J10 上，用跳线帽短接标有 B9 的引脚 29 和 30，选择从 microSD 卡启动。其他跳线帽保持原位。
**3.** 插入安装卡并上电。在串口控制台检查是否出现 `startup: boot medium SD card (mmc1)` 和 `SDFLASH card; starting the flasher`。
**4.** 等待出现 `done:` 和 `written to the eMMC`。
**5.** 先断开电源，取下安装卡和跳线帽，再重新上电。

如果 eMMC 为空，板卡会自动从安装卡启动，无需跳线。仅当板卡运行其他固件且引导程序不检查 SD 卡时，才使用跳线方式。装上或取下跳线帽前务必断电。

安装程序仅使用核心板硬件，因此报告的型号为 `InHand Core62L (core only)`。安装后的系统报告的型号为 `InHand Core62L on Core62L-EVM`。

#### 故障排查 {#core62l-low-level-development-build-from-source--troubleshooting}

| 现象 | 处理方法 |
| --- | --- |
| 输出目录或编译器目录已存在 | 复用现有编译器。构建时选择新的 `OUT` 或 `BUILD_DIR`。 |
| 编译器目标架构错误 | 检查 `CROSS_COMPILE` 的完整路径，包括末尾的连字符。 |
| 开发所需的输入文件缺失或被拒绝 | 检查网络连接，或将缓存文件的摘要与预先指定的摘要比对。 |
| 缺少内核选项 | 检查配置片段以及生成的 `linux/.config` 中该选项的依赖关系。 |
| 设备树、内存或模块不匹配 | 使用新的 `OUT` 执行完整构建。 |
| 基础归档包被拒绝 | 对照相应的锁定文件检查文件名、大小和摘要。 |
| 已启用的单元列表不一致 | 审核服务变更，再更新 `filesystem/debian/enabled-units.list`。 |
| 未从 SDFLASH 卡启动 | 在串口控制台检查引导程序版本和启动介质，然后按上述方法使用启动模式跳线安装。 |

### 定制 SDK {#core62l-low-level-development-customize}

本页介绍如何修改 Core62L SDK，以满足你的软硬件需求。请先按[从源码构建](#core62l-low-level-development-build-from-source)中的说明完成一次源码构建。

#### 修改设备树 {#core62l-low-level-development-customize--change-the-device-tree}

设备树位于 `board-support/ti-linux-kernel-6.18.38+git-ti-rt/arch/arm64/boot/dts/ti/`：

| 文件 | 内容 |
| --- | --- |
| `k3-am62l3-core62l.dtsi` | 两份设备树共用的核心板硬件定义 |
| `k3-am62l3-evm.dts` | 完整的 Core62L-EVM 设备树 |
| `k3-am62l3-core62l.dts` | SD 卡安装程序使用的设备树，仅包含核心板 |

构建过程只编译和打包 `k3-am62l3-evm.dts` 与 `k3-am62l3-core62l.dts`，不会自动采用新增的设备树文件。请在现有文件中进行以下修改：

**1.** 直接编辑 `k3-am62l3-evm.dts`。仅启用硬件实际使用的接口，删除不需要的节点。
**2.** 构建检查 `scripts/check-linux.py` 要求型号名称为 `InHand Core62L on Core62L-EVM`，并要求两个以太网口、RTC、触摸控制器、USB、SDIO 和显示通路均存在且已启用。如果移除或修改其中任何一项，请在同一次改动中更新 `scripts/check-linux.py` 里的相应检查。
**3.** 使用内核构建步骤中的检查方法，配合 `bash scripts/build-linux.sh dtb` 确认设备树可以编译。
**4.** 使用新的 `OUT` 执行完整构建：`bash scripts/build-ab.sh`。
**5.** 出货前，在实际硬件上测试每个改动过的接口。

在板卡上读取当前系统使用的型号，确认改动已生效：

**在开发板上执行**

```bash
cat /proc/device-tree/model
```

**输出示例**

```text
InHand Core62L on Core62L-EVM
```

#### 修改内核配置 {#core62l-low-level-development-customize--change-the-kernel-configuration}

构建时按以下顺序应用配置片段：`defconfig`、`ti_arm64_prune.config`、`ti_rt.config`、`configs/hardware.config` 和 `configs/runtime.config`。需要长期保留的改动请写入 `hardware.config` 或 `runtime.config`。

**1.** 将选项加入 `configs/hardware.config` 或 `configs/runtime.config`。
**2.** 使用新的 `OUT` 执行完整构建：`bash scripts/build-ab.sh`。
**3.** 在生成的 `linux/.config` 中确认选项已设置。如果找不到该选项，请在同一文件中检查它的依赖关系。

#### 添加软件包 {#core62l-low-level-development-customize--add-packages}

要添加基础归档包中没有的 Debian 软件包，需要重新构建基础根文件系统。请另外准备一台可联网且已配置 `mmdebstrap` 和 AArch64 QEMU binfmt 的主机：

**1.** 编辑软件包列表 `filesystem/debian/packages.list`。
**2.** 在该主机上构建新的基础归档包：

```bash
sudo bash filesystem/debian/build.sh "$HOME/som-inputs/new-base.tar.zst"
```

**3.** 审核新归档包中的账户、权限、固件和许可证，再更新 `base.sha256`。由于 Debian 软件包会随时间更新，新归档包的摘要也会不同。请勿仅为通过检查而修改摘要。
**4.** 将 `BASE` 指向新的归档包，并使用新的 `OUT` 执行完整构建：`bash scripts/build-ab.sh`。
**5.** 在板卡上安装镜像并检查软件包。将 `PKG` 设为用引号括起的软件包名：

**在开发板上执行**

```bash
PKG="<package-name>"
dpkg -l | grep "$PKG"
```

#### 添加自己的文件或服务 {#core62l-low-level-development-customize--add-your-own-files-or-services}

构建过程会将 `filesystem/overlay/`、`rootfs/enroll` 和内核模块打包到镜像中。其他位置的文件不会打包。

**1.** 将文件放在 `filesystem/overlay/` 下。覆盖层中的路径对应板卡上的路径，例如 `filesystem/overlay/etc/example.conf` 会变为 `/etc/example.conf`。
**2.** 对于必须开机自启的服务，请在 `filesystem/overlay/etc/systemd/system/multi-user.target.wants/` 中创建指向该服务单元的符号链接，并在 `filesystem/debian/enabled-units.list` 中添加相同的条目。如果列表与实际启用的单元不一致，构建过程会停止并输出 `enabled units differ ...`。
**3.** 使用新的 `BUILD_DIR` 仅重新生成镜像：`bash scripts/build-ab.sh images`。
**4.** 在板卡上验证。将 `UNIT` 设为用引号括起的单元名：

**在开发板上执行**

```bash
UNIT="<unit-name>"
systemctl status "$UNIT"
```

#### 修改安全设置 {#core62l-low-level-development-customize--change-the-security-settings}

策略文件为 `configs/security.toml`。该文件作为系统 initramfs 的一部分参与签名。

| 配置段 | 设置项 | 允许值 |
| --- | --- | --- |
| `[ota]` | `rollback` | `current`、`minimum` 或 `none` |
| `[ota]` | `minimum` | 版本号，例如 `V1.0.0` |
| `[audit]` | `access` | `true` 或 `false` |
| `[ssh]` | `password_login` | `true` 或 `false`。禁用前请测试公钥登录和串口登录。 |
| `[account]` | `min_length` | 12 至 128 |
| `[account]` | `min_classes` | 3 或 4 |
| `[account]` | `max_failures` | 1 至 100 |
| `[account]` | `unlock_seconds` | 1 至 86400 |
| `[provision]` | `enabled` | 默认为 `false`。详见[安全启动与签名密钥](#core62l-low-level-development-secure-boot)。 |

如果设置值超出上述范围，构建过程会停止。

**1.** 编辑 `configs/security.toml`，或保留一个本地副本并将 `POLICY` 指向它。
**2.** 使用新的 `BUILD_DIR` 仅重新生成镜像：

```bash
export POLICY="$PWD/configs/security.toml"
export BUILD_DIR="$HOME/som-images-02"
bash scripts/build-ab.sh images
```

**3.** 在板卡上验证：

**在开发板上执行**

```bash
sudo somctl security
```

#### 设置版本号 {#core62l-low-level-development-customize--set-the-version}

`VER` 用于设置固件版本，例如 `V1.0.0`。`LOADER_VERSION` 用于设置 U-Boot 版本后缀，默认为 `1.0.0`。本地测试构建可添加 `-devN` 后缀，例如 `V1.0.1-dev1`。

带后缀的预发布版本早于对应的正式版本。更新策略将 `V1.0.0-dev1` 视为比 `V1.0.0` 更早的版本，因此运行 `V1.0.0` 的板卡会拒绝安装该预发布版本。测试构建应选择更高的基础版本号，例如 `V1.0.1-dev1`。

修改 U-Boot 或 TF-A 后，也要调高 `LOADER_VERSION`。仅当更新包的 `LOADER_VERSION` 更高时，板上的引导程序才会被替换。如果值相同，更新时会保留原来的引导程序。

**1.** 在完整构建所用的环境中设置 `VER`，必要时也设置 `LOADER_VERSION`。
**2.** 使用新的 `OUT` 执行完整构建。
**3.** 在板卡上验证：

**在开发板上执行**

```bash
cat /etc/som-release
```

**输出示例**

```text
SOM_PRODUCT=Core62L
SOM_VERSION=V1.0.0
SOM_BUILD_TIME=2026-12-23T03:25:49Z
SOM_LAYOUT=ab1
```

!!! note "说明"

    上述输出是早期构建的历史示例。当前发行版本为 V1.0.1。板卡报告的版本取决于构建时使用的 `VER`。


U-Boot 版本也会显示在串口控制台输出的前几行中，例如 `U-Boot 2026.01-core62l-1.0.0`。

#### 适配自己的底板 {#core62l-low-level-development-customize--adapt-to-your-own-carrier-board}

SDK 面向 Core62L-EVM 底板。适配自己的底板时，请修改设备树，保留核心板源码不变：

**1.** 保持 `k3-am62l3-core62l.dtsi` 不变。它描述所有板卡共用的核心板硬件。
**2.** 直接编辑 `k3-am62l3-evm.dts`。只启用底板实际连接的接口，并移除底板不用的节点。请勿新建设备树文件，构建和打包步骤只使用现有文件。
**3.** 构建检查 `scripts/check-linux.py` 要求使用“修改设备树”一节中列出的型号名称和 EVM 接口。请在同一次改动中更新 `scripts/check-linux.py` 中的相应检查，使构建与底板的实际硬件一致。
**4.** 使用新的 `OUT` 执行完整构建。
**5.** 在板卡上用 `cat /proc/device-tree/model` 确认，然后测试底板使用的每个接口。仅凭驱动程序存在或服务正在运行，无法证明接口可用。出货前，请在自己的底板上逐一测试所需接口。

### 串口控制台 {#core62l-low-level-development-serial-console}

调试 UART 为 Core62L-EVM 提供本地控制台。无需连接网络，即可通过它查看启动消息、首次登录和观察安装过程。

#### 连接适配器 {#core62l-low-level-development-serial-console--connect-the-adapter}

调试控制台使用 J3，标有 RX、TX 和 GND 的 3 针排针。它连接到 UART0，信号电平为 3.3 V。接线前请断开 12 V 电源。

数据线需交叉连接。板卡的 RX 接适配器的 TX，板卡的 TX 接适配器的 RX。两端 GND 相连。适配器的电源引脚保持悬空。

| J3 引脚 | 板上标记 | 信号 | 适配器引脚 |
| --- | --- | --- | --- |
| 1 | RX | UART0_RX_3V3 | TX |
| 2 | TX | UART0_TX_3V3 | RX |
| 3 | GND | GND | GND |

请勿使用 RS-232 适配器或 5 V 信号，以免损坏板卡。

适配器连接到 J3 的照片见[首次启动](#core62l-getting-started-first-boot)。

#### 打开终端 {#core62l-low-level-development-serial-console--open-a-terminal}

设置波特率为 115200，数据位 8 位，无校验，停止位 1 位（8N1），关闭流控。

在 Linux 上使用 picocom：

```bash
picocom -b 115200 /dev/ttyUSB0
```

将 `/dev/ttyUSB0` 替换为适配器的设备名。退出 picocom 时，先按 Ctrl+A，再按 Ctrl+X。

在 Windows 上使用 PuTTY。将 **Connection type**（连接类型）设为 **Serial**（串口），输入适配器的 COM 端口号，将 **Speed**（速率）设为 **115200**。然后在 **Connection > Serial**（连接 > 串口）下，将数据位设为 **8**，停止位设为 **1**，校验设为 **None**（无），流控设为 **None**（无）。

在板卡上电前打开终端，以便记录完整的启动过程。

#### 阅读启动消息 {#core62l-low-level-development-serial-console--read-the-boot-messages}

控制台依次显示 TF-A、U-Boot SPL、U-Boot、Linux 内核、系统服务和登录提示。以下节选从上电开始，直到出现登录提示，`...` 表示省略的行：

```text
NOTICE:  Booting Trusted Firmware
NOTICE:  BL1: dram_size: 0x40000000
NOTICE:  DDR init done
...
U-Boot SPL 2026.01-core62l-1.0.0 (Dec 23 2026 - 03:25:49 +0000)
## Checking hash(es) for config conf-0 ... sha512,rsa4096:custMpk+ OK
## Checking hash(es) for Image uboot ... sha512+ OK
Authentication passed
...
U-Boot 2026.01-core62l-1.0.0 (Dec 23 2026 - 03:25:49 +0000)
SoC:   AM62LX SR1.1 HS-FS
Model: InHand Core62L
DRAM:  1 GiB
...
startup: boot medium eMMC (mmc0)
startup: mmc0 slot A
...
   Verifying Hash Integrity ... sha512,rsa4096:custMpk+ OK
...
Starting kernel ...

[    0.000000] Machine model: InHand Core62L on Core62L-EVM
...
[    5.320877] som-init: slot A rootfs verified (/dev/mmcblk0p3)
...
Welcome to Debian GNU/Linux 13 (trixie)!
...
Debian GNU/Linux 13 core62l ttyS0

core62l login:
```

完整启动日志和各阶段的动画概览见[存储与启动](#core62l-system-configuration-storage-and-boot)。

第一阶段 init 在挂载根文件系统之前对其进行验证，`som-init: slot A rootfs verified` 表示已确认 A 槽。内核消息和服务状态会保留在控制台上。

正常运行的板卡也会在控制台上显示以下消息：

| 消息 | 含义 |
| --- | --- |
| `low voltage detected, date/time is not reliable until set` | RTC 曾经断电或从未设置过。请连接网络并等待时间同步。如果断电重启后再次出现此消息，请检查 RTC 备用电源。 |
| `Use random MAC address` | 板卡没有出厂身份记录。第一个以太网口使用 SoC 的地址，第二个以太网口在每次启动时获取随机地址。 |
| `Fixed dependency cycle(s)` | 仅为提示信息。内核已解析显示设备之间的引用关系。 |

内核消息可能与 `login:` 提示符出现在同一行。按 Enter 键即可在新的一行显示提示符。

#### 故障排查 {#core62l-low-level-development-serial-console--troubleshooting}

| 现象 | 处理方法 |
| --- | --- |
| 完全没有输出 | 检查 12 V 供电、交叉连接的 RX 和 TX 线、GND 线以及 115200 8N1 设置。 |
| 显示乱码 | 检查波特率，并确认使用的是 3.3 V 适配器，而非 RS-232 适配器。 |
| 有输出但无法输入 | 对调适配器的 TX 和 RX 线，并关闭流控。 |
| 内核启动后没有登录提示 | 全新安装的系统会在首次启动时进行初始化。请等待控制台出现 `Setup complete`，详见[首次启动](#core62l-getting-started-first-boot)。 |

### 安全启动与签名密钥 {#core62l-low-level-development-secure-boot}

Core62L 镜像均已签名。启动链、FIT 镜像和 RAUC 更新包都带有签名，根文件系统为只读并受 dm-verity 保护。本页介绍各阶段的验证方式、SDK 默认使用的密钥、如何使用自己的密钥构建，以及通过 eFuse 锁定设备的工作原理。公开发布的镜像使用 TI 公开的 `custMpk` 开发密钥签名，仅供评估。产品出货前，请使用自己的密钥构建固件。

#### 启动链的验证过程 {#core62l-low-level-development-secure-boot--how-the-boot-chain-is-verified}

每次启动时，每个阶段都要在运行前通过检查。串口控制台会显示检查过程：

```text
## Checking hash(es) for config conf-0 ... sha512,rsa4096:custMpk+ OK
## Checking hash(es) for Image uboot ... sha512+ OK
Authentication passed
```

| 镜像 | 验证方式 | 密钥 |
| --- | --- | --- |
| `tiboot3.bin`（BL1、TI 系统固件、板级配置）和 `tispl.bin`（BL31、BL32、SPL） | 芯片上的启动 ROM 启动 `tiboot3.bin`。在已锁定的设备上，ROM 会将签名密钥与烧入芯片的密钥哈希值（SMPKH）比对。两个文件包含相同的芯片证书。 | 启动密钥（默认镜像中为 `custMpk`） |
| `u-boot.img` | 从 `tispl.bin` 运行的 SPL 在启动 U-Boot 前对其进行验证。 | 启动密钥（默认镜像中为 `custMpk`） |
| 系统 FIT，包含内核、设备树和 initramfs | U-Boot 在启动内核前验证。 | FIT 密钥，默认镜像中为 `custMpk`，使用自己的密钥构建时为 `som`。 |
| 根文件系统 | initramfs 中的 `som-init` 会在挂载当前槽位之前验证该槽位的 dm-verity 根哈希值：`som-init: slot A rootfs verified`。 | dm-verity 根哈希值，是已签名 FIT 的一部分。 |
| 更新包 `.raucb` | RAUC 检查每个更新包的签名、产品和版本。除非修改 `[ota]` 策略，否则会拒绝比当前运行版本更早的固件。 | OTA 签名密钥和证书 |

更新策略见[系统更新](#core62l-system-configuration-system-updates)。

#### 开发密钥 {#core62l-low-level-development-secure-boot--development-keys}

SDK 默认使用 TI 公开的 `custMpk` 开发密钥签名。未设置 `KEYS` 时，构建过程使用此密钥为启动链、FIT 镜像和 RAUC 签名。OP-TEE 可信应用使用单独的密钥。构建配置保存在 `${XDG_CACHE_HOME:-$HOME/.cache}/core62l/ti-dev`。

!!! warning "警告"

    TI 开发私钥是公开的，无法证明固件由谁构建。一旦将设备锁定到这把 TI 密钥，设备就会永久接受任何人用它签名的引导程序。默认镜像仅供评估和开发。产品出货前，请按下文说明使用自己的密钥构建。切勿将 TI 密钥用于生产或 eFuse 编程。


#### 创建自己的密钥 {#core62l-low-level-development-secure-boot--create-your-own-keys}

SDK 将密钥保存在仓库外的目录中，每次构建前都会检查该目录。将 `KEYS` 设为你的密钥目录并运行检查：

```bash
export KEYS=/path/to/som-keys
python3 -IB scripts/sdk-security.py check --keys "$KEYS"
```

| `KEYS` 下的路径 | 用途 |
| --- | --- |
| `boot/custMpk.key`、`boot/custMpk.crt` | 启动链和 SPL。使用 RSA-4096，指数为 65537。 |
| `fit/som.key`、`fit/som.crt` | 系统和安装程序的 FIT。使用独立的 RSA-4096 密钥对。 |
| `optee/ta-public.pem` | OP-TEE 可信应用公钥。使用 RSA-3072 或 4096，指数为 65537。 |
| `ota/signer.key`、`ota/signer.crt`、`ota/keyring.pem` | RAUC 签名密钥、证书及受信任的证书。 |

SDK 不生成生产密钥。以下是一种创建这些文件的方法，所用参数符合检查要求：

```bash
mkdir -p som-keys/boot som-keys/fit som-keys/optee som-keys/ota
openssl genrsa -out som-keys/boot/custMpk.key 4096
openssl req -new -x509 -key som-keys/boot/custMpk.key -days 3650 \
  -subj "/CN=Core62L boot" -out som-keys/boot/custMpk.crt
openssl genrsa -out som-keys/fit/som.key 4096
openssl req -new -x509 -key som-keys/fit/som.key -days 3650 \
  -subj "/CN=Core62L FIT" -out som-keys/fit/som.crt
openssl genrsa -out som-keys/ota/signer.key 4096
openssl req -new -x509 -key som-keys/ota/signer.key -days 3650 \
  -subj "/CN=Core62L OTA" -out som-keys/ota/signer.crt
cp som-keys/ota/signer.crt som-keys/ota/keyring.pem
openssl genpkey -algorithm RSA -pkeyopt rsa_keygen_bits:3072 \
  -out som-keys/optee/ta.key
openssl pkey -in som-keys/optee/ta.key -pubout \
  -out som-keys/optee/ta-public.pem
```

```bash
chmod 700 som-keys
chmod 600 som-keys/boot/custMpk.key som-keys/fit/som.key \
  som-keys/ota/signer.key som-keys/optee/ta.key
```

检查会强制执行以下规则：

- 不同用途使用不同的密钥。自定义密钥目录或 OTA 信任库中不得包含 TI 公开的开发密钥。
- 启动密钥和 FIT 密钥使用 RSA-4096，指数为 65537。TA 公钥使用 RSA-3072 或 4096。
- 证书必须在有效期内，且每份证书都必须与其私钥匹配。
- 私钥存放在源码树外，文件权限为 0600 或 0400。

此项检查不会验证目录权限。请按上面的命令将密钥目录本身的权限设为 0700。

该工具还提供两个辅助命令。`init-dev` 用于准备一套独立的 TI 开发配置，`init-test` 用于创建彼此独立、有效期为 30 天的测试凭据。生产密钥应离线保存，切勿上传私钥、出厂记录或完整的构建输出目录。

#### 使用自己的密钥构建 {#core62l-low-level-development-secure-boot--build-with-your-own-keys}

设置 `KEYS` 后，构建过程使用你的启动密钥为启动链签名，使用 `fit/som.*` 为 FIT 签名。RAUC 信任 `ota/keyring.pem` 中的证书。修改密钥会影响整个启动链，因此需要使用新的 `OUT` 执行完整构建：

```bash
export PATH="/usr/bin:/bin:/usr/sbin:/sbin:$PATH"
export CROSS_COMPILE="$PWD/out/compiler/arm-gnu-toolchain-15.2.rel1-x86_64-aarch64-none-linux-gnu/bin/aarch64-none-linux-gnu-"
export RAUC="$PWD/out/rauc/bin/rauc"
unset BASE BUILD_DIR FACTORY_RECORD POLICY SDFLASH_LEGACY_PREFIX LOADER_VERSION
export KEYS=/path/to/som-keys
export OUT="$HOME/som-build-keys-01"
export VER=V1.0.1 JOBS=4
bash scripts/build-ab.sh
(cd "$OUT/build/package/images" && sha256sum -c SHA256SUMS)
```

显式指定 `KEYS` 目录后，构建过程会直接使用该目录，不会回退到 TI 开发配置。未设置 `KEYS` 时，构建过程使用 TI 开发配置，并要求版本号为不带后缀的 `VX.Y.Z` 或 `VX.Y.Z-devN`。

##### 在板卡上安装 {#core62l-low-level-development-secure-boot--install-it-on-a-board}

运行默认密钥签名的出厂固件时，板卡会拒绝你的安装卡。U-Boot 会输出 `SDFLASH card not used`，然后继续从 eMMC 启动。用你的更新包执行常规更新也会被拒绝，因为两个槽位共用一个引导程序，该程序会检查 FIT 密钥。请改用 J10 上的启动模式跳线安装自行构建的固件，步骤见[从源码构建中的“将自行构建的固件写入板卡”](#core62l-low-level-development-build-from-source)。

#### 使用 eFuse 锁定设备 {#core62l-low-level-development-secure-boot--lock-the-device-with-efuses}

!!! danger "危险"

    烧写 eFuse 是不可逆操作。错误的密钥哈希值会导致板卡永久无法启动。执行任何锁定操作前，请在专用样板上验证供电、复位、设备类型和恢复流程。

    安装用于出厂初始化的固件后，板卡会自行锁定。它会确认新槽位、重启并烧写熔丝，期间不会提示用户确认。同一次构建生成的所有安装卡和更新包都包含熔丝记录，安装到哪块板卡就会锁定哪块板卡。请单独标记并存放这些卡和文件，切勿随意转交他人。


标准构建默认禁用出厂初始化。启用该功能需要单独审批、专门执行一次完整构建，并提供非测试密钥和外部出厂记录。TI 开发配置和有效期为 30 天的测试凭据均不能用于出厂初始化。

构建前请准备：

**1.** 按上一节说明准备自己的固件密钥。构建过程和引导程序都会拒绝 TI 公开的开发密钥。
**2.** 准备 `configs/security.toml` 的本地副本，配置 `[provision] enabled = true`，再通过 `POLICY` 将副本传给构建流程。
**3.** 准备出厂记录，即与你的启动密钥对应的 keywriter-lite 数据。将它保存为不超过 12 KiB 的外部文件，通过 `FACTORY_RECORD` 传入。SDK 会将其原样嵌入，名称为 `EFUSE.BIN`。SDK 不生成这份数据。请使用 TI 的 keywriter 工具为你的启动密钥创建数据，使用前请向映翰通技术支持确认具体工具和操作流程。

单独执行一次完整构建，生成用于出厂初始化的固件：

```bash
unset BASE BUILD_DIR FACTORY_RECORD POLICY SDFLASH_LEGACY_PREFIX LOADER_VERSION
export KEYS=/path/to/som-keys
export POLICY=/path/to/security.toml
export FACTORY_RECORD=/path/to/efuse.bin
export OUT="$HOME/som-build-lock-01"
export VER=V1.0.1 JOBS=4
bash scripts/build-ab.sh
```

使用 `[provision] enabled = true` 时，构建过程会启用 U-Boot 中的熔丝命令（`CONFIG_SOM_PROVISION`），将 `PROVISION=1` 和 `FACTORY_SHA256=<record digest>` 写入系统策略，将 `EFUSE.BIN` 放入 `loader` 分区，并将 `EFUSE_REQ=2` 写入启动环境。构建过程会先检查记录。该记录必须是包含 SMPKH 的 keywriter-lite 数据，且其中的密钥哈希值必须与本次构建中用于签署 `tiboot3.bin` 的密钥匹配。如果不匹配，构建会停止并输出原因，例如 `EFUSE.BIN holds key ..., the loader is signed with key ...`。TI 默认密钥一律会被拒绝。禁用出厂初始化的标准构建不得包含任何出厂初始化代码，否则构建会失败。

##### 板卡上的执行过程 {#core62l-low-level-development-secure-boot--what-happens-on-the-board}

| `EFUSE_REQ` | 含义 |
| --- | --- |
| `0` | 未发出请求。 |
| `1` | 下次从已确认的槽位启动时，U-Boot 会烧写熔丝。 |
| `2` | 随此固件安装。首次启动得到确认后，板卡会再次检查记录，将请求设为 `1`，然后自行重启。安装其他更新或执行回滚会撤销该请求。 |

U-Boot 只有在本次启动中完成自身检查后才会烧写熔丝。它会重新验证 keywriter-lite 数据，将密钥与正在运行的 `tiboot3.bin` 比对，并拒绝私钥已公开的 TI 默认密钥。任何一项检查失败，设备都不会烧写熔丝，并保持未锁定状态。如果尝试烧写后板卡无法关闭编程电源（VPP），它会停止运行、输出 `startup: cannot disable VPP; waiting for reset` 并等待复位。

只有策略允许出厂初始化的固件才会接受同一次构建生成的更新包，其他固件都会拒绝该更新包。请参阅上面的*板卡上的执行过程*以及本节开头的危险提示。

##### 撤销请求 {#core62l-low-level-development-secure-boot--withdraw-a-request}

**在开发板上执行**

```bash
sudo efuse cancel
```

只要 U-Boot 尚未烧写熔丝，就可以用 `sudo efuse cancel` 撤销请求。该命令将请求重置为 `0`，并将撤销操作写入审计日志。可撤销的时间很短。请求为 `1` 时，下次从已确认的槽位启动就会烧写熔丝。请求为 `2` 时，板卡会自行将请求设为待执行状态并重启。烧写后没有任何命令可以撤销该操作。

##### 查看结果 {#core62l-low-level-development-secure-boot--see-the-result}

每一步之后都要运行 `sudo efuse show`，输出内容和可能的结果见下方的*在板卡上检查状态*。烧写成功后，`Result:` 显示 `ok`。烧写失败时则显示错误，例如 `err:key-mismatch`（记录与当前运行的引导程序不匹配）或 `err:default-key`（记录含 TI 默认密钥）。`efuse show` 也可能报告 `EFUSE.BIN: unusable: ...` 并说明原因。

!!! note "说明"

    此流程尚未在板卡上测试。请先在样板上试验。


#### 更新已部署系统的密钥 {#core62l-low-level-development-secure-boot--update-keys-on-systems-in-the-field}

- **RAUC（更新包密钥）**：先发布一个使用旧密钥签名、同时信任新旧两份证书的更新包。在移除旧证书之前，请验证新签名和回滚行为。
- **FIT 密钥**：两个槽位共用一个引导程序，因此常规更新会拒绝不同的 FIT 公钥。
- **启动信任根**：已锁定的设备始终需要使用烧入芯片的密钥。

#### 在板卡上检查状态 {#core62l-low-level-development-secure-boot--check-the-state-on-the-board}

引导程序将设备类型传给内核。全新出厂的板卡报告 `HS-FS`（未锁定），已锁定的设备报告 `HS-SE`：

**在开发板上执行**

```bash
cat /proc/cmdline
```

**输出示例**

```text
console=ttyS0,115200n8 rauc.slot=A som.bootdev=mmc0 som.device_type=HS-FS gpt
```

串口控制台的 U-Boot 起始信息中也会出现同样的值，例如 `SoC:   AM62LX SR1.1 HS-FS`。

`sudo efuse show` 会报告锁定状态、引导程序密钥、熔丝记录、待处理的请求和 U-Boot 上一次尝试的结果：

**在开发板上执行**

```bash
sudo efuse show
```

**输出示例**

```text
Device:    HS-FS, not locked
Loader:    signed with key 1f6002b07cd9b0b7 (TI default key: cannot be locked)
EFUSE.BIN: none
Request:   none
Result:    none (last attempt by U-Boot)
```

| 输出行 | 含义 |
| --- | --- |
| `Device:` | `HS-FS, not locked` 或 `HS-SE, locked`。 |
| `Loader:` | `tiboot3.bin` 的密钥哈希值，该文件位于 `loader` 分区。官方镜像使用 TI 默认密钥签名，该密钥不能用于锁定板卡。 |
| `EFUSE.BIN:` | `loader` 分区中的熔丝记录，或 `none`。 |
| `Request:` | `none`，或上文 `EFUSE_REQ` 表中所列的待执行烧写请求。 |
| `Result:` | 烧写成功时显示 `ok`，否则显示错误，例如 `err:key-mismatch` 或 `err:default-key`。 |

可通过以下只读命令查看当前策略：

**在开发板上执行**

```bash
sudo somctl security
sudo somctl audit
```

`somctl security` 显示系统正在执行的策略，最后一行是板卡信任的更新证书的 SHA-256 指纹。`somctl audit` 显示登录、账户锁定、sudo 和 su 等访问事件。

### 板卡检查 {#core62l-low-level-development-board-checks}

拿到新的 Core62L-EVM 后，可按以下步骤确认系统是否正常运行。所有命令都只读取信息，可通过 SSH 或串口控制台执行。下列输出来自一块运行 V1.0.0 固件且工作正常的 Core62L-EVM。

#### 检查版本 {#core62l-low-level-development-board-checks--check-the-version}

**在开发板上执行**

```bash
cat /etc/som-release
```

**输出示例**

```text
SOM_PRODUCT=Core62L
SOM_VERSION=V1.0.0
```

**在开发板上执行**

```bash
uname -srmo
```

内核版本、构建时间及 `som-release` 各行输出的含义见[使用 Core OS](#core62l-core-os-using-core-os)。

确认板卡报告的型号为 EVM 底板：

**在开发板上执行**

```bash
cat /proc/device-tree/model
```

**输出示例**

```text
InHand Core62L on Core62L-EVM
```

#### 检查更新槽位 {#core62l-low-level-development-board-checks--check-the-update-slots}

**在开发板上执行**

```bash
rauc status
```

**输出示例**

```text
Booted from: rootfs.0 (A)
```

各槽位状态的读法，以及全新安装后 B 槽显示 `bad` 的原因，见[系统更新](#core62l-system-configuration-system-updates)。

#### 检查内存和存储 {#core62l-low-level-development-board-checks--check-memory-and-storage}

**在开发板上执行**

```bash
free -h
```

**输出示例**

```text
               total        used        free      shared  buff/cache   available
Mem:           959Mi       128Mi       653Mi       1.2Mi       194Mi       831Mi
Swap:             0B          0B          0B
```

使用 `lsblk -o NAME,SIZE,TYPE,FSTYPE,MOUNTPOINT` 列出块设备。eMMC 显示为容量为 7.3 G 的磁盘。完整分区表见[存储与启动](#core62l-system-configuration-storage-and-boot)。

只读根文件系统的使用率始终显示为 100%，属于正常现象。可写数据存放在 `/userdata`：

**在开发板上执行**

```bash
df -h /userdata
```

**输出示例**

```text
Filesystem          Size  Used Avail Use% Mounted on
/dev/mmcblk0p8      6.2G   19M  5.9G   1% /userdata
```

#### 检查网络 {#core62l-low-level-development-board-checks--check-the-network}

使用 `ip -br address` 列出网络接口。第一个以太网口显示通过 DHCP 获取的地址：

**输出示例**

```text
end0             UP             192.0.2.97/24 fe80::200:5eff:fe00:5301/64
```

完整列表及各项含义见[网络中的“检查连接”](#core62l-core-os-network)。

`end0` 为第一个以太网口，通过 DHCP 获取地址。`end1` 为第二个以太网口，使用固定地址。`can0`、`can1` 和 `wlan0` 在配置前保持 `DOWN` 状态。

#### 检查温度 {#core62l-low-level-development-board-checks--check-the-temperature}

读取 SoC 温度的命令以及读数含义见[供电与散热](#core62l-hardware-development-power-and-thermal)。

#### 检查启动失败的服务 {#core62l-low-level-development-board-checks--check-for-failed-services}

**在开发板上执行**

```bash
systemctl --failed --no-pager
```

**输出示例**

```text
  UNIT LOAD ACTIVE SUB DESCRIPTION

0 loaded units listed.
```

如果显示已加载的单元数为零，说明所有服务正常。部署板卡前，请检查并处理列表中的所有单元。

带注释的终端示例展示了上述只读检查，见[使用 Core OS](#core62l-core-os-using-core-os)。

#### 接口检查 {#core62l-low-level-development-board-checks--interface-checks}

上述命令可确认系统是否检测到接口。要确认实际接线后接口能否正常工作，还需进一步测试。对于 CAN、RS-485、USB、显示和音频接口，请先接好设备，再对相应接口进行测试：

- CAN：`ip -details link show type can` 列出 `can0` 和 `can1`。配置前，两者都显示 `can state STOPPED`。详见[硬件接口](#core62l-hardware-development-hardware-interfaces)。
- I2C：`i2cdetect -l` 列出总线。EVM 上的总线为 `i2c-0` 到 `i2c-3`。
- 显示：`grep -Hs . /sys/class/drm/*/status` 列出 LVDS 连接器。只要加载了显示驱动程序，即使未接面板，状态行也会显示 `connected`，因此无法据此判断面板是否已连接。请直接查看面板上是否有图像。详见[显示与音频](#core62l-core-os-display-and-audio)。
- 音频：`cat /proc/asound/cards` 列出 `Core62L-EVM` 声卡。
- 串口：系统会创建 `ttyS0` 到 `ttyS11`（`ttyS7` 除外），以及蜂窝通信模块的 `ttyUSB0` 到 `ttyUSB5` 端口。只有 `ttyS0`、`ttyS1` 和 `ttyS4` 连接了实际硬件，`ttyS7` 由蓝牙模块使用。包含连接器信息的完整列表见[硬件接口](#core62l-hardware-development-hardware-interfaces)。

#### 申请技术支持时需提供的信息 {#core62l-low-level-development-board-checks--what-to-include-in-a-support-request}

就板卡问题联系技术支持时，请提供以下信息：

**1.** `cat /etc/som-release` 和 `rauc status` 的输出。
**2.** `systemctl --failed --no-pager` 的输出。
**3.** 从上电到出现故障的串口控制台日志。
**4.** 连接到板卡的设备以及预期现象。

## 配件 {#core62l-accessories}

Core62L-EVK 评估套件中的 Core62L 核心板已安装在 Core62L-EVM 底板上。本页列出套件内容和可以添加的配件。底板设计相关信息见最后一节。

### 套件内容 {#core62l-accessories--in-the-kit}

套件包含 Core62L 核心板和 Core62L-EVM 底板。底板的连接器、电源输入和各类接口见[概述与规格](#core62l-hardware-development-overview)。尺寸和连接器料号见[机械结构](#core62l-hardware-development-mechanical)。

使用该套件还需要与直流插座匹配的 12 V 直流电源、信号电平为 3.3 V 的 USB 转串口适配器、三根跳线、网线和支持 DHCP 的路由器。详见[快速入门](#core62l-getting-started)。

底板照片见[概述与规格](#core62l-hardware-development-overview)。

### 可添加的配件 {#core62l-accessories--accessories-you-can-add}

各项均说明了开发板上已检查的内容。“仅检测到”表示系统识别到了设备，未测试实际功能。测试范围见 [Core62L 兼容性清单](#core62l-application-deployment-works-with)。

| 配件 | 连接器 | 检查结果 |
| --- | --- | --- |
| 带 I2C 触摸功能的 1024 × 600 LVDS 屏幕 | 40 针 FPC（J11） | 仅检测到。显示驱动已加载，并创建了帧缓冲区。未测试画面渲染和触摸。即使未连接屏幕，连接器状态也始终显示为 `connected`。请直接查看屏幕是否有画面。 |
| Wi-Fi 和蓝牙（RTL8821CS） | 板载模块 | 仅检测到。SDIO 接口和蓝牙 HCI UART 已注册。检查期间未建立连接。 |
| 4G 蜂窝通信模块，EC200M / EC200S / EC200G | Mini PCIe 插槽 | 仅检测到。系统识别到 USB 蜂窝通信模块，并将其注册为 `ttyUSB0` 至 `ttyUSB5`。未测试数据连接。 |
| 带麦克风的耳机 | 3.5 mm 插孔（J12） | 仅检测到。系统列出采用 TLV320AIC3106 编解码器的 `Core62L-EVM` 声卡。未测试音频播放和录音。 |
| CR1220 电池 | RTC 电池座 | 开发板提供电池座，RTC 显示为 `rtc0`。 |

!!! warning "警告"

    Mini PCIe 插槽的供电电压约为 3.8 V，高于多数 Mini PCIe 卡所需的标准 3.3 V。请仅使用支持约 3.8 V 供电的通信模块，标准卡可能因电压过高而损坏。


除上文列出的套件内容外，系统不附带天线、天线转接器或其他线缆。

评估板连接器概览见[硬件接口](#core62l-hardware-development-hardware-interfaces)。

### 自行设计底板 {#core62l-accessories--build-your-own-carrier-board}

Core62L 是一款核心板。可以自行设计底板来替代评估板。核心板连接器、与之配套的底板连接器、核心板供电、安装孔和板卡尺寸见[机械结构](#core62l-hardware-development-mechanical)。

不同接口共用引脚，无法同时使用所有接口。请根据[资源下载](#core62l-resource-download) 中的引脚定义文档规划引脚用途，并按[定制 SDK](#core62l-low-level-development-customize) 中的说明适配设备树。评估板原理图见[原理图](#core62l-hardware-development-schematics)。仅有驱动或服务正在运行，无法证明接口能正常工作。请逐一测试底板上需使用的接口。

## 常见问题解答 {#core62l-faq}

本页简要回答常见问题。每个回答都附有链接，点击可查看完整操作步骤。

### 有默认密码吗？ {#core62l-faq--is-there-a-default-password}

有。初始账号为 `debian`，初始密码见[官方首次登录说明](https://developer.inhand.com/docs/core62l/getting-started/first-boot/)。通过串口控制台或 SSH 登录后，系统会要求设置新密码。密码至少需要 12 个字符，并且至少涵盖小写字母、大写字母、数字和符号中的三类。root 账号保持锁定。由于初始密码是公开的，请在直连或可信网络环境下完成首次登录。请参阅[首次启动](#core62l-getting-started-first-boot)和[用户与安全设置](#core62l-core-os-users-and-security)。

### 如何安装或恢复系统？ {#core62l-faq--how-do-i-install-or-restore-the-system}

将 `Core62L-SDFLASH` 安装镜像写入 microSD 卡，插卡启动板卡。安装程序会核验板卡、写入目标和待写入的数据，然后写入 eMMC。卡片仅用于安装，系统始终从 eMMC 运行，日常使用时不能从卡片运行系统。

板卡启动烧录程序的方式取决于 eMMC 中的内容。如果 eMMC 中装有本产品的 A/B 引导程序，U-Boot 就会检查卡片并启动烧录程序。如果 eMMC 为空，启动 ROM 会直接从卡片启动，无需跳线。如果其他固件不检查 SD 卡，或者已经更换签名密钥，就需要用跳线帽强制从卡片启动。请参阅[安装操作系统](#core62l-getting-started-install-os)。

!!! warning "警告"

    插着通过验证的 SDFLASH 卡启动板卡时，安装程序会直接擦除 eMMC 用户区，不会提示确认。请先备份数据，并妥善保管安装卡。


### 为什么会看到“low voltage detected, date/time is not reliable until set”？ {#core62l-faq--why-do-i-see-low-voltage-detected-datetime-is-not-reliable-until-set}

实时时钟曾经断电或从未设置过。请将板卡接入网络并等待时间同步。如果断电后重新上电又出现该信息，请检查 RTC 备用电源。Core62L-EVM 配有 CR1220 电池座。请参阅[看门狗与实时时钟](#core62l-system-configuration-watchdog-and-rtc)。

### 为什么板卡会输出“Use random MAC address”？ {#core62l-faq--why-does-the-board-print-use-random-mac-address}

板卡没有出厂身份记录。第一个以太网接口使用 SoC 中存储的地址，第二个接口在每次启动时获得一个随机地址。即使缺少有效记录，板卡仍可正常启动。请参阅[网络](#core62l-core-os-network)。

### 能同时使用所有接口吗？ {#core62l-faq--can-i-use-all-interfaces-at-the-same-time}

不能。核心板上的接口共用引脚，无法全部同时使用。设计底板前请先检查引脚复用表。请参阅[硬件接口](#core62l-hardware-development-hardware-interfaces)。

### 能不使用 sudo 运行 Docker 吗？ {#core62l-faq--can-i-run-docker-without-sudo}

系统预装了 Docker，首次使用时会启动。如果已有容器，Docker 会在开机后启动。你的用户账号未加入 `docker` 组，因此与 Docker 守护进程通信的命令需要使用 sudo。读取日志以及使用串口、GPIO、I2C 和 SPI 设备无需 sudo。请参阅[容器](#core62l-application-deployment-containers)。

### 为什么 B 槽显示“boot status: bad”？ {#core62l-faq--why-does-slot-b-show-boot-status-bad}

全新安装后出现此状态是正常的。A 槽是已确认的系统，B 槽在首次更新前保持为空。可使用 `sudo rauc status` 检查各槽状态。请参阅[系统更新](#core62l-system-configuration-system-updates)。

### 能安装较旧版本的固件吗？ {#core62l-faq--can-i-install-an-older-firmware-version}

默认更新策略拒绝安装版本低于当前运行版本的固件。SDFLASH 安装程序不受此限制，但会擦除 eMMC。请参阅[系统更新](#core62l-system-configuration-system-updates)。

### Core62L 支持双核 AM62L32 吗？ {#core62l-faq--does-the-core62l-work-with-the-dual-core-am62l32}

不支持。SDK 面向配有单个 Arm Cortex-A53 内核的 AM62L31。虽然存在实验性的双核配置，但尚不能据此认定其兼容 AM62L32。请查阅各 SDK 版本的发行说明，确认支持的硬件范围。请参阅[获取 SDK](#core62l-low-level-development-get-the-sdk)。

### 支持哪些蜂窝通信模块？ {#core62l-faq--which-cellular-modems-are-supported}

系统支持 EC200M、EC200S 和 EC200G USB 通信模块。受支持的模块装入 SIM 卡后会自动拨号，APN 根据 SIM 卡所属运营商确定。系统优先使用以太网。请参阅[网络](#core62l-core-os-network)。

## 资源下载 {#core62l-resource-download}

### 硬件资料 {#core62l-resource-download--hardware-files}

| 资料 | 文件 |
| --- | --- |
| 核心板规格书 | [Core62L_datasheet_V1.0-20261222.pdf](https://developer.inhand.com/docs/downloads/hardware/core62l/Core62L_datasheet_V1.0-20261222.pdf) |
| 用户手册（英文 PDF） | [Core62L_user_manual_V1.0.1-20261228.pdf](https://developer.inhand.com/docs/downloads/hardware/core62l/Core62L_user_manual_V1.0.1-20261228.pdf) |
| 核心板引脚定义 | [Core62L_pinout_V1.0-20261222.pdf](https://developer.inhand.com/docs/downloads/hardware/core62l/Core62L_pinout_V1.0-20261222.pdf) |
| 核心板机械尺寸图（2D） | [Core62L_mechanical_drawing_V1.0-20261215.pdf](https://developer.inhand.com/docs/downloads/hardware/core62l/Core62L_mechanical_drawing_V1.0-20261215.pdf) |
| 核心板机械尺寸图（DXF） | [Core62L_2d_dxf_V1.0-20261224.dxf](https://developer.inhand.com/docs/downloads/hardware/core62l/Core62L_2d_dxf_V1.0-20261224.dxf) |
| 评估板原理图 | [Core62L_evm_schematic_V1.0-20261215.pdf](https://developer.inhand.com/docs/downloads/hardware/core62l/Core62L_evm_schematic_V1.0-20261215.pdf) |
| 评估板引脚定义 | [Core62L_evm_pinout_V1.0-20261222.pdf](https://developer.inhand.com/docs/downloads/hardware/core62l/Core62L_evm_pinout_V1.0-20261222.pdf) |
| 评估板机械尺寸图（2D） | [Core62L_evm_mechanical_drawing_V1.0-20261216.pdf](https://developer.inhand.com/docs/downloads/hardware/core62l/Core62L_evm_mechanical_drawing_V1.0-20261216.pdf) |
| 评估板机械尺寸图（DXF） | [Core62L_evm_2d_dxf_V1.0-20261215.zip](https://developer.inhand.com/docs/downloads/hardware/core62l/Core62L_evm_2d_dxf_V1.0-20261215.zip) |
| 评估板三维模型（STEP） | [Core62L_evm_3d_model_V1.0-20261216.stp.zip](https://developer.inhand.com/docs/downloads/hardware/core62l/Core62L_evm_3d_model_V1.0-20261216.stp.zip) |
| 评估板元件位号图 | [Core62L_evm_component_placement_V1.0-20261215.pdf](https://developer.inhand.com/docs/downloads/hardware/core62l/Core62L_evm_component_placement_V1.0-20261215.pdf) |

各文件的 SHA-256 见 [SHA256SUMS.txt](https://developer.inhand.com/docs/downloads/hardware/core62l/SHA256SUMS.txt)。可用 `sha256sum -c SHA256SUMS.txt --ignore-missing` 校验下载文件。已撤回版本不列出。

### 软件与源码 {#core62l-resource-download--software-and-source}

**从 SD 卡安装系统到 eMMC（SDFLASH）** · [V1.0.0](https://developer.inhand.com/software/#os-images)

!!! warning "警告"

    从此卡启动将自动擦除 eMMC 用户区。请先备份数据。公开镜像仅供评估和开发，出货前请改用量产密钥。


- [Core62L-SDFLASH-V1.0.1-20261225.img.xz](https://github.com/inhandnet/Core62L/releases/download/V1.0.1/Core62L-SDFLASH-V1.0.1-20261225.img.xz)
- [SHA256SUMS](https://github.com/inhandnet/Core62L/releases/download/V1.0.1/SHA256SUMS)
- [发行说明和全部附件（Release notes and all assets）](https://github.com/inhandnet/Core62L/releases/tag/V1.0.1)
- [源代码（SDK、BSP）](https://github.com/inhandnet/Core62L)
- [认证状态和文件](https://developer.inhand.com/hardware/#certifications)

### 发行说明 {#core62l-resource-download-release-notes}

- [GitHub 上的 Core62L 全部版本](https://github.com/inhandnet/Core62L/releases)
- [本版网站收录的最新版本](https://github.com/inhandnet/Core62L/releases/tag/V1.0.1)

### 版本对照表 {#core62l-resource-download-version-map}

本页列出 Core62L SDK V1.0.1 发行版中各组件的版本，并介绍如何在板卡上读取实际运行的版本。

V1.0.1（2026-12-25）是在 V1.0.0 基础上发布的小幅更新。该版本新增了对 exFAT 的支持，并修复了一项访问审计问题。内核、U-Boot、TF-A 和 OP-TEE 的版本均未变更。

#### 本次发布的组件版本 {#core62l-resource-download-version-map--versions-in-this-release}

| 组件 | 版本 |
| --- | --- |
| SDK 发行版 | V1.0.1（Git 标签 `V1.0.1`） |
| Linux 内核 | 6.18.38，TI Linux RT |
| 引导程序 | U-Boot 2026.01（`2026.01-core62l-1.0.0`） |
| 可信固件 | TF-A 2.14、OP-TEE 4.10 |
| 根文件系统 | Debian 13（trixie），arm64 |
| 容器 | Docker 26.1.5+dfsg1、Docker Compose 2.26.1-4 |
| 更新框架 | RAUC |
| 构建工具链 | 适用于 AArch64 的 Arm GNU Toolchain 15.2.Rel1 |
| 构建主机 | Ubuntu 24.04 LTS（x86_64） |

板卡上的 BL1 和 BL31 均在串口控制台报告版本 2.14.0，见下方启动输出。

固件版本与发布文件名和 `/etc/som-release` 一致。U-Boot 的版本后缀由 `LOADER_VERSION` 设置决定，默认为 `1.0.0`。发布文件的文件名也带有相同的版本号，例如 `Core62L-SDFLASH-V1.0.1-20261225.img.xz`。可在[软件与镜像](https://developer.inhand.com/software/)页面下载发布文件。

#### 在板卡上查看版本 {#core62l-resource-download-version-map--check-the-versions-on-the-board}

在板卡上执行以下命令，读取实际运行的版本：

**在开发板上执行**

```bash
head -n 30 /etc/*-release
uname -srmo
docker --version
docker compose version
```

以下输出采集自运行 V1.0.0 固件的板卡。运行 V1.0.1 的板卡会报告 `SOM_VERSION=V1.0.1`。这里显示的 V1.0.0 构建时间属于该 V1.0.0 板卡。

发行信息文件显示产品、固件版本、构建时间和 Debian 版本：

**输出示例**

```text
==> /etc/os-release <==
PRETTY_NAME="Debian GNU/Linux 13 (trixie)"
NAME="Debian GNU/Linux"
VERSION_ID="13"
VERSION="13 (trixie)"
VERSION_CODENAME=trixie
DEBIAN_VERSION_FULL=13.8
ID=debian
HOME_URL="https://www.debian.org/"
SUPPORT_URL="https://www.debian.org/support"
BUG_REPORT_URL="https://bugs.debian.org/"

==> /etc/som-release <==
SOM_PRODUCT=Core62L
SOM_VERSION=V1.0.0
SOM_BUILD_TIME=2026-12-23T03:25:49Z
SOM_LAYOUT=ab1
```

内核报告的信息如下：

**输出示例**

```text
Linux 6.18.38-core62l aarch64 GNU/Linux
```

容器工具报告的版本如下：

**输出示例**

```text
Docker version 26.1.5+dfsg1, build a72d7cd
Docker Compose version 2.26.1-4
```

#### 检查引导程序和活动槽位 {#core62l-resource-download-version-map--check-the-bootloader-and-the-active-slot}

串口控制台输出的前几行显示可信固件和 U-Boot 版本，例如：

**输出示例**

```text
NOTICE:  BL1: v2.14.0(release):12.01.00.05
U-Boot SPL 2026.01-core62l-1.0.0 (Dec 23 2026 - 03:25:49 +0000)
```

本例来自运行 V1.0.0 的板卡。V1.0.1 使用的引导程序版本与之相同。

完整启动日志见[存储与启动](#core62l-system-configuration-storage-and-boot)。连接设置见[串口控制台](#core62l-low-level-development-serial-console)。

要查看当前使用的 A/B 槽位及其状态，请执行：

**在开发板上执行**

```bash
sudo rauc status
```

全新安装后，输出中会显示 `Booted from: rootfs.0 (A)`，A 槽显示 `boot status: good`。B 槽显示 `boot status: bad`，因为它在首次更新前为空。详见[系统更新](#core62l-system-configuration-system-updates)。
