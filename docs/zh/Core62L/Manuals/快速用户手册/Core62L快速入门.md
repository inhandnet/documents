# Core62L 快速入门 {#core62l-document}

Core62L · Core62L-EVM · 固件 V1.0.1 · 文档修订版 V1.0

[Core62L 用户手册](../用户手册/Core62L用户手册_V1.0.md)

## 快速入门 {#core62l-getting-started}

本节介绍从拆开 Core62L-EVK 包装到系统投入运行的全过程。先准备硬件，将 Debian 13 安装到 eMMC，然后首次设置密码并登录。请按页面顺序操作。

- [准备工作](#core62l-getting-started-preparation)
- [安装操作系统](#core62l-getting-started-install-os)
- [首次启动](#core62l-getting-started-first-boot)
- [后续步骤](#core62l-getting-started-next-steps)

## 准备工作 {#core62l-getting-started-preparation}

本页列出设置 Core62L-EVK 前需要准备的物品。套件中的 Core62L 核心板已安装在 Core62L-EVM 评估板上。

### 必备物品 {#core62l-getting-started-preparation--required-items}

| 物品 | 说明 |
| --- | --- |
| Core62L-EVK | 装有 Core62L 核心板的 Core62L-EVM 评估板 |
| 12 V 直流电源 | 插头应与 EVM 上的直流电源插座 J5 匹配 |
| USB 转串口适配器 | 信号电平为 3.3 V。请勿使用 RS-232 适配器或 5 V 信号。 |
| 3 根跳线 | 用于连接串口控制台 |
| 网线 | 还需准备一台能通过 DHCP 分配地址的路由器 |
| 计算机 | 配有串口终端和 SSH 客户端 |
| microSD 卡 | 仅在安装或恢复操作系统时需要。请参阅[选择存储卡](#core62l-getting-started-preparation--choosing-a-card)。 |

### 连接与访问 {#core62l-getting-started-preparation--connections-and-access}

板卡在首次启动时自动完成初始化，无需连接串口控制台，也无需重启。初始账号为 `debian`，初始密码见[官方首次登录说明](https://developer.inhand.com/docs/core62l/getting-started/first-boot/)。首次登录时，系统会要求设置新密码。请参阅[首次启动](#core62l-getting-started-first-boot)。

| 方式 | 适用情况 | 说明 |
| --- | --- | --- |
| 串口控制台 | 推荐使用，可查看安装程序和启动信息。通过 SSH 登录时无需连接串口控制台。 | 将 USB 转串口适配器接到 3 针排针 J3。串口参数为 115200 波特、8 个数据位、无校验、1 个停止位（8N1），关闭流控。接线方法见[首次启动](#core62l-getting-started-first-boot)。 |
| SSH | 首次登录即可使用。请用初始密码登录，并按提示修改密码。 | 用户名为 `debian`。第一个以太网接口通过 DHCP 获取地址。第二个以太网接口的固定地址为 `192.168.4.100`，可用网线直连计算机。 |

### 可选配件 {#core62l-getting-started-preparation--optional-accessories}

仅在需要使用相应功能时准备以下配件。

| 配件 | 说明 |
| --- | --- |
| RTC 电池 | 将 CR1220 电池装入电池座，板卡断电后实时时钟仍可运行。 |
| 显示屏 | 通过 40 针 FPC 排线接到 J11 的 LVDS 显示屏。EVM 支持 1024 × 600 分辨率和 I2C 触控。 |
| 耳麦 | 3.5 mm 耳麦插孔 J12，TLV320AIC3106 音频编解码器 |
| USB 设备 | USB 2.0 Type-A 主机接口 J16 |
| Wi-Fi 天线 | 用于 Wi-Fi 和蓝牙模块。将天线接到 EVM 的射频连接器 J21，通过线缆连接至 CON1。未接天线时，模块可能搜索不到网络。请参阅[网络](https://developer.inhand.com/docs/core62l/core-os/network/)。 |
| 蜂窝天线和 SIM 卡 | 用于 Mini PCIe 插槽中的 4G 模块。天线连接至射频连接器 J22，SIM 卡插入 micro SIM 卡槽 U35。请参阅[网络](https://developer.inhand.com/docs/core62l/core-os/network/)。 |

### 选择存储卡 {#core62l-getting-started-preparation--choosing-a-card}

只有按[安装操作系统](#core62l-getting-started-install-os)中的步骤安装或恢复操作系统时，才需要 microSD 卡。

任何容量不低于 1 GB 的卡都能满足容量要求。安装镜像解压后大小为 228 MiB。

写入安装镜像会擦除整张存储卡，包括此前存放的所有文件。请先备份需要保留的数据。无需格式化存储卡，写入操作会替换卡上的全部内容。

## 安装操作系统 {#core62l-getting-started-install-os}

Core62L 将系统存储在 8 GB eMMC 上。安装或恢复系统时，请先将 SDFLASH 安装程序写入 microSD 卡，再插卡启动板卡。安装程序会将 Debian 13 镜像写入 eMMC。

!!! warning "警告"

    写入镜像会擦除整张 microSD 卡。每次插着 SDFLASH 卡启动板卡时，安装程序还会直接擦除 eMMC 用户区，不会提示确认。请先备份数据，并妥善保管制作好的安装卡。


### 下载镜像 {#core62l-getting-started-install-os--download-the-image}

请下载 `Core62L-SDFLASH-V1.0.1-20261225.img.xz`，文件可在[资源下载页](https://developer.inhand.com/docs/core62l/resource-download/)获取。校验值见同一页面的 `SHA256SUMS` 文件。固件、SDK 和镜像的版本对应关系见[版本对照表](https://developer.inhand.com/docs/core62l/resource-download/version-map/)。V1.0.1（2026-12-25）新增对 exFAT 的支持，并修复了一个访问审计问题。

下载页直接列出了 SDFLASH 镜像和 `SHA256SUMS` 文件。通过 SD 卡安装系统只需 SDFLASH 镜像。如果采用其他烧录方式，需要单独的 eMMC 镜像 `Core62L-BURN-V1.0.1-20261225.img.xz`，请在下载页点击 **Release notes and all assets**（发行说明和全部文件），然后从 GitHub V1.0.1 发行页的 Assets 区域下载。使用 SD 卡安装时无需下载此镜像。

发布的镜像使用芯片厂商公开的开发密钥签名，供评估和开发使用。产品出货前，请使用自己的签名密钥构建镜像，具体步骤见[安全启动与签名密钥](https://developer.inhand.com/docs/core62l/low-level-development/secure-boot/)。

### 校验下载的文件 {#core62l-getting-started-install-os--check-the-download}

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

### 使用 Armbian Imager 写入镜像 {#core62l-getting-started-install-os--write-the-image-with-armbian-imager}

推荐使用此方法。请从 [imager.armbian.com](https://imager.armbian.com/) 下载并安装 Armbian Imager。计算机还需要配备 microSD 读卡器。

**1.** 打开 Armbian Imager，点击左下角的 **Use Custom Image**（使用自定义镜像）。选择下载的镜像文件，然后点击 **Open**（打开）。

![在 Armbian Imager 中点击 Use Custom Image 并选择镜像文件](images/armbian-imager-1-select-the-image-c651.webp)

**2.** 在存储设备列表中选择 microSD 卡。核对设备名称和容量，以免误擦其他驱动器。

![在 Armbian Imager 中选择 microSD 卡](images/armbian-imager-2-select-the-card-c2f1.webp)

**3.** 核对 **Confirm Selection**（确认选择）下方的摘要，然后点击 **Erase & Flash**（擦除并写入）。写入和校验镜像期间，请保持卡片连接。出现 **Flash complete!**（写入完成）后，点击 **Done**（完成）。

![使用 Armbian Imager 写入镜像并等待完成](images/armbian-imager-3-write-the-card-7f72.webp)

**4.** 从读卡器中取出卡片。

### 在 Linux 命令行中写入镜像 {#core62l-getting-started-install-os--write-the-image-from-the-linux-command-line}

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

### 可选操作：修改卡上的设置 {#core62l-getting-started-install-os--optional-change-the-settings-on-the-card}

卡的根目录中已有一个 `sysconfig.txt` 文件。写入完成后，重新插入卡片，在计算机上打开 `SDFLASH` 驱动器，用文本编辑器打开并修改已有的 `sysconfig.txt` 文件。保留原文件名，然后安全弹出卡片。

可设置的项目包括 `user_name`、`user_password`、`user_ssh_key`（一条 OpenSSH 公钥）、`hostname` 和 `timezone`。文件中为每一项都提供了示例。

安装程序会将此文件复制到新系统。首次启动后，系统会删除该文件。卡上仍有一份副本，因此在存放或转交卡片前，请删除卡上的密码。

如果文件中存在错误，系统会忽略整个文件并使用默认设置。错误信息只会显示在串口控制台上。

### 在板卡上安装系统 {#core62l-getting-started-install-os--install-on-the-board}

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

#### 强制从 SD 卡启动 {#core62l-getting-started-install-os--force-a-boot-from-the-sd-card}

只有当 eMMC 运行的其他固件的引导程序不检查 SD 卡，或已更换签名密钥时，才需要使用此方法。eMMC 为空时，板卡会自动从安装卡启动，无需跳线。

**1.** 断开 12 V 电源。
**2.** 在 2 × 20 排针 J10 上，将跳线帽插到标有 B9 的第 15 对引脚上（引脚 29 和 30）。其他跳线帽保持原位。
**3.** 插入 SDFLASH 卡，重新接通电源。串口控制台将依次显示 `Trying to boot from MMC2`、`startup: boot medium SD card (mmc1)` 和 `startup: SDFLASH card; starting the flasher`。
**4.** 按上文所述等待出现 `done:` 所在行，然后**先断开电源**，再取出卡片并拔下跳线帽。
**5.** 重新接通电源。板卡会从 eMMC 启动新系统。

### 检查安装结果 {#core62l-getting-started-install-os--check-the-result}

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

全新安装后，输出中应出现 `Booted from: rootfs.0 (A)`，A 槽显示 `good`。完整输出的含义及 B 槽显示 `bad` 的原因见[系统更新](https://developer.inhand.com/docs/core62l/system-configuration/system-updates/)。

### 安装失败时的排查方法 {#core62l-getting-started-install-os--if-the-installation-fails}

| 现象 | 处理方法 |
| --- | --- |
| 板卡启动了旧系统，始终没有出现烧录程序的相关信息 | 如果板卡已在运行此 A/B 系统，请检查卡片是否插到位，并确认卡中已写入 SDFLASH 镜像。在串口输出中查找 `startup: SDFLASH card; starting the flasher`。如果 eMMC 中运行的是其他固件，且其引导程序不检查 SD 卡，请按[强制从 SD 卡启动](#core62l-getting-started-install-os--force-a-boot-from-the-sd-card)中的说明操作。 |
| 串口输出中出现 `SDFLASH card not used` | 安装程序签名未通过验证，板卡继续从 eMMC 启动。请用下载的镜像重新写卡。 |
| 安装停在含有 `FAILED:` 的一行 | 阅读 `FAILED:` 后面的文字，其中说明了后续操作。如果故障发生在开始擦除之前，eMMC 中的内容未变，可以重试。如果故障发生在擦除之后，eMMC 已被清空，请将镜像写入另一张完好的卡，再重新安装。 |
| 安装在出现 `done:` 之前停止，且未出现含有 `FAILED:` 的一行 | 保持供电。如果板卡曾经断电，请从[在板卡上安装系统](#core62l-getting-started-install-os--install-on-the-board)开始重新操作。 |
| 串口控制台没有输出 | 检查 12 V 电源、RX 和 TX 是否交叉连接、GND 是否接好，以及串口参数是否为 115200、8N1。 |
| 重启后新系统没有启动 | 确认 SDFLASH 卡已从卡槽中取出，再将板卡断电后重新上电。如果安装卡仍插在卡槽中，下次启动时会擦除 eMMC。 |

## 首次启动 {#core62l-getting-started-first-boot}

本页介绍如何首次启动 Core62L-EVK，包括连接板卡、首次登录和设置自己的密码。请备齐[准备工作](#core62l-getting-started-preparation)中列出的物品，包括套件、12 V 电源、带跳线的 USB 转串口适配器、网线和计算机。如果板卡尚未安装系统，请先按[安装操作系统](#core62l-getting-started-install-os)中的步骤操作。

### 连接板卡 {#core62l-getting-started-first-boot--connect-the-board}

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

### 上电 {#core62l-getting-started-first-boot--power-on}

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

### 首次设置密码 {#core62l-getting-started-first-boot--set-the-first-password}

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


### 登录 {#core62l-getting-started-first-boot--log-in}

#### 通过串口控制台登录 {#core62l-getting-started-first-boot--on-the-serial-console}

在 `core62l login:` 提示符后输入 `debian` 和密码，即可以 `debian@core62l` 身份进入 shell。首次登录时，须先按上文所述修改密码。

#### 通过 SSH 登录 {#core62l-getting-started-first-boot--with-ssh}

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

#### 没有路由器时登录 {#core62l-getting-started-first-boot--without-a-router}

第二个以太网接口的固定地址为 `192.168.4.100/24`。用网线将它直接连接到计算机，将计算机的 IP 地址设为 `192.168.4.10`，子网掩码设为 `255.255.255.0`，然后执行以下命令。

```bash
ssh debian@192.168.4.100
```

### 检查配置 {#core62l-getting-started-first-boot--check-your-setup}

检查固件版本。

**在开发板上执行**

```bash
cat /etc/som-release
```

V1.0.0 的输出为 `SOM_VERSION=V1.0.0`。完整输出见[使用 Core OS](https://developer.inhand.com/docs/core62l/core-os/using-core-os/#identify-the-software)。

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

全新安装后，输出中会出现 `Booted from: rootfs.0 (A)`，A 槽显示 `good`。输出的含义及新板卡上 B 槽显示 `bad` 的原因见[系统更新](https://developer.inhand.com/docs/core62l/system-configuration/system-updates/)。

更多状态检查命令和完整输出见[板卡检查](https://developer.inhand.com/docs/core62l/low-level-development/board-checks/)。

### 故障排查 {#core62l-getting-started-first-boot--if-something-goes-wrong}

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

### 后续步骤 {#core62l-getting-started-first-boot--next-steps}

- 按[硬件接口指南](https://developer.inhand.com/docs/core62l/hardware-development/hardware-interfaces/)尝试使用板卡上的各个接口。
- 按[网络](https://developer.inhand.com/docs/core62l/core-os/network/)中的说明配置网络。
- 使用 [Core62L SDK](https://github.com/inhandnet/Core62L) 构建自己的镜像。

## 后续步骤 {#core62l-getting-started-next-steps}

现在，Core62L-EVK 已能启动 Debian 13，你也可以登录系统了。请根据项目需要选择下一步要做的事。

### 选择下一项任务 {#core62l-getting-started-next-steps--choose-your-next-task}

| 任务 | 从这里开始 |
| --- | --- |
| 配置以太网、Wi-Fi 或蜂窝网络 | [网络](https://developer.inhand.com/docs/core62l/core-os/network/)介绍网络配置。第一个以太网接口默认使用 DHCP，第二个接口的固定地址为 192.168.4.100/24。 |
| 试用板卡上的接口 | 请参阅[硬件接口](https://developer.inhand.com/docs/core62l/hardware-development/hardware-interfaces/)。接线前请核对接口位置、引脚定义和信号电压。 |
| 查阅完整的核心板规格 | [概述与规格](https://developer.inhand.com/docs/core62l/hardware-development/overview/)介绍 Core62L 核心板的处理器、内存、接口和连接器详情。 |
| 在容器中运行应用 | 请参阅[容器](https://developer.inhand.com/docs/core62l/application-deployment/containers/)。系统自带 Docker 支持。 |
| 在计算机上安装 SDK | [获取 SDK](https://developer.inhand.com/docs/core62l/low-level-development/get-the-sdk/)介绍代码仓库、主机要求和构建环境所需的下载项。 |
| 从源码编译固件 | [从源码构建](https://developer.inhand.com/docs/core62l/low-level-development/build-from-source/)介绍如何构建启动固件、Linux 内核和系统镜像。 |
| 为核心板设计底板 | 请从[硬件开发](https://developer.inhand.com/docs/core62l/hardware-development/)的概述开始，然后阅读接口和机械结构页面。 |

### 核对当前版本 {#core62l-getting-started-next-steps--check-the-version-you-run}

在规划更新或构建前，请先确认板卡当前运行的版本。`cat /etc/som-release` 显示固件版本，`uname -r` 显示内核信息。对照[版本对照表](https://developer.inhand.com/docs/core62l/resource-download/version-map/)即可确定固件、SDK 和镜像的版本对应关系。

### 获取帮助 {#core62l-getting-started-next-steps--get-help}

- 常见问题请见[常见问题解答](https://developer.inhand.com/docs/core62l/faq/)。
- 查看某次发布所对应的固件、SDK 和镜像版本，请参阅[版本对照表](https://developer.inhand.com/docs/core62l/resource-download/version-map/)。
- 联系技术支持时，请提供固件版本、操作步骤、预期结果和相关的串口控制台输出。分享前请删除密码和内部网络的详细信息。
