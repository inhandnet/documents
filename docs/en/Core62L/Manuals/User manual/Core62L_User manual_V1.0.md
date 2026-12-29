# Core62L User Manual {#core62l-document}

Core62L · Core62L-EVM · Firmware V1.0.1 · Document revision V1.0

## Core62L {#core62l}

This is the documentation for the Core62L system on module and the Core62L-EVM evaluation board. The Core62L runs Debian 13 on a TI AM62L processor.

Start with [Getting started](#core62l-getting-started) to prepare the Core62L-EVK, install the operating system and log in for the first time. The other sections cover the Core OS, system configuration, application deployment, application development, hardware development and the low-level SDK.

- [Getting started](#core62l-getting-started)
- [Core OS](#core62l-core-os)
- [System configuration](#core62l-system-configuration)
- [Application deployment](#core62l-application-deployment)
- [Application development](#core62l-application-development)
- [Hardware development](#core62l-hardware-development)
- [Compliance](#core62l-compliance)
- [Low-level development](#core62l-low-level-development)
- [Accessories](#core62l-accessories)
- [FAQ](#core62l-faq)
- [Resource download](#core62l-resource-download)

## Getting started {#core62l-getting-started}

This section takes you from an unopened Core62L-EVK to a running system: prepare the hardware, install Debian 13 on the eMMC, set the first password and log in. Follow the pages in order.

- [Preparation](#core62l-getting-started-preparation)
- [Install the OS](#core62l-getting-started-install-os)
- [First boot](#core62l-getting-started-first-boot)
- [Next steps](#core62l-getting-started-next-steps)

### Preparation {#core62l-getting-started-preparation}

This page lists what you need before you set up the Core62L-EVK. The kit contains the Core62L module mounted on the Core62L-EVM evaluation board.

#### Required items {#core62l-getting-started-preparation--required-items}

| Item | Notes |
| --- | --- |
| Core62L-EVK | Core62L module on the Core62L-EVM evaluation board |
| 12 V DC power supply | With a plug that fits the DC jack J5 on the EVM |
| USB to serial adapter | With 3.3 V signals. Do not use an RS-232 adapter or 5 V signals. |
| Three jumper wires | For the serial console connection |
| Ethernet cable | And a router that assigns addresses with DHCP |
| Computer | With a serial terminal and an SSH client |
| microSD card | Only needed to install or restore the operating system. See [Choosing a card](#core62l-getting-started-preparation--choosing-a-card). |

#### Connections and access {#core62l-getting-started-preparation--connections-and-access}

The board sets itself up on the first boot, without a serial console and without a restart. The initial account is `debian` with the password shown in [First boot](https://developer.inhand.com/docs/core62l/getting-started/first-boot/#set-the-first-password). At the first login the system makes you set a new password. See [First boot](#core62l-getting-started-first-boot).

| Method | When | Notes |
| --- | --- | --- |
| Serial console | Recommended. Shows the installer and boot messages. Not needed if you log in over SSH. | USB to serial adapter on the 3-pin header J3. 115200 baud, 8 data bits, no parity, 1 stop bit (8N1), no flow control. For wiring, see [First boot](#core62l-getting-started-first-boot). |
| SSH | Available from the first login (log in with the initial password and change it when prompted) | `debian` is the user name. The first Ethernet port gets an address with DHCP. The second port has the fixed address `192.168.4.100` for a direct cable to your computer. |

#### Optional accessories {#core62l-getting-started-preparation--optional-accessories}

Prepare these only if you need their functions.

| Accessory | Notes |
| --- | --- |
| RTC battery | CR1220 for the battery holder. Keeps the real-time clock running while the board is powered off. |
| Display | LVDS panel with a 40-pin FPC connection on J11. The EVM supports 1024 x 600 with I2C touch. |
| Headset | 3.5 mm headset jack J12, TLV320AIC3106 audio codec |
| USB device | USB 2.0 Type-A host port J16 |
| Wi-Fi antenna | For the Wi-Fi and Bluetooth module. Connect it to the RF connector J21 on the EVM with the cable to CON1. Without an antenna the module may find no network. See [Network](#core62l-core-os-network). |
| Cellular antenna and SIM | For a 4G modem in the Mini PCIe socket. The antenna connects to the RF connector J22; the SIM card goes into the micro SIM slot U35. See [Network](#core62l-core-os-network). |

#### Choosing a card {#core62l-getting-started-preparation--choosing-a-card}

You need a microSD card only to install or restore the operating system, following [Install the OS](#core62l-getting-started-install-os).

Any card with 1 GB or more of capacity is large enough. The installer image decompresses to 228 MiB.

Writing the installer image erases the whole card, including files you stored on it before. Back up anything you need first. You do not need to format the card; the writing step replaces everything on it.

### Install the OS {#core62l-getting-started-install-os}

The Core62L stores its system on the 8 GB eMMC. To install or restore the system, you write the SDFLASH installer to a microSD card and start the board with that card. The installer writes the Debian 13 image to the eMMC.

!!! warning "Warning"

    Writing the image erases the whole microSD card. An SDFLASH card also erases the eMMC user area, without a prompt, whenever the board starts with the card inserted. Back up your data before you continue, and store finished installer cards safely.


#### Download the image {#core62l-getting-started-install-os--download-the-image}

Download `Core62L-SDFLASH-V1.0.1-20261225.img.xz` from the [resource download page](#core62l-resource-download). The checksums are in the `SHA256SUMS` file on the same page. Which firmware, SDK and image versions belong together is on the [Version map page](#core62l-resource-download-version-map). V1.0.1 (2026-12-25) adds exFAT support and fixes an access audit issue.

The download page lists the SDFLASH image and the `SHA256SUMS` file directly. The SD card installation needs only the SDFLASH image. If you need the separate eMMC image `Core62L-BURN-V1.0.1-20261225.img.xz` for other flashing methods, click **Release notes and all assets** on the download page and download it from the Assets of the GitHub V1.0.1 Release. You do not need it for the SD card installation.

The released images are signed with the public development key from the chip maker. Use them for evaluation and development. Before you ship a product, build images with your own signing keys, as described in [Secure boot & signing keys](#core62l-low-level-development-secure-boot).

#### Check the download {#core62l-getting-started-install-os--check-the-download}

**1.** Open the release page for the version you downloaded and find the SHA-256 checksum of the image, or use the `SHA256SUMS` file.
**2.** Compute the checksum on your computer. On Linux or macOS:

```bash
sha256sum Core62L-SDFLASH-V1.0.1-20261225.img.xz
```

On Windows, use PowerShell or the command prompt:

```bash
certutil -hashfile Core62L-SDFLASH-V1.0.1-20261225.img.xz SHA256
```

**3.** Compare the two values. If they differ, download the image again.

#### Write the image with Armbian Imager {#core62l-getting-started-install-os--write-the-image-with-armbian-imager}

This is the recommended method. Download Armbian Imager from [imager.armbian.com](https://imager.armbian.com/) and install it. You also need a microSD card reader on your computer.

**1.** Open Armbian Imager and click **Use Custom Image** at the lower left. Select the image file that you downloaded, then click **Open**.

![Armbian Imager: select Use Custom Image and pick the image file](images/armbian-imager-1-select-the-image-c651.webp)

**2.** In the list of storage devices, select your microSD card. Check its name and size, so that you do not erase another drive.

![Armbian Imager: select the microSD card](images/armbian-imager-2-select-the-card-c2f1.webp)

**3.** Check the summary under **Confirm Selection**, then click **Erase & Flash**. Keep the card connected while the image is written and verified. When **Flash complete!** appears, click **Done**.

![Armbian Imager: write the image and wait for completion](images/armbian-imager-3-write-the-card-7f72.webp)

**4.** Remove the card from the reader.

#### Write the image from the Linux command line {#core62l-getting-started-install-os--write-the-image-from-the-linux-command-line}

You can also write the card from a Linux terminal. Writing erases the whole card.

**1.** Insert the card and identify the device name. Compare the output before and after inserting the card:

```bash
lsblk -o NAME,SIZE,MODEL,TRAN,MOUNTPOINTS
```

**2.** Unmount the card. Replace `/dev/sdX` with the whole card device, not a partition. `umount` reports an error if the card is not mounted; ignore it.

```bash
sudo umount /dev/sdX?*
```

**3.** Write the image:

```bash
xz -dc Core62L-SDFLASH-V1.0.1-20261225.img.xz | sudo dd of=/dev/sdX bs=4M conv=fsync status=progress
sync
```

**4.** Remove the card.

#### Optional: change the settings on the card {#core62l-getting-started-install-os--optional-change-the-settings-on-the-card}

The card already contains a `sysconfig.txt` file in its top folder. After writing, insert the card again, open the `SDFLASH` drive on your computer, and edit the existing `sysconfig.txt` with a text editor. Keep the file name and safely eject the card.

Entries you can set: `user_name`, `user_password`, `user_ssh_key` (one OpenSSH public key), `hostname` and `timezone`. The file contains an example for each entry.

The installer copies the file to the new system, and the system deletes it after the first boot. The card keeps its own copy, so delete the password from the card before you store it or pass it on.

If the file contains a mistake, the whole file is ignored and the default settings apply. The message about the mistake appears only on the serial console.

#### Install on the board {#core62l-getting-started-install-os--install-on-the-board}

Keep the serial console connected, as described in [First boot](#core62l-getting-started-first-boot). You watch the progress there. How the board starts the flasher depends on what the eMMC holds:

| eMMC holds | How the flasher starts | Serial output |
| --- | --- | --- |
| This product's A/B bootloader | The U-Boot on the eMMC checks the card for `flasher.itb`, verifies the signature, and starts the flasher. No jumper is needed. | `startup: boot medium eMMC (mmc0)`, then `startup: checking SD for flasher.itb`, then `startup: SDFLASH card; starting the flasher` |
| Nothing (empty eMMC) | The boot ROM starts directly from the card. No jumper is needed. This was verified on our board. | `Trying to boot from MMC2`, then `startup: boot medium SD card (mmc1)`, then `startup: SDFLASH card; starting the flasher` |
| Other firmware whose loader does not check the SD card, or replaced signing keys | Set the J10 jumper to force a boot from the card; see [Force a boot from the SD card](#core62l-getting-started-install-os--force-a-boot-from-the-sd-card). | The same output as with an empty eMMC |

**1.** Disconnect the 12 V power supply.
**2.** Remove any other card from the microSD socket, then insert the SDFLASH card.
**3.** Reconnect the power. In the normal case, with this product's A/B bootloader in the eMMC, the board boots from eMMC, finds the flasher on the card, and starts writing. This runs on the serial console:

![SDFLASH installation on the serial console](images/sdflash-install-1f9d.webp)

**4.** Keep the power on until a line with `done:` appears, for example `SDFLASH [92s]: done: V1.0.0 written to the eMMC; remove the SD card to restart`. Writing the 432 MiB image took about 90 seconds on our board, then the board waits for you to remove the card.
**5.** Remove the card. The board restarts from the eMMC on its own; the serial console shows `SD card removed; restarting from the eMMC`.

The installation log on this page was recorded while installing V1.0.0. On a V1.0.1 card, the `done:` line names V1.0.1.

Do not power off while `SDFLASH ...` messages are still running.

##### Force a boot from the SD card {#core62l-getting-started-install-os--force-a-boot-from-the-sd-card}

Use this method only when the eMMC runs other firmware whose loader does not check the SD card, or after you have replaced the signing keys. An empty eMMC starts from the installer card on its own and does not need the jumper.

**1.** Disconnect the 12 V power supply.
**2.** On the 2 x 20 header J10, place a jumper on the pair marked B9, the 15th pair (pins 29 and 30). Leave the other jumpers in place.
**3.** Insert the SDFLASH card and reconnect the power. The serial console shows `Trying to boot from MMC2`, then `startup: boot medium SD card (mmc1)` and `startup: SDFLASH card; starting the flasher`.
**4.** Wait for the `done:` line as described above, then disconnect the power **before** you remove the card and the jumper.
**5.** Reconnect the power. The board starts from the eMMC with the new system.

#### Check the result {#core62l-getting-started-install-os--check-the-result}

After the restart, wait for the login prompt and log in as described in [First boot](#core62l-getting-started-first-boot). Then check the installed version:

**On the board**

```bash
cat /etc/som-release
```

**Output**

```text
SOM_PRODUCT=Core62L
SOM_VERSION=V1.0.0
SOM_BUILD_TIME=2026-12-23T03:25:49Z
SOM_LAYOUT=ab1
```

This output was recorded after installing V1.0.0. A V1.0.1 installation reports `SOM_VERSION=V1.0.1`.

Then check that the board booted from the eMMC with slot A active:

**On the board**

```bash
sudo rauc status
```

On a new installation you should see `Booted from: rootfs.0 (A)` with slot A `good`. What the full output means, including why slot B shows `bad`, is explained in [System updates](#core62l-system-configuration-system-updates).

#### If the installation fails {#core62l-getting-started-install-os--if-the-installation-fails}

| What you see | What to do |
| --- | --- |
| The board boots the old system and never mentions the flasher | If the board already runs this A/B system, check that the card is fully inserted and holds the SDFLASH image. Look for `startup: SDFLASH card; starting the flasher` in the serial output. If the eMMC runs other firmware whose loader does not check the SD card, follow [Force a boot from the SD card](#core62l-getting-started-install-os--force-a-boot-from-the-sd-card). |
| `SDFLASH card not used` in the serial output | The installer signature was rejected and the board continued from eMMC. Write the card again with the downloaded image. |
| The install stops with a line containing `FAILED:` | Read the text after `FAILED:`; it says what to do next. If the failure happened before the erase started, the eMMC is unchanged and you can try again. If it happened after the erase, the eMMC is already wiped; write the image to another good card and start again. |
| The install stops before `done:` without a `FAILED:` line | Keep the power on. If the board lost power, start again from [Install on the board](#core62l-getting-started-install-os--install-on-the-board). |
| No output on the serial console | Check the 12 V supply, the crossed RX and TX wires, the GND wire, and 115200 8N1 settings. |
| The new system does not start after the restart | Leave the SDFLASH card out of the socket and power cycle the board. An installer card left in erases the eMMC at the next start. |

### First boot {#core62l-getting-started-first-boot}

This page takes you through the first boot of the Core62L-EVK: connect the board, log in for the first time and set your own password. You need the items listed in [Preparation](#core62l-getting-started-preparation): the kit, a 12 V power supply, a USB to serial adapter with jumper wires, an Ethernet cable and a computer. If the board has no system installed, follow [Install the OS](#core62l-getting-started-install-os) first.

#### Connect the board {#core62l-getting-started-first-boot--connect-the-board}

Keep the power disconnected. Connect the adapter to the 3-pin header J3 on the EVM. The header is marked RX, TX and GND. The data wires cross:

| J3 on the board | Adapter |
| --- | --- |
| RX | TX |
| TX | RX |
| GND | GND |

![Wiring the USB to serial adapter to the debug UART J3 on the Core62L-EVM](images/core62l-evm-j3-to-usb-serial-adapter-a87a.webp)

Do not connect the power pin of the adapter. Do not use an RS-232 adapter or 5 V signals.

Open a serial terminal at 115200 baud, 8 data bits, no parity, 1 stop bit (8N1) and no flow control. For example, on Linux:

```bash
picocom -b 115200 /dev/ttyUSB0
```

Connect the first Ethernet port to your router. It is the RJ45 port next to the CAN terminal block J18. Linux names it `end0` and it gets an address with DHCP.

#### Power on {#core62l-getting-started-first-boot--power-on}

Remove any SDFLASH installer card before you turn on the power.

!!! warning "Warning"

    An SDFLASH card erases the eMMC when the board starts with the card inserted.


Connect the 12 V supply to J5. Two LEDs next to the marking D12 show the state: the lower red LED lights while the board has power, and the upper green LED is the status LED. Boot messages appear in the serial terminal.

While it boots, the board sets itself up. The serial console shows the progress, generates the SSH host keys and prints the fingerprint of the ED25519 key, then finishes with:

```text
You will be asked for a new password at the first login.
256 SHA256:<fingerprint> root@core62l (ED25519)

Setup complete. Starting the system. Log in as debian on this console or over SSH.
```

Note the fingerprint. You compare it when you first connect over SSH.

Wait for the login prompt. Kernel messages can appear on the same line, so press Enter if you do not see it clearly.

```text
core62l login:
```

#### Set the first password {#core62l-getting-started-first-boot--set-the-first-password}

The initial account is `debian` and the initial password is listed in [First boot](https://developer.inhand.com/docs/core62l/getting-started/first-boot/#set-the-first-password). Until you change the password, it gives no shell: at the first login, on the serial console or over SSH, the system makes you set a new password.

**1.** At the login prompt, enter `debian`.
**2.** Enter the initial password shown in [First boot](https://developer.inhand.com/docs/core62l/getting-started/first-boot/#set-the-first-password). The system asks for the current password again.
**3.** Enter the initial password once more.
**4.** Enter your new password. Use at least 12 characters from three of these classes: lowercase letters, uppercase letters, digits and symbols. Do not repeat one character more than three times in a row, and avoid dictionary words. The characters are not shown.
**5.** Enter the new password again.

Over SSH, the connection closes after the change. Connect again with the new password, as shown here:

![First SSH login with the initial password, forced password change and second login with the new password](images/ssh-first-login-c776.webp)

!!! warning "Warning"

    The initial password is public, and whoever logs in first sets the new password. Complete the first login on a direct connection or a trusted network, or set your own password in `sysconfig.txt` before you install, as described in [Install the OS](#core62l-getting-started-install-os).


#### Log in {#core62l-getting-started-first-boot--log-in}

##### On the serial console {#core62l-getting-started-first-boot--on-the-serial-console}

At the `core62l login:` prompt, enter `debian` and your password. You get a shell as `debian@core62l`. The first time, the password change above happens before you get the shell.

##### With SSH {#core62l-getting-started-first-boot--with-ssh}

On your computer, replace `BOARD_IP` with the IP address of `end0`, without `/24`:

```bash
ssh debian@BOARD_IP
```

Find the address on the serial console:

**On the board**

```bash
ip -br address
```

The third column of the `end0` line is the address, for example `192.0.2.97/24`. If it is empty, check that the cable is in the port next to J18 and that the router provides DHCP.

On the first connection, compare the host key fingerprint with the one shown on the serial console, then enter `yes`. At the first login, the system makes you change the password before you get a shell; over SSH the connection then closes and you log in again with the new password.

##### Without a router {#core62l-getting-started-first-boot--without-a-router}

The second Ethernet port has the fixed address `192.168.4.100/24`. Connect it directly to your computer, set the computer to `192.168.4.10` with netmask `255.255.255.0`, then run:

```bash
ssh debian@192.168.4.100
```

#### Check your setup {#core62l-getting-started-first-boot--check-your-setup}

Check the firmware version:

**On the board**

```bash
cat /etc/som-release
```

On V1.0.0 it reports `SOM_VERSION=V1.0.0`. The full output is in [Using Core OS](#core62l-core-os-using-core-os--identify-the-software).

Check the kernel:

**On the board**

```bash
uname -r
```

**Output**

```text
6.18.38-core62l
```

Check that the board runs slot A of the A/B layout:

**On the board**

```bash
sudo rauc status
```

On a new installation this shows `Booted from: rootfs.0 (A)` with slot A `good`. What the output means, including why slot B shows `bad` on a new board, is explained in [System updates](#core62l-system-configuration-system-updates).

For more status commands and the full outputs, see [Board checks](#core62l-low-level-development-board-checks).

#### If something goes wrong {#core62l-getting-started-first-boot--if-something-goes-wrong}

| What you see | What to do |
| --- | --- |
| No text in the serial terminal | Check the 12 V supply, the crossed RX and TX wires, the GND wire, and the 115200 8N1 settings. |
| Text appears but you cannot type | Connect adapter TX to board RX, and turn off flow control. |
| The new password is rejected | Use at least 12 characters and three character classes. Do not repeat one character more than three times in a row, and avoid dictionary words. |
| The account is locked after failed logins | Five wrong passwords within 15 minutes lock login for that account for 10 minutes. Wait 10 minutes, or have an administrator run `sudo faillock --user NAME --reset`. |
| Warnings like `setlocale: LC_CTYPE: cannot change locale` when logging in over SSH | Harmless. The image only ships the C and C.utf8 locales; commands still work. |
| The system asks for the current password again | Enter the initial password shown in [First boot](https://developer.inhand.com/docs/core62l/getting-started/first-boot/#set-the-first-password) the second time, then set your new password. |
| SSH closes right after the password change | This is expected. Connect again and log in with the new password. |
| SSH cannot connect at all | Check the IP address of `end0`, or use the fixed address `192.168.4.100` on the second port. |
| `low voltage detected` in the boot messages | The real-time clock was never set or lost its power. Connect the network and wait for time synchronization. |

#### Next steps {#core62l-getting-started-first-boot--next-steps}

- Try the board connectors with the [hardware interfaces guide](#core62l-hardware-development-hardware-interfaces).
- Configure the network in [Network](#core62l-core-os-network).
- Build your own image with the [Core62L SDK](https://github.com/inhandnet/Core62L).

### Next steps {#core62l-getting-started-next-steps}

Your Core62L-EVK now boots Debian 13 and you can log in. Pick the task that matches your project next.

#### Choose your next task {#core62l-getting-started-next-steps--choose-your-next-task}

| I want to… | Start here |
| --- | --- |
| Configure Ethernet, Wi-Fi or cellular | [Network](#core62l-core-os-network) — the first Ethernet port uses DHCP by default, the second port has the fixed address 192.168.4.100/24. |
| Try the board connectors | [Hardware interfaces](#core62l-hardware-development-hardware-interfaces) — check connector locations, pinouts and signal voltages before wiring. |
| Read the full module specification | [Overview & specifications](#core62l-hardware-development-overview) — processor, memory, interfaces and connector details of the Core62L module. |
| Run the application in a container | [Containers](#core62l-application-deployment-containers) — the system ships with Docker support. |
| Install the SDK on your computer | [Get the SDK](#core62l-low-level-development-get-the-sdk) — repository, host requirements and downloads for the build environment. |
| Compile the firmware from source | [Build from source](#core62l-low-level-development-build-from-source) — build boot firmware, the Linux kernel and the system images. |
| Design a carrier board for the module | [Hardware development](#core62l-hardware-development) — start with the overview, then the interface and mechanical pages. |

#### Check the version you run {#core62l-getting-started-next-steps--check-the-version-you-run}

Before you plan updates or builds, check what the board runs. `cat /etc/som-release` shows the firmware version, and `uname -r` shows the kernel. Compare with the [Version map](#core62l-resource-download-version-map) to see which firmware, SDK and image versions belong together.

#### Get help {#core62l-getting-started-next-steps--get-help}

- For common questions, see the [FAQ](#core62l-faq).
- For which firmware, SDK and image versions belong to a release, see the [Version map](#core62l-resource-download-version-map).
- When you contact support, include the firmware version, what you did, the expected result and the relevant part of the serial console output. Remove passwords and private network details from anything you share.

## Core OS {#core62l-core-os}

Core OS is the Debian 13 system that runs on Core62L. These pages explain daily use, networking, display and sound, remote access, and user accounts.

- [Using Core OS](#core62l-core-os-using-core-os)
- [Network](#core62l-core-os-network)
- [Display & audio](#core62l-core-os-display-and-audio)
- [Remote access](#core62l-core-os-remote-access)
- [Users & security settings](#core62l-core-os-users-and-security)

### Using Core OS {#core62l-core-os-using-core-os}

Core OS is Debian 13 (arm64) with the Linux 6.18.38 kernel. The root file system is read-only and protected by dm-verity; your data lives in a writable layer and on separate partitions. This page explains everyday tasks from the terminal. The board has no graphical desktop, so you use the serial console or SSH.

#### Identify the software {#core62l-core-os-using-core-os--identify-the-software}

Before you debug a problem or ask for support, record the versions:

**On the board**

```bash
cat /etc/som-release
grep PRETTY_NAME /etc/os-release
uname -srmo
cat /proc/device-tree/model
```

On a Core62L-EVK running V1.0.0, these commands print:

**Output**

```text
SOM_PRODUCT=Core62L
SOM_VERSION=V1.0.0
SOM_BUILD_TIME=2026-12-23T03:25:49Z
SOM_LAYOUT=ab1
PRETTY_NAME="Debian GNU/Linux 13 (trixie)"
Linux 6.18.38-core62l aarch64 GNU/Linux
InHand Core62L on Core62L-EVM
```

`sudo somctl status` shows the firmware version and the RAUC A/B slot status together.

![Terminal on Core62L showing the firmware version, kernel, failed services and time synchronization](images/software-checks-6b5e.webp)

Check memory and storage with `free -h` and `df -h`.

#### Work with files and storage {#core62l-core-os-using-core-os--work-with-files-and-storage}

Keep your own files under your home directory and under `/userdata`. The eMMC is laid out like this:

| Path | What it is | Kept after an update |
| --- | --- | --- |
| `/` | Read-only system with a writable overlay | Files you change stay after an update and hide the updated version of the same file |
| `/home` | Your home directory, in the writable layer | Yes |
| `/userdata` | User data, ext4 | Yes |
| `/persist` | Persistent system data | Yes |
| `/audit` | Audit log partition | Yes |
| `/tmp` | Memory-backed tmpfs | No, cleared on restart |

The root overlay writes to `/userdata`, so space used by installed files and your data comes from the same partition. Check free space with `df -h /userdata`.

New directories under `/userdata` belong to `root`, so create one before you put files there:

**On the board**

```bash
sudo install -d -o debian -g debian /userdata/app
```

List the storage with:

**On the board**

```bash
lsblk -o NAME,SIZE,TYPE,FSTYPE,MOUNTPOINT
```

The full output and what each partition is for are in [Storage & boot](#core62l-system-configuration-storage-and-boot).

System updates use RAUC A/B slots. An update writes the inactive slot; the writable layer, `/userdata` and `/persist` are not rolled back. See [System updates](#core62l-system-configuration-system-updates).

#### Install Debian packages {#core62l-core-os-using-core-os--install-debian-packages}

The Debian repositories (trixie, trixie-updates and trixie-security) are already configured. Refresh the package index and install a package:

**On the board**

```bash
sudo apt-get update
sudo apt-get install PACKAGE_NAME
```

Installed packages go into the writable layer on `/userdata` and stay installed after a system update. They use the same space as your own files; check `df -h /userdata`.

For a product, bake the packages you need into a custom image with the SDK instead of installing them on each board. See [Customize the SDK](#core62l-low-level-development-customize).

#### Run administrative commands {#core62l-core-os-using-core-os--run-administrative-commands}

The first user is `debian`. Prefix a command with `sudo` when it needs administrator rights:

**On the board**

```bash
sudo somctl status
```

Enter your password when prompted. The characters are not displayed.

The `debian` user can read logs and use serial ports, GPIO, I2C and SPI devices without sudo. The user is not in the `docker` group; Docker administration needs sudo. Account and password settings are covered in [Users & security settings](#core62l-core-os-users-and-security).

`somctl` is the board tool for status, security and updates:

| Command | What it shows |
| --- | --- |
| `sudo somctl status` | Firmware version and RAUC A/B slot status |
| `sudo somctl security` | Security policy and RAUC certificate fingerprint |
| `sudo somctl audit` | The last 100 audit records |
| `sudo somctl update FILE` | Install a `.raucb` update bundle |
| `sudo somctl efuse show` | eFuse state and the loader signing key |

#### Manage services and logs {#core62l-core-os-using-core-os--manage-services-and-logs}

The board runs systemd. List failed services:

**On the board**

```bash
systemctl --failed --no-pager
```

`0 loaded units listed.` means all services are fine. Inspect one service and read its log for the current boot:

**On the board**

```bash
systemctl status SERVICE_NAME --no-pager
sudo journalctl -u SERVICE_NAME -b -n 100 --no-pager
```

Press Ctrl+C to stop `journalctl -f` if you follow new messages.

Access events are written to the journal and to `/audit/som.log`; see the audit section in [Users & security settings](#core62l-core-os-users-and-security--audit-log).

Docker and Docker Compose are installed. Docker starts on first use, or at boot if containers already exist:

**On the board**

```bash
docker --version
docker compose version
```

Container deployment is covered in [Containers](#core62l-application-deployment-containers).

#### Set the time and time zone {#core62l-core-os-using-core-os--set-the-time-and-time-zone}

The board keeps time with a PCF8563 real-time clock (`rtc0`) and synchronizes over the network with NTP. Check the clock:

**On the board**

```bash
timedatectl
chronyc tracking
```

On a board with the time synchronized, `timedatectl` prints:

**Output**

```text
               Local time: Wed 2026-12-23 05:52:25 UTC
           Universal time: Wed 2026-12-23 05:52:25 UTC
                 RTC time: Wed 2026-12-23 05:52:26
                Time zone: Etc/UTC (UTC, +0000)
System clock synchronized: yes
              NTP service: active
          RTC in local TZ: no
```

A fresh board starts in UTC. To set another time zone, replace `Region/City` with a value from the list:

**On the board**

```bash
timedatectl list-timezones
sudo timedatectl set-timezone Region/City
```

If boot messages show `low voltage detected, date/time is not reliable until set`, the RTC lost power or was never set. Connect the network and wait for time synchronization. If the message returns after every power cycle, check the RTC backup battery on the carrier board.

#### Restart and power off {#core62l-core-os-using-core-os--restart-and-power-off}

Save open work first. From a terminal:

**On the board**

```bash
sudo reboot
```

To power the board off:

**On the board**

```bash
sudo systemctl poweroff
```

Wait for shutdown to finish before you disconnect the 12 V supply.

#### Troubleshooting {#core62l-core-os-using-core-os--troubleshooting}

| What you see | What to do |
| --- | --- |
| A command is not found | Check the spelling. Confirm the command exists on your image version. |
| A service does not start | Run `systemctl status SERVICE_NAME --no-pager` and `sudo journalctl -u SERVICE_NAME -b --no-pager`, then fix the first error. |
| `apt-get update` fails | Check the network and DNS, and the system time; see [Network](#core62l-core-os-network). |
| `/userdata` is full | Use `df -h` and `du` to find large files. The root overlay shares this partition. |
| A changed system file hides the updated version after an update | Move your change out of the system paths, then remove the file from the writable layer. |
| `low voltage detected` at every boot | Check the RTC backup supply on the carrier board. |
| The board does not come back after power off | Remove power, wait a few seconds, and reapply the 12 V supply. |

### Network {#core62l-core-os-network}

Core62L-EVM has two 10/100 Mbps Ethernet ports, Wi-Fi, Bluetooth and a Mini PCIe socket for a 4G modem. NetworkManager manages all of them. This page shows the defaults, how to check them and how to change them.

#### Ethernet {#core62l-core-os-network--ethernet}

The two RJ45 ports are in the J15 group. Linux names the first port `end0` and the second port `end1`. Default configuration:

| Port | Default configuration |
| --- | --- |
| `end0` (first port) | IPv4 DHCP |
| `end1` (second port) | Static `192.168.4.100/24`, no default route |

Connect `end0` to a router that assigns addresses with DHCP. To give `end0` a static address, replace every address with values for your network:

**On the board**

```bash
sudo nmcli connection modify primary ipv4.method manual ipv4.addresses YOUR_ADDRESS/PREFIX ipv4.gateway YOUR_GATEWAY ipv4.dns YOUR_DNS
sudo nmcli connection up primary
```

!!! note "Note"

    Changing the connection on the port your SSH session uses can end the session. Make address changes from the serial console when possible.


Use the fixed `192.168.4.100` address on `end1` to reach the board directly from a computer without a router. Give your computer an unused address in the same subnet, for example `192.168.4.10` with netmask `255.255.255.0`.

!!! note "Note"

    If the board has no factory identity record, `end1` gets a random MAC address at each boot and `end0` uses the address stored in the SoC. Boot messages show `Use random MAC address`.


#### Wi-Fi {#core62l-core-os-network--wi-fi}

The board has an RTL8821CS Wi-Fi module on SDIO. Linux names the interface `wlan0`.

Connect the Wi-Fi antenna first. The antenna cable goes to the RF connector J21 on the EVM and snaps onto the board RF connector CON1. Without an antenna the module may find no network. Disconnect the power before you connect or move the antenna cable.

To connect to a network:

**On the board**

```bash
sudo nmcli radio wifi on
sudo nmcli --ask device wifi connect "YOUR_WIFI_SSID" ifname wlan0
```

Enter the Wi-Fi password at the prompt. The characters are hidden. NetworkManager saves the profile and reconnects after a restart.

#### Bluetooth {#core62l-core-os-network--bluetooth}

The Wi-Fi module also provides Bluetooth over UART, and it uses the same J21 antenna. Check the controller:

**On the board**

```bash
bluetoothctl show
```

The boot log shows `hci0` for the RTL8821CS controller. Use `bluetoothctl` to scan and pair with devices.

#### Cellular {#core62l-core-os-network--cellular}

The Mini PCIe socket U33 accepts a 4G modem. The system supports EC200M, EC200S and EC200G USB modems.

!!! warning "Warning"

    The Mini PCIe socket is supplied with about 3.8 V, not the standard 3.3 V. Use only a modem that accepts about 3.8 V.


To fit the modem and SIM:

**1.** Disconnect the 12 V power supply.
**2.** Insert the modem into the Mini PCIe socket U33 and fix it in place.
**3.** Insert a micro SIM card into the SIM slot U35.
**4.** Connect the cellular antenna to the RF connector J22, then reconnect the power.

When a supported modem and a SIM card are present, the connection dials automatically. The APN follows the SIM operator, and Ethernet is preferred over cellular.

!!! warning "Warning"

    Cellular data may cost money. To stop automatic dialing, run:

    **On the board**

    ```bash
    sudo nmcli connection modify cellular connection.autoconnect no
    ```


To set the APN yourself, run:

**On the board**

```bash
sudo nmcli connection modify cellular gsm.auto-config no gsm.apn YOUR_APN
```

Both settings take effect when you restart the board.

#### Check the connection {#core62l-core-os-network--check-the-connection}

List the interfaces and their addresses, then check which devices NetworkManager has activated:

**On the board**

```bash
ip -br address
nmcli device status
```

On a Core62L-EVK running V1.0.0 with `end0` on a DHCP network, these commands print:

**Output**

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

`end0` shows `connected` with a DHCP address when the link is up. `ttyUSB5` shows `unavailable` when no SIM card is inserted. The `can0` and `can1` interfaces are unmanaged by NetworkManager; configure CAN in your application. A link state alone does not prove Internet access; check your route with `ip route`.

![Terminal on Core62L showing both Ethernet ports, Wi-Fi and the cellular modem state](images/network-check-6c56.webp)

#### Troubleshooting {#core62l-core-os-network--troubleshooting}

| What you see | What to do |
| --- | --- |
| `end0` has no address | Check the cable and that the router provides DHCP. |
| You cannot reach `192.168.4.100` | Give your computer an unused address in the same subnet, such as the example above, and connect the cable to the second RJ45 port. |
| `wlan0` shows `disconnected` | Check that the Wi-Fi antenna is connected at J21, then run `sudo nmcli radio wifi on` and connect with `sudo nmcli --ask device wifi connect`. |
| `ttyUSB5` shows `unavailable` | Insert a SIM card into U35 and check that the modem is one of the supported models and accepts about 3.8 V. |
| The modem is not detected | Check that the modem is seated in U33 and the antenna is on J22. Restart the board. |
| The board changes IP addresses | `end0` uses DHCP. Set a static address as shown above, or use `end1` at `192.168.4.100`. |

### Display & audio {#core62l-core-os-display-and-audio}

Core62L outputs video through MIPI DSI. On the Core62L-EVM carrier board, the DSI signal passes through an SN65DSI83 bridge to an LVDS connector, and the TLV320AIC3106 codec provides sound. These features are on the evaluation board; a custom carrier board can use the DSI port differently.

#### Connect a display {#core62l-core-os-display-and-audio--connect-a-display}

Connect an LVDS panel to the 40-pin FPC connector J11. The panel in the device tree is the Formike KWH101FL06, a 1024 x 600 LVDS panel. The EVM supports an I2C touch panel over the same FPC assembly.

A different panel needs a device tree change: edit the `panel` node in the EVM device tree and rebuild the image, as described in [Customize the SDK](#core62l-low-level-development-customize).

Keep the power disconnected while you connect the FPC cable. Insert the cable straight into the connector and lock it before applying the 12 V supply to J5.

#### Check the display {#core62l-core-os-display-and-audio--check-the-display}

After boot, check that the display driver is loaded:

**On the board**

```bash
grep -Hs . /sys/class/drm/*/status
```

On a Core62L-EVM running V1.0.0, this prints:

**Output**

```text
/sys/class/drm/card0-LVDS-1/status:connected
```

For the LVDS connector this always shows `connected`, also without a panel, because the LVDS bridge reports no hot-plug signal. It only tells you that the display driver is loaded. Whether the panel works, you check by looking at the panel: the picture appears when the kernel starts.

#### Sound {#core62l-core-os-display-and-audio--sound}

The EVM has a 3.5 mm headset jack J12 wired to the TLV320AIC3106 codec. The codec provides headphone playback and microphone capture. Check that the system sees the sound card:

**On the board**

```bash
cat /proc/asound/cards
```

**Output**

```text
 0 [Core62LEVM     ]: simple-card - Core62L-EVM
                      Core62L-EVM
```

Card 0 is the built-in codec.

![Terminal on Core62L showing the LVDS connector status and the sound card](images/display-audio-check-0a87.webp)

The V1.0.0 package list does not include `alsa-utils`, so command-line tools such as `aplay`, `arecord` and `alsamixer` are not preinstalled. Play and record from your application through the ALSA library (`libasound2`, which is installed), or install `alsa-utils` yourself as shown in [Using Core OS](#core62l-core-os-using-core-os--install-debian-packages).

#### Touch {#core62l-core-os-display-and-audio--touch}

The display assembly supports an optional I2C touch panel. The kernel registers a connected touch controller as an input device. List the input devices on the board and look for the touch entry:

**On the board**

```bash
cat /proc/bus/input/devices
```

If no touch entry appears, check that the panel assembly includes the I2C touch option and that the FPC cable is seated at J11.

#### Troubleshooting {#core62l-core-os-display-and-audio--troubleshooting}

| What you see | What to do |
| --- | --- |
| No picture on the panel | Power off, reseat the FPC cable at J11, and power on again. Check that the panel matches the supported 1024 x 600 timing. |
| No sound card in `/proc/asound/cards` | Check the carrier board is a Core62L-EVM; the codec is on the evaluation board. |
| No touch entry in the input device list | Check that the panel assembly includes the I2C touch option, then power off and reseat the FPC cable at J11. |

### Remote access {#core62l-core-os-remote-access}

You can log in to Core62L from another computer on the same network with SSH. The board runs an OpenSSH server and accepts password login from the first boot. On a new board, log in with the initial password, and the system immediately requires a password change; the complete first login is shown in [First boot](#core62l-getting-started-first-boot--set-the-first-password). There is no remote desktop in Core OS.

#### Log in with SSH {#core62l-core-os-remote-access--log-in-with-ssh}

**1.** Connect the board to your network with an Ethernet cable.
**2.** Find the board address with `ip -br -4 addr show end0` on the serial console. For a direct cable to the second port, use the fixed address `192.168.4.100`.
**3.** On your computer, run:

```bash
ssh debian@BOARD_IP
```

**4.** On the first connection, SSH shows the board's host key fingerprint. Each board creates its own SSH host keys during the first-boot setup, and the serial console prints the fingerprint of the ED25519 key then. Compare the two, then enter `yes`.
**5.** Enter the password for `debian`; the characters are not shown. On a new board this is the initial password shown in [First boot](https://developer.inhand.com/docs/core62l/getting-started/first-boot/#set-the-first-password), and the system makes you set a new password before you get a shell, as shown in [First boot](#core62l-getting-started-first-boot--set-the-first-password).

The `root` account is locked and cannot log in over SSH.

Type `exit` or press Ctrl+D to close the session.

!!! warning "Warning"

    If the board is reinstalled, it creates a new host key and SSH refuses to connect with a `REMOTE HOST IDENTIFICATION HAS CHANGED` warning. Remove only the old entry, then connect again and check the new fingerprint:

    ```bash
    ssh-keygen -R BOARD_IP
    ```

    An unexpected key change can mean you reached a different device.


#### Use SSH keys {#core62l-core-os-remote-access--use-ssh-keys}

Key login avoids sending the account password. Run these commands on your computer.

**1.** Check for an existing key at `~/.ssh/id_ed25519.pub`. Reuse a suitable key, or create one:

```bash
ssh-keygen -t ed25519
```

**2.** Copy the public key to the board. Enter your board password one last time:

```bash
ssh-copy-id debian@BOARD_IP
```

**3.** Log in again. SSH no longer asks for the board password.

After key login works for every account that needs remote access, you can turn off password login in the SSH policy. See [Users & security settings](#core62l-core-os-users-and-security), and keep the serial console available while you change SSH settings.

#### Transfer files {#core62l-core-os-remote-access--transfer-files}

The board includes the SFTP server and `rsync`. Run these commands on your computer.

Copy a file to the board, and copy a file back:

```bash
scp LOCAL_FILE debian@BOARD_IP:~/
scp debian@BOARD_IP:/etc/som-release ./som-release
```

Synchronize a directory; `rsync` transfers only files that changed:

```bash
rsync -av --progress project/ debian@BOARD_IP:~/project/
```

The trailing `/` on `project/` copies the directory contents. Use `scp -r` for a one-off recursive copy, or `sftp debian@BOARD_IP` for an interactive session with `put`, `get` and `ls`. Graphical SFTP clients also work with port 22 and your board login.

#### Troubleshooting {#core62l-core-os-remote-access--troubleshooting}

| What you see | What to do |
| --- | --- |
| `Connection timed out` or `No route to host` | Check that the board is powered and connected, and that your computer is on the same network. Use the address from the serial console. |
| `Connection refused` | Check that the board has finished booting and that the address is correct. Check the SSH service on the serial console with `systemctl status ssh --no-pager`. |
| Warnings like `setlocale: LC_CTYPE: cannot change locale` after login | Harmless. The image only ships the C and C.utf8 locales; commands still work. |
| Key login still asks for a password | Run `ssh -v debian@BOARD_IP` on your computer to see which private key is offered. On the board, check that `~/.ssh` has mode 700 and `~/.ssh/authorized_keys` has mode 600 and holds the key for the account you use. |
| `REMOTE HOST IDENTIFICATION HAS CHANGED` | If you reinstalled the board, remove the old entry with `ssh-keygen -R BOARD_IP`. Otherwise, check that you reached the right device. |
| The password is rejected | The password was set on first boot. Reset the system with the SD card installer if it is lost; this erases the eMMC. |

### Users & security settings {#core62l-core-os-users-and-security}

This page describes accounts, passwords and SSH access on Core OS. Core62L ships one account, `debian`, with the initial password shown in [First boot](https://developer.inhand.com/docs/core62l/getting-started/first-boot/#set-the-first-password). The rest of the system stays locked down: `root` is locked and the security policy controls passwords, SSH and audit logging.

#### Accounts created at first boot {#core62l-core-os-users-and-security--accounts-created-at-first-boot}

The first boot sets the system up by itself, without a serial console or a restart. The console shows `som-enroll.service` enrolling the first local administrator, the board creating its own SSH host keys and printing the fingerprint of the ED25519 key, and finally:

```text
Setup complete. Starting the system. Log in as debian on this console or over SSH.
```

![Serial console on Core62L: first-boot setup, the ED25519 fingerprint and the login prompt](images/serial-first-login-fb13.webp)

The initial login is `debian` with the password shown in [First boot](https://developer.inhand.com/docs/core62l/getting-started/first-boot/#set-the-first-password). Until you change it, the initial password gives no shell, runs no command and transfers no file. Complete the first login on the serial console or over SSH; the steps are in [First boot](#core62l-getting-started-first-boot--set-the-first-password).

!!! warning "Warning"

    The initial password is public, and whoever logs in first sets the new password. Complete the first login on a direct connection or a trusted network, or set your own password in `sysconfig.txt` before installation. A password set there that meets the rules is used as it is, without the forced change.


The `root` account stays locked. The `debian` user can read logs and use serial ports, GPIO, I2C and SPI devices without sudo, and is not added to the `docker` group; Docker administration needs sudo.

#### Password rules and lockout {#core62l-core-os-users-and-security--password-rules-and-lockout}

Every password must have:

- at least 12 characters;
- characters from at least three of these classes: lowercase letters, uppercase letters, digits and symbols;
- no single character repeated more than three times in a row;
- no common dictionary word.

Five failed logins within 15 minutes lock the account for 10 minutes. Wait 10 minutes, or have an administrator unlock the account:

**On the board**

```bash
sudo faillock --user NAME --reset
```

Over SSH, a connection allows at most 3 password attempts.

The password and lockout rules are set in the `[account]` section of the security policy (`security.toml`) and in the PAM configuration (`faillock.conf`, `common-password`). The policy is signed as part of the system initramfs, so you change it by building a custom image with the SDK, not by editing a file on the board.

#### Change your password {#core62l-core-os-users-and-security--change-your-password}

Run `passwd` as the user whose password you want to change. Enter the current password once and the new password twice. Nothing is displayed while you type.

**On the board**

```bash
passwd
```

The same rules apply to the new password. If the password is rejected, use more characters or more character classes.

#### Add a user {#core62l-core-os-users-and-security--add-a-user}

Create the user and set a password that meets the rules above:

**On the board**

```bash
sudo adduser --gecos '' --disabled-password USERNAME
sudo passwd USERNAME
```

The new user can log in on the serial console and over SSH, but has no access to devices until you add it to the groups the first user has. For example, to allow serial ports, GPIO and I2C:

**On the board**

```bash
sudo usermod -aG dialout,gpio,i2c USERNAME
```

The group change takes effect at the next login.

#### SSH policy {#core62l-core-os-users-and-security--ssh-policy}

SSH password login is controlled by the `[ssh]` section of the security policy in `security.toml`, which is signed into the system initramfs. Set up key login first, as described in [Remote access](#core62l-core-os-remote-access), and confirm key login works for every account before you disable password login. Keep the serial console available while you change SSH settings.

#### Audit log {#core62l-core-os-users-and-security--audit-log}

Access events are written to the journal and to `/audit/som.log`. The log rotates at 1 MiB and keeps 16 files. Arguments of sudo commands are omitted from the log.

`sudo somctl audit` shows the last 100 audit records. `sudo somctl security` shows the security policy and the RAUC certificate fingerprint:

**On the board**

```bash
sudo somctl audit
sudo somctl security
```

#### Troubleshooting {#core62l-core-os-users-and-security--troubleshooting}

| What you see | What to do |
| --- | --- |
| The new password is rejected | Use at least 12 characters from three classes: lowercase, uppercase, digits and symbols. Do not repeat one character more than three times in a row, and avoid dictionary words. |
| The account is locked | Five wrong passwords within 15 minutes lock login for 10 minutes. Wait, or run `sudo faillock --user NAME --reset` as an administrator. |
| SSH logs in but immediately asks for a password change | This is normal on a board whose password has not been changed yet. Complete the change; over SSH the connection then closes, and you log in again with the new password. |
| You cannot run Docker commands without sudo | This is intended. The first user is not in the `docker` group. |
| You are locked out and lost the password | Reinstall the system with the SD card installer. This erases the eMMC. |

## System configuration {#core62l-system-configuration}

These pages explain how Core62L stores data and boots, which settings you can change on the running device, how signed A/B system updates work, and how the watchdog and the real-time clock behave.

### About these pages {#core62l-system-configuration--about-these-pages}

Read the pages in this section when you set up storage, change device settings, install a system update, or rely on the watchdog or the real-time clock in your product. Start with [Storage & boot](#core62l-system-configuration-storage-and-boot) to see where your data lives and how the A/B slots work.

- [Storage & boot](#core62l-system-configuration-storage-and-boot)
- [System settings](#core62l-system-configuration-system-settings)
- [System updates](#core62l-system-configuration-system-updates)
- [Watchdog & RTC](#core62l-system-configuration-watchdog-and-rtc)

### Storage & boot {#core62l-system-configuration-storage-and-boot}

Core62L boots from its 8 GB eMMC. The boot ROM, U-Boot SPL and U-Boot verify the images before they run, and the kernel runs from a read-only, dm-verity-protected root file system. This page explains the boot sequence, the eMMC layout, where your data is kept, and how to boot from an SD card to install or restore the system. For the signing keys and what is and is not enforced on a board that is not locked, see [Secure boot & signing keys](#core62l-low-level-development-secure-boot).

#### Boot sequence {#core62l-system-configuration-storage-and-boot--boot-sequence}

**1.** The boot ROM starts TF-A. BL1 initializes the 1 GiB DDR4 memory, then BL31 starts.
**2.** U-Boot SPL and U-Boot 2026.01 load from the `loader` partition on the eMMC (`mmc0`). They verify the boot images against RSA-4096 signatures before starting them.
**3.** U-Boot prints the boot medium and the active slot, for example `startup: boot medium eMMC (mmc0)` and `startup: mmc0 slot A`. It also checks the SD card (`mmc1`) for an installer payload.
**4.** U-Boot loads the signed kernel FIT with Linux 6.18.38 and starts it.
**5.** The kernel mounts the read-only root file system for the active slot and puts the writable system layer on `/userdata`.

![Boot messages of Core62L on the serial console, from TF-A through U-Boot to the kernel and the login prompt](images/boot-sequence-cead.webp)

Watch the boot on the [serial console](#core62l-low-level-development-serial-console) at 115200 8N1.

#### Full boot log {#core62l-system-configuration-storage-and-boot--full-boot-log}

The following log shows a complete normal start, from power-on to the login prompt. It was recorded on a Core62L-EVM running firmware V1.0.0. Recorded during a restart. Long hash values are left out.

**Output**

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

The `Fixed dependency cycle(s)` lines in the kernel part are information only; the kernel resolved references between display devices.

#### Partition layout {#core62l-system-configuration-storage-and-boot--partition-layout}

The eMMC is divided into A/B system slots and shared data partitions:

| Partition | Device | Size | Contents |
| --- | --- | --- | --- |
| `loader` | `mmcblk0p1` | 15 MiB | `tiboot3.bin`, `tispl.bin`, `u-boot.img`, FAT |
| `boot_a` | `mmcblk0p2` | 32 MiB | Signed kernel FIT for slot A |
| `rootfs_a` | `mmcblk0p3` | 384 MiB | Read-only EROFS root and dm-verity data for slot A |
| `boot_b` | `mmcblk0p4` | 32 MiB | Signed kernel FIT for slot B |
| `rootfs_b` | `mmcblk0p5` | 384 MiB | Read-only EROFS root and dm-verity data for slot B |
| `audit` | `mmcblk0p6` | 32 MiB | Audit log, mounted at `/audit` |
| `persist` | `mmcblk0p7` | 32 MiB | Persistent system data, mounted at `/persist` |
| `userdata` | `mmcblk0p8` | Remaining space | Writable system layer and user data, mounted at `/userdata` |

Slot A is the confirmed system on a new installation and slot B is empty until the first update.

The initial factory image contains only the `loader` partition. U-Boot creates the complete partition table at first boot; the serial console shows `startup: creating complete GPT on mmc0`.

On a running board, `lsblk -o NAME,SIZE,TYPE,FSTYPE,MOUNTPOINT` shows this layout. The 8 GB eMMC appears as `mmcblk0` with eight partitions (`mmcblk0p1` to `mmcblk0p8`):

**On the board**

```bash
lsblk -o NAME,SIZE,TYPE,FSTYPE,MOUNTPOINT
```

**Output**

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

`mmcblk0boot0` and `mmcblk0boot1` are the two small eMMC boot partitions. U-Boot reads the serial number and Ethernet addresses of the board from there. The 4 MB SPI NOR flash on the carrier board appears as `mtdblock0`.

#### Where data is kept {#core62l-system-configuration-storage-and-boot--where-data-is-kept}

| Mount point | Storage | What it holds | After an update |
| --- | --- | --- | --- |
| `/` | Overlay of the read-only slot and `/userdata` | System files, plus everything you write | Slot contents are replaced on the inactive slot; files you changed stay on the writable layer |
| `/userdata` | `mmcblk0p8`, 6.2G with 5.9G available on a new system | User data and the writable system layer | Kept |
| `/persist` | `mmcblk0p7`, 32 MiB | Persistent system data | Kept |
| `/audit` | `mmcblk0p6`, 32 MiB | Audit log | Kept |

The running system is a read-only EROFS image protected by dm-verity. The lower layer is read-only; files you change go to the writable layer on `/userdata`. An update writes only the inactive slot partitions. `/userdata`, `/persist` and `/audit` are not touched by an update and are not rolled back.

Check the free space with `df -h`:

**On the board**

```bash
df -h / /userdata /persist /audit
```

#### Boot from another device {#core62l-system-configuration-storage-and-boot--boot-from-another-device}

The eMMC is the normal boot medium. U-Boot checks the SD card for an installer payload, so you can restore or reinstall the system with an SDFLASH installer card without changing any jumper. If the eMMC is empty, the boot ROM starts the installer from the card directly; no jumper is needed either.

!!! warning "Warning"

    Starting the board with an accepted SDFLASH card erases the eMMC user area without a prompt. Back up your data first, and store installer cards so they cannot be inserted by mistake.


Write the installer card and install the system as described in [Install on the board](#core62l-getting-started-install-os--install-on-the-board). During the install, the serial console shows:

```text
startup: boot medium eMMC (mmc0)
startup: checking SD for flasher.itb
startup: SDFLASH card; starting the flasher
```

Keep the power on until the installer reports `done:` and `written to the eMMC`, then remove the card. The board restarts from eMMC automatically.

An empty slot or a normal data card does not affect eMMC boot. If the installer signature is rejected, U-Boot prints `SDFLASH card not used` and continues from eMMC. While the installer runs, it reports the model as `InHand Core62L (core only)`; the installed system reports `InHand Core62L on Core62L-EVM`.

##### Force a boot from the SD card {#core62l-system-configuration-storage-and-boot--force-a-boot-from-the-sd-card}

Use the jumper method only when the eMMC runs other firmware whose loader does not check the SD card, or when you have replaced the signing keys: firmware signed with the old keys rejects an installer signed with the new ones and prints `SDFLASH card not used`. An empty eMMC starts from the installer card on its own and does not need the jumper. The jumper position applies to Core62L-EVM V1.0 with the 2×20 boot mode header J10 and default eMMC boot.

**1.** Disconnect power. Counting from the pins 1 and 2 end of J10, place a jumper on the 15th pair, pins 29–30. This sets BOOTMODE[9] high. Leave the other jumpers in place.
**2.** Insert the card and power on. The serial console shows:

```text
Trying to boot from MMC2
startup: boot medium SD card (mmc1)
startup: SDFLASH card; starting the flasher
```

**3.** Wait for `done:` and `written to the eMMC`.
**4.** Disconnect power before removing the card and the jumper, then power on again.
**5.** Check for `startup: boot medium eMMC (mmc0)` and the new firmware version.

#### If something does not work {#core62l-system-configuration-storage-and-boot--if-something-does-not-work}

| What you see | What to do |
| --- | --- |
| `SDFLASH card not used` on the serial console | The installer signature was rejected, and the board continues from eMMC. Check the loader version and the card contents, then write the card again. If you replaced the signing keys, or the eMMC runs other firmware whose loader does not check the SD card, install with the J10 jumper as described above. |
| The board starts from the card but the flasher does not run | Check the boot medium line on the serial console. After a key change, or when the eMMC runs other firmware whose loader does not check the SD card, set the J10 jumper on pins 29–30 as described above. |
| Slot B shows `boot status: bad` in `rauc status` | This is normal on a new installation. Slot B is empty until the first update. |

### System settings {#core62l-system-configuration-system-settings}

The Core62L system is a read-only image with a writable layer. You can change the host name, the time zone, network settings and your own password on the running device, and the changes survive a reboot and an update. Only the kernel, the device trees and the security policy are fixed in the image and need a new build.

#### Host name {#core62l-system-configuration-system-settings--host-name}

Show the current host name:

**On the board**

```bash
hostnamectl
```

Set a new host name:

**On the board**

```bash
sudo hostnamectl set-hostname core62l-01
```

Log in again or run `hostnamectl` to confirm the new name. The setting survives a reboot.

#### Time zone {#core62l-system-configuration-system-settings--time-zone}

The board ships with the `Etc/UTC` time zone. Show the current settings:

**On the board**

```bash
timedatectl
```

**Output**

```text
                Time zone: Etc/UTC (UTC, +0000)
```

The full `timedatectl` output and the RTC lines are shown in [Using Core OS](#core62l-core-os-using-core-os).

Set another time zone:

**On the board**

```bash
sudo timedatectl set-timezone Europe/Berlin
```

Run `timedatectl` again and check the `Time zone` line to confirm. Keep the RTC in UTC; the `RTC in local TZ: no` line shows the recommended setting.

#### Network profiles {#core62l-system-configuration-system-settings--network-profiles}

The first Ethernet port `end0` uses IPv4 DHCP; the second port `end1` has the fixed address `192.168.4.100/24`.

See [Network](#core62l-core-os-network) for how to check the connection with `nmcli` and `ip`, and how to change the profiles. Changing network settings may need sudo. A cellular modem dials automatically when a supported modem and a SIM are present; the Network page also covers how to stop the dialing and set the APN.

#### Other settings {#core62l-system-configuration-system-settings--other-settings}

- **Your password**: run `passwd` to change it. The password rules are at least 12 characters from three of the classes lowercase, uppercase, digits and symbols.
- **Audit log**: access events are written to the journal and to a log file; see [Users & security settings](#core62l-core-os-users-and-security).
- **Devices**: the first user can read logs and use serial ports, GPIO, I2C and SPI devices without sudo. The first user is not added to the `docker` group.
- **System services**: you can enable and disable services on the device with `systemctl`; see [Run as a service](#core62l-application-development-build-applications--run-as-a-service).

#### Settings that need a new image {#core62l-system-configuration-system-settings--settings-that-need-a-new-image}

Files you change on the device are kept on the writable layer and survive a reboot and an update; see [Storage & boot](#core62l-system-configuration-storage-and-boot). The following are fixed in the image and are changed only with the SDK:

- Kernel configuration, in the `hardware.config` and `runtime.config` fragments
- Device trees
- The security policy: SSH password login, the password rules and login lockout

Build a new image with the SDK and install it as a signed update. See [System updates](#core62l-system-configuration-system-updates).

### System updates {#core62l-system-configuration-system-updates}

Core62L uses signed A/B updates with RAUC. An update bundle is written to the inactive slot while the system keeps running. After a reboot, the new slot becomes active; if it fails to start, the board returns to the previous slot automatically.

!!! note "Note"

    This procedure has not been tested on a board for this release. The steps follow the update scripts in the SDK.


#### Before you start {#core62l-system-configuration-system-updates--before-you-start}

**1.** Check the running version:

**On the board**

```bash
cat /etc/som-release
```

**Output**

```text
SOM_PRODUCT=Core62L
SOM_VERSION=V1.0.0
SOM_BUILD_TIME=2026-12-23T03:25:49Z
SOM_LAYOUT=ab1
```

**2.** Get the update bundle for Core62L, named `Core62L-<version>.raucb`, for example `Core62L-V1.0.1.raucb`. Download it together with the matching `SHA256SUMS` file and check the bundle against it.
**3.** Copy the bundle to the board:

```bash
scp Core62L-V1.0.1.raucb debian@BOARD_IP:/tmp/
```

**4.** Make sure the board has stable power during the update and the following reboot.

The update writes only to the inactive slot, so the running system is not modified while `rauc install` runs.

!!! note "Note"

    The slot status shown on this page comes from a board running V1.0.0 before its first update. RAUC checks the signature, the product and the version of every bundle with either command below.


#### Install an update {#core62l-system-configuration-system-updates--install-an-update}

**On the board**

```bash
sudo rauc install /tmp/Core62L-V1.0.1.raucb
sudo reboot
```

`rauc install` writes the bundle to the inactive slot and reports its result. The new version starts only after the reboot.

Alternatively, run `sudo somctl update /tmp/Core62L-V1.0.1.raucb`. It does the same as `rauc install` and also adds the result to the audit log.

#### Check the active version {#core62l-system-configuration-system-updates--check-the-active-version}

After the restart, check the slots:

**On the board**

```bash
sudo rauc status
```

**Output**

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

On a new installation the board runs slot A (`Booted from: rootfs.0 (A)`) and slot B shows `boot status: bad` because it is empty until the first update. After an update, `Booted from` names the new slot and its `boot status` must be `good`.

The new slot is confirmed only when first-boot setup is complete, the mounts work and dm-verity is healthy. U-Boot counts the boots of a new slot. After three boots without confirmation it returns to the previous slot.

`sudo somctl status` shows the firmware version and the RAUC status together:

**On the board**

```bash
sudo somctl status
```

#### Rollback {#core62l-system-configuration-system-updates--rollback}

Rollback is automatic. If the new slot cannot be confirmed, the next boot returns to the previous slot after three unconfirmed attempts. No manual command is needed.

The shared loader and the user data are not rolled back. Which data an update keeps is listed in [Where data is kept](#core62l-system-configuration-storage-and-boot--where-data-is-kept).

#### If the update is rejected {#core62l-system-configuration-system-updates--if-the-update-is-rejected}

`rauc install` reports only `Pre-install handler error` when it refuses a bundle. The reason is written to the status output. Run this first:

**On the board**

```bash
sudo somctl status
```

| What you see | What to do |
| --- | --- |
| The bundle version is older than the running version | The default policy rejects downgrades. Install an older version with an SDFLASH installer card instead; see [Downgrade](#core62l-system-configuration-system-updates--downgrade). |
| The bundle is for another product | Use a bundle built for Core62L. RAUC compares the product in the bundle with the board. |
| The bundle signature is not trusted | The bundle was signed with different keys than the ones on the board. Use a bundle signed with the keys the board trusts. |

#### Downgrade {#core62l-system-configuration-system-updates--downgrade}

The default policy rejects firmware older than the running version. `rauc install` and `somctl update` both apply this limit.

!!! warning "Warning"

    To install an older version, write it to the board with an SDFLASH installer card. Starting the board with an accepted installer card erases the eMMC user area. Back up your data first. See [Storage & boot](#core62l-system-configuration-storage-and-boot).


The downgrade policy is part of the signed `security.toml` in the image (`[ota]` with `current`, `minimum` or `none`) and is changed with the SDK, not on the device.

The shared loader is replaced only when the bundle has a higher `LOADER_VERSION`.

### Watchdog & RTC {#core62l-system-configuration-watchdog-and-rtc}

Core62L has an external hardware watchdog and a real-time clock with a backup battery holder on the EVM. This page explains how they work, how to check them and what the time-related boot messages mean.

#### Watchdog {#core62l-system-configuration-watchdog-and-rtc--watchdog}

The watchdog is an external GPIO watchdog. The kernel sets the timeout to 30 seconds, and the boot firmware services it every 7.5 seconds.

You can confirm that the watchdog is running from the boot messages on the [serial console](#core62l-low-level-development-serial-console). Both the SPL boot stage and U-Boot print:

```text
WDT:   Started watchdog with servicing every 7500ms (30s timeout)
```

The same lines appear in the [full boot log](#core62l-system-configuration-storage-and-boot) on the Storage & boot page. If the line is missing from the boot output, contact support before relying on the watchdog for your application.

##### Watchdog in Linux {#core62l-system-configuration-watchdog-and-rtc--watchdog-in-linux}

After the kernel starts, systemd services the watchdog with the 30-second timeout. Your own program cannot open `/dev/watchdog0` at the same time; the open fails with `Device or resource busy`.

!!! note "Note"

    To have the watchdog cover your program, let systemd supervise it. Add `WatchdogSec=30` to the `[Service]` section of the unit file. The program must send `WATCHDOG=1` to systemd within this time, for example with `sd_notify(0, "WATCHDOG=1")`. If it stops, systemd restarts the service, and the hardware watchdog still covers the whole system.


On the Core62L-EVM you can disable the external watchdog with the jumper J9, marked `DIS WTD`, next to the reset buttons. Open: the watchdog stays enabled. Jumper fitted on pins 1 and 2: the watchdog is disabled.

#### Real-time clock {#core62l-system-configuration-watchdog-and-rtc--real-time-clock}

The board has two clocks:

| Device | Clock |
| --- | --- |
| `rtc0` | PCF8563-compatible real-time clock |
| `rtc1` | SoC real-time clock |

The Core62L-EVM carrier has a CR1220 battery holder for the real-time clock. Fit a CR1220 battery so the clock keeps running while the board is powered off.

Read the clock with `timedatectl`; the `RTC time` line is the real-time clock:

**On the board**

```bash
timedatectl
```

**Output**

```text
                 RTC time: Wed 2026-12-23 02:24:17
                Time zone: Etc/UTC (UTC, +0000)
System clock synchronized: yes
```

The full `timedatectl` output is shown in [Using Core OS](#core62l-core-os-using-core-os).

You do not need to set the real-time clock by hand: it is updated from the synchronized system time. Keep the RTC in UTC, as shown by `RTC in local TZ: no`.

#### Time synchronization {#core62l-system-configuration-watchdog-and-rtc--time-synchronization}

The board synchronizes its clock over the network with NTP. On a connected board, `timedatectl` shows `System clock synchronized: yes` and `NTP service: active`.

Check the synchronization state in detail:

**On the board**

```bash
chronyc tracking
date -u
```

#### Boot messages about the clock {#core62l-system-configuration-watchdog-and-rtc--boot-messages-about-the-clock}

| What you see | What it means and what to do |
| --- | --- |
| `low voltage detected, date/time is not reliable until set` | The real-time clock lost power or was never set. Connect the board to the network and wait for time synchronization. If the message returns after every power cycle, check the CR1220 battery in the holder. |

## Application deployment {#core62l-application-deployment}

These pages explain how to deploy your applications on the Core62L: run software packaged as Docker containers, and check which software, modules and peripherals have been tested with the module.

### About these pages {#core62l-application-deployment--about-these-pages}

Start with [Containers](#core62l-application-deployment-containers) if you ship your application as a Docker image. Check [Works with Core62L](#core62l-application-deployment-works-with) to see what has been verified on the board and what has not been tested yet.

- [Containers](#core62l-application-deployment-containers)
- [Partner applications](#core62l-application-deployment-partner-applications)
- [Works with Core62L](#core62l-application-deployment-works-with)

### Containers {#core62l-application-deployment-containers}

Core62L ships with Docker Engine and Docker Compose. You package your application as a container on your computer, copy or pull it on the board, and run it without installing anything on the system.

![Terminal showing docker --version and docker compose version on Core62L](images/containers-on-core62l-615b.webp)

!!! note "Note"

    The Docker Engine and Docker Compose versions below were checked on a Core62L-EVM running firmware V1.0.0 with `docker --version` and `docker compose version`. The examples in this page are generic Docker usage; pulling images from a registry needs Internet access.


#### What is included {#core62l-application-deployment-containers--what-is-included}

| Tool | Version on the board |
|---|---|
| Docker Engine | 26.1.5+dfsg1 |
| Docker Compose | 2.26.1-4 |

Core62L is an Arm 64-bit (`arm64`, also called `aarch64`) system. Pull images that provide an `arm64` variant. Images built only for `amd64` do not run.

Docker commands need `sudo`. The first user `debian` is not in the `docker` group.

#### Run your first container {#core62l-application-deployment-containers--run-your-first-container}

Run the hello-world test image. It is pulled from Docker Hub on first use, so the board needs Internet access:

**On the board**

```bash
sudo docker run --rm hello-world
```

The message confirms that the Docker client, the daemon and the connection to the registry work. With `--rm`, the container is removed when it exits.

#### Use Compose {#core62l-application-deployment-containers--use-compose}

Compose describes one or more services in a `compose.yaml` file and keeps them running. This example serves a static page with nginx on port 8080:

**On the board**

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

`ports` publishes container port 80 on port 8080 of the board, and `volumes` makes the `html` directory available inside the container. From another computer on the network, open `http://BOARD_IP:8080/`.

Run Compose commands in the directory that holds `compose.yaml`:

**On the board**

```bash
sudo docker compose logs -f
sudo docker compose down
```

#### Where data is stored {#core62l-application-deployment-containers--where-data-is-stored}

The root file system is read-only and protected by dm-verity. The writable area is the `userdata` partition, an ext4 partition of 6.4G mounted at `/userdata` (`mmcblk0p8`).

Docker keeps its images, containers and volumes in `/userdata/docker`, so they survive a reboot and a system update.

Anything written inside a container is lost when the container is recreated. Keep application data in a bind mount, for example a folder in your home directory. Check the free space with `df -h /userdata`.

#### Access devices from a container {#core62l-application-deployment-containers--access-devices-from-a-container}

Containers do not see the board's device files by default. Pass the devices a container needs with `--device`:

**On the board**

```bash
sudo docker run --rm -it --device /dev/ttyS1 debian:trixie-slim bash
```

On the host, the `debian` user can already use serial ports, GPIO, I2C and SPI devices without `sudo`; inside a container, access depends on the user in the image. If the container does not run as root, add the matching group with `--group-add`.

The same works for other character devices on the board, such as the I2C, SPI and GPIO device files. See [GPIO & peripherals](#core62l-application-development-gpio-and-peripherals) for the device names. Avoid `--privileged`: it exposes every device and removes most isolation.

#### Start at boot {#core62l-application-deployment-containers--start-at-boot}

Docker starts at boot once containers exist on the board. With `restart: unless-stopped` in your `compose.yaml`, `docker compose up -d` is enough: the container comes back after every reboot until you stop it with `docker compose down`.

#### Troubleshooting {#core62l-application-deployment-containers--troubleshooting}

| What you see | What to do |
|---|---|
| `permission denied` on the Docker socket | Run the command with `sudo`. The first user is not in the `docker` group. |
| `Cannot connect to the Docker daemon` | Check the service with `sudo systemctl status docker --no-pager`. |
| `no matching manifest for linux/arm64` | The image has no Arm 64-bit variant. Pick a multi-architecture image or build your own for `arm64`. |
| Pulling an image times out | The board cannot reach the registry. Check Internet access and DNS. |
| A published port is not reachable | Check `sudo docker compose ps` for the port mapping, and check the board address with `ip -br -4 addr`. |
| The writable area fills up | Remove unused images and containers with `sudo docker system prune`. Keep large data in bind mounts under `/userdata`. |
| The board behaves oddly after changes | Check for failed services with `systemctl --failed --no-pager`. A healthy board lists `0 loaded units listed.` |

#### Related pages {#core62l-application-deployment-containers--related-pages}

- [GPIO & peripherals](#core62l-application-development-gpio-and-peripherals): device names for `--device`.

### Partner applications {#core62l-application-deployment-partner-applications}

This page lists the third-party applications whose steps we have run on real boards. Each entry gives the version, the install steps, the observed result and the board the steps ran on.

!!! note "Test conditions"

    The steps on this page were run on a Core67-EVM with firmware V1.0.0. Core62L firmware V1.0.1 installs the same 350 Debian packages in the same versions, including Docker 26.1.5, so the same commands apply. Node-RED has not been run on a Core62L board yet. The kernel and the processor differ, so expect different start times and memory figures.


#### Node-RED {#core62l-application-deployment-partner-applications--node-red}

Node-RED is a browser-based editor for connecting devices, APIs and online services. Node-RED runs in a Docker container with the official `nodered/node-red` image. The test used the `latest` image, downloaded on 2026-12-26. It contains Node-RED 5.0.12 with Node.js 24.24.0, is built for arm64, and has digest `sha256:00fffe22270e5d7428240f1ba249dcb5ef7559e2744ffe0878d6d5eb94d032c8`.

Docker commands need `sudo`. The reason is on the [Containers](#core62l-application-deployment-containers) page. The board needs access to Docker Hub. If the download times out, configure a registry mirror or a proxy as described in the Docker documentation.

##### Start the container {#core62l-application-deployment-partner-applications--start-the-container}

**1.** Create a named volume for the flows.
**2.** Start the container with port 1880 published and the volume mounted at `/data`.
**3.** Check the container status.

**On the board**

```bash
sudo docker volume create node_red_data
sudo docker run -d --name nodered --restart unless-stopped \
    -p 1880:1880 -v node_red_data:/data nodered/node-red
sudo docker ps
```

The first run downloads the image from Docker Hub. `docker images` shows 695 MB, and the image occupies about 800 MB of storage space in total. The editor is ready after about 9 seconds. `docker ps` first reports `health: starting` and reports `healthy` after about 31 seconds (measured on a Core67-EVM):

**Output**

```text
CONTAINER ID   IMAGE              COMMAND             CREATED          STATUS                    PORTS                                       NAMES
94c2ee6a1979   nodered/node-red   "./entrypoint.sh"   33 seconds ago   Up 31 seconds (healthy)   0.0.0.0:1880->1880/tcp, :::1880->1880/tcp   nodered
```

`--restart unless-stopped` brings the container back when the Docker service restarts.

##### Open the editor {#core62l-application-deployment-partner-applications--open-the-editor}

On a computer in the same network, open `http://BOARD_IP:1880/` in a browser. Find the board address first:

**On the board**

```bash
ip -br -4 address
```

The first visit asks about update notifications and shows a welcome wizard. You can dismiss both.

##### Deploy a first flow {#core62l-application-deployment-partner-applications--deploy-a-first-flow}

Build a flow with two HTTP endpoints. The first endpoint answers a fixed greeting; the second reads the temperature from the board.

**1.** Drag an http in node onto the canvas. Set the method to GET and the URL to `/hello`.
**2.** Add a template node with the content `Hello from Node-RED on this board` and connect the http in node to it.
**3.** Add an http response node and connect the template node to it.
**4.** Drag a second http in node onto the canvas. Set the method to GET and the URL to `/temperature`.
**5.** Add a read file node. Set the filename to `/sys/class/thermal/thermal_zone0/temp` and the output to `a single utf8 string`.
**6.** Add a function node with two lines:

```js
msg.payload = { celsius: Number(msg.payload) / 1000 };
return msg;
```

**7.** Connect the second http in node to the read file node, the read file node to the function node, and the function node to a second http response node.
**8.** Click Deploy.

![Node-RED editor served from a Core67-EVM, showing a flow with two HTTP endpoints](images/node-red-editor-1fa5.webp)

Call both endpoints from your computer (measured on a Core67-EVM):

```bash
curl http://BOARD_IP:1880/hello
curl http://BOARD_IP:1880/temperature
```

**Output**

```text
Hello from Node-RED on this board
{"celsius":50.158}
```

The temperature endpoint reads the internal sensor of the chip through `/sys/class/thermal/thermal_zone0/temp`. The value changes with each call.

##### Protect the editor {#core62l-application-deployment-partner-applications--protect-the-editor}

!!! warning "The editor has no login by default"

    Port 1880 is reachable from the whole network. Set up a login, or restrict the port to the local host, before you leave the board running.


**Set up a login.** These steps were run and checked on the Core67-EVM.

**1.** Create a password hash:

**On the board**

```bash
sudo docker exec -it nodered npx node-red admin hash-pw
```

Enter a password. The command prints one hash line that starts with `$2`.

**2.** Copy the settings file out of the container:

**On the board**

```bash
sudo docker cp nodered:/data/settings.js settings.js
```

**3.** Edit `settings.js`. Remove the `//` in front of each line of the `adminAuth` block and set the value of `password` to the hash from step 1.

**4.** Copy the file back and restart the container:

**On the board**

```bash
sudo docker cp settings.js nodered:/data/settings.js
sudo docker restart nodered
```

With the login active, a request to `/flows` without login returns `401` (measured on a Core67-EVM). The HTTP endpoints of your flows, such as `/hello`, are not protected by the editor login and stay reachable directly.

Node-RED's own security guide is [Securing Node-RED](https://nodered.org/docs/user-guide/runtime/securing-node-red).

**Restrict the port to the local host.** In the `docker run` command, replace `-p 1880:1880` with `-p 127.0.0.1:1880:1880`. Connections from the network are then refused. To reach the editor anyway, open an SSH tunnel from your computer:

```bash
ssh -N -L 18800:127.0.0.1:1880 debian@BOARD_IP
```

Then open `http://127.0.0.1:18800/` in the browser.

##### Update or remove {#core62l-application-deployment-partner-applications--update-or-remove}

To update Node-RED:

**1.** Pull the new image.

**On the board**

```bash
sudo docker pull nodered/node-red
```

**2.** Remove the container.

**On the board**

```bash
sudo docker rm -f nodered
```

**3.** Run the same `docker run` command as in [Start the container](#core62l-application-deployment-partner-applications--start-the-container). The flows stay in the `node_red_data` volume.

Persistence of the flows was tested on the Core67-EVM: after `docker restart`, after removing the container and recreating it with the same volume, and after restarting the Docker service, the flows were still there and the endpoints answered as before. Recovery after a full power cycle of the board has not been tested.

To remove Node-RED completely:

**On the board**

```bash
sudo docker rm -f nodered
sudo docker volume rm node_red_data
```

!!! warning "Removing the volume removes the flows"

    `sudo docker volume rm node_red_data` deletes the flows together with the volume.


##### Resource use {#core62l-application-deployment-partner-applications--resource-use}

With the container idle, measured on a Core67-EVM: the container uses 64 MB of memory and the CPU stays near 0%. That board has 887 MB of usable memory, 647 MB of which were still free with the container running. The Core62L has a single-core Cortex-A53 at 1.25 GHz, while the Core67 in the test has four cores at 1.4 GHz. These figures have not been measured on Core62L.

#### Related pages {#core62l-application-deployment-partner-applications--related-pages}

- [Containers](#core62l-application-deployment-containers): why Docker commands need `sudo`, and how Docker is set up on the board.
- [Works with Core62L](#core62l-application-deployment-works-with): the current verification status of Node-RED on Core62L.

### Works with Core62L {#core62l-application-deployment-works-with}

This page lists what has been tested with Core62L and what has not been tested yet. All checked entries come from tests on one Core62L-EVM running firmware V1.0.0. Inclusion does not imply partner certification or official support by another project.

#### Checked on Core62L {#core62l-application-deployment-works-with--checked-on-core62l}

| Item | What was checked | Guide |
|---|---|---|
| Docker Engine 26.1.5+dfsg1 | Version checked only, with `docker --version` on the board. No container was run in this test. | [Containers](#core62l-application-deployment-containers) |
| Docker Compose 2.26.1-4 | Version checked only, with `docker compose version` on the board. No container was run in this test. | [Containers](#core62l-application-deployment-containers) |
| RS-485 port 1 and port 4, J17 | Loopback wiring on `/dev/ttyS1` and `/dev/ttyS4` at 115200 baud: 20 messages in each direction arrived unchanged | [GPIO & peripherals](#core62l-application-development-gpio-and-peripherals) |
| CAN `can0` and `can1`, J18 | Loopback wiring at 500 kbit/s: frames sent in both directions arrived unchanged; both controllers stayed in ERROR-ACTIVE state | [GPIO & peripherals](#core62l-application-development-gpio-and-peripherals) |
| Ethernet `end0` and `end1` | Both links up; `end0` received a DHCP address, `end1` ran on its fixed address 192.168.4.100/24 | [Network](#core62l-core-os-network) |

The loopback wiring and the test commands for RS-485 and CAN are in [GPIO & peripherals](#core62l-application-development-gpio-and-peripherals). The result of the recorded run:

- RS-485: 20 messages in each direction on `/dev/ttyS1` and `/dev/ttyS4` arrived unchanged.
- CAN: one frame in each direction between `can0` and `can1` arrived unchanged; both controllers stayed in ERROR-ACTIVE state at `bitrate 500000`.

#### Not verified yet {#core62l-application-deployment-works-with--not-verified-yet}

These items are present on the board but have no test record. A detected interface does not prove that it works; see the check scope on [Hardware interfaces](#core62l-hardware-development-hardware-interfaces).

| Item | Status |
|---|---|
| Wi-Fi and Bluetooth module | `wlan0` is present on the EVM. No connection test record. |
| Cellular modem, Mini PCIe socket | The modem shows as `ttyUSB5` (`gsm`) in `nmcli device status` but reports `unavailable`. No data connection test. |
| USB 2.0 host port, J16 | No device test record. |
| CAN FD | The controllers support CAN FD, but no CAN FD test record exists. Only classical CAN at 500 kbit/s was tested. |
| LVDS display output and touch | The LVDS connector always reports `connected` on `card0-LVDS-1`, also without a panel; the status only shows that the display driver is loaded. Check the picture on the panel instead. Rendering and touch were not tested. |
| MIPI DSI on JP1 | The DSI data pins are not connected on the standard EVM. The series resistors are not fitted, and the DSI signals go to the LVDS bridge for J11. Not tested. |
| Third-party RS-485 and CAN devices | Only loopback wiring was tested. Field devices were not. |
| Node-RED in a container | The steps were run on a Core67-EVM, not on Core62L yet. See [Partner applications](#core62l-application-deployment-partner-applications). |

## Application development {#core62l-application-development}

Build applications for the Core62L and run them on the board. Write code that uses the module interfaces, compile it for Arm 64-bit on your computer, copy it to the board and keep it running as a service.

- [GPIO & peripherals](#core62l-application-development-gpio-and-peripherals)
- [Build applications](#core62l-application-development-build-applications)

### GPIO & peripherals {#core62l-application-development-gpio-and-peripherals}

Applications on the Core62L talk to hardware through standard Linux device files. This page lists the device names, shows a minimal example for each interface type on the Core62L-EVM carrier, and explains which access needs `sudo`. For connector positions and the full pin map, see [Hardware interfaces](#core62l-hardware-development-hardware-interfaces).

#### Find device names {#core62l-application-development-gpio-and-peripherals--find-device-names}

Device names as they appear on a Core62L-EVM with firmware V1.0.0:

| Function | Device node | Location on the EVM |
|---|---|---|
| Debug console | `ttyS0` (UART0) | J3, 3-pin header |
| RS-485 port 1 | `/dev/ttyS1` (UART1) | J17 pins 1A, 1B |
| RS-485 port 4 | `/dev/ttyS4` (UART4) | J17 pins 4A, 4B |
| CAN 0 | `can0` (MCAN0) | J18 pins CAN0_H, CAN0_L |
| CAN 1 | `can1` (MCAN2) | J18 pins CAN2_H, CAN2_L |
| I2C | `i2c-0` to `i2c-3` | Buses of the module; touch is on `i2c-2` (I2C1) |
| GPIO | `gpiochip0` to `gpiochip4` | J6, J7, J8 and J10 headers |
| SPI flash | SPI0 | 4 MB SPI NOR flash on the EVM |

The module has more interfaces than the EVM wires out. Pins are shared through multiplexing, so not all interfaces are available at once.

#### GPIO {#core62l-application-development-gpio-and-peripherals--gpio}

List the GPIO controllers with `gpiodetect`. The five controllers of the V1.0.0 image and their line counts are shown in [Hardware interfaces](#core62l-hardware-development-hardware-interfaces). `gpiochip1` is the GPIO0 bank of the processor (`600000.gpio`). The EVM headers map to it as follows:

| Header | Level | Example pins (gpiochip1 offsets) |
|---|---|---|
| J6, 8-pin | 1.8 V | pin 1 = 58, pin 2 = 57 |
| J7, 8-pin | 1.8 V | pin 1 = 4, pin 2 = 3 |
| J8, 8-pin | 3.3 V, pin 7 is 1.8 V | pin 6 = 79, pin 5 = 123 |
| J10, 2 x 20 | 3.3 V on even pins | pin 2 = 22, pin 4 = 21 |

You cannot read a line that another process holds with `gpioset`; it reports busy. To check an output, wire two pins together and read from the other pin. For J8, connect pin 6 (`MCASP0_AXR3`, offset 79) to pin 5 (`MMC1_SDWP`, offset 123). Both are 3.3 V GPIO.

![GPIO loopback wiring on J8, pin 6 to pin 5](images/gpio-j8-loopback-17ad.webp)

Hold the value on pin 6 in one terminal:

**On the board**

```bash
gpioset -c gpiochip1 79=1
```

Read pin 5 from a second terminal:

**On the board**

```bash
gpioget --numeric -c gpiochip1 123
```

!!! note "Note"

    This GPIO example has not been run on a board for this release.


!!! warning "Warning"

    J6 and J7 use 1.8 V logic, and J8 pin 7 is a 1.8 V wake-up input. Do not apply 3.3 V or 5 V to them. J6, J7, J8 and J10 have no ground pin; take ground from J3 pin 3. J10 is not a Raspberry Pi compatible header and has no supply pins. The odd pins of J10 set the boot mode through 1 kΩ resistors; the SDK sets the even pins 2 to 32 as inputs after boot.


#### UART and RS-485 {#core62l-application-development-gpio-and-peripherals--uart-and-rs-485}

The debug console is `ttyS0` at 115200 8N1. The two RS-485 ports share one 5-position terminal block, J17:

| Pins | Port | Linux device | Transmit direction |
|---|---|---|---|
| 1A, 1B | Port 1 | `/dev/ttyS1` (UART1) | Automatic, via the UART1 RTS signal and the kernel RS-485 mode |
| 4A, 4B | Port 4 | `/dev/ttyS4` (UART4) | Automatic, switched in hardware |

Each port has a 120 Ω termination resistor and 750 Ω bias resistors on the board, so place the board at the end of the bus. Pin 3 is the common ground; the ports are not isolated.

To check both ports, wire a loopback from port 1 to port 4: connect 1A to 4A and 1B to 4B. The GND pins stay open.

![RS-485 loopback wiring on J17](images/rs-485-loopback-on-j17-40a0.webp)

Set both ports, send on one port and receive on the other:

**On the board**

```bash
stty -F /dev/ttyS1 115200 raw -echo
stty -F /dev/ttyS4 115200 raw -echo
(timeout 2 cat /dev/ttyS4 &) ; sleep 0.5; echo "hello from port 1" > /dev/ttyS1
```

**Output**

```text
hello from port 1
```

The text appears in the terminal that runs `cat`, which confirms that the automatic transmit direction works. In the recorded test, 20 messages in each direction arrived unchanged.

#### CAN {#core62l-application-development-gpio-and-peripherals--can}

The module has two CAN FD controllers on the EVM. Both start in the `DOWN` state:

**On the board**

```bash
ip -details link show type can
```

```text
4: can0: <NOARP,ECHO> mtu 16 qdisc noop state DOWN mode DEFAULT group default qlen 10
    can state STOPPED (berr-counter tx 0 rx 0) restart-ms 0
```

The port marked CAN2 on the terminal block is `can1` in Linux. Each port has a split termination of 2 x 60.4 Ω on the board; place the board at the end of the bus. Pin 3 is the board ground, and the ports are not isolated.

To check both ports, wire a loopback on J18: connect CAN0_H to CAN2_H and CAN0_L to CAN2_L. The GND pins stay open.

![CAN loopback wiring on J18](images/can-loopback-on-j18-388a.webp)

Bring both ports up at 500 kbit/s, send one frame in each direction and bring them down again:

**On the board**

```bash
sudo ip link set can0 up type can bitrate 500000
sudo ip link set can1 up type can bitrate 500000
timeout 2 candump -n 1 can1 & sleep 0.5; cansend can0 123#DEADBEEF; wait
timeout 2 candump -n 1 can0 & sleep 0.5; cansend can1 321#C0FFEE; wait
sudo ip link set can0 down; sudo ip link set can1 down
```

**Output**

```text
  can1  123   [4]  DE AD BE EF
  can0  321   [3]  C0 FF EE
```

The received frames appear under the `candump` commands. In the recorded test, both controllers stayed in ERROR-ACTIVE state. The loopback was tested with classical CAN at 500 kbit/s only; CAN FD was not tested.

#### I2C and SPI {#core62l-application-development-gpio-and-peripherals--i2c-and-spi}

The board exposes four I2C adapters, `i2c-0` to `i2c-3`; `i2cdetect -l` lists them on your board, and the measured output is in [Hardware interfaces](#core62l-hardware-development-hardware-interfaces). The Linux bus numbers are shifted by one against the processor I2C numbers:

| Linux bus | Processor I2C | Devices |
|---|---|---|
| `i2c-0` | I2C3 | Power-management chip of the module. Do not write to this bus; the `debian` user can write to it without `sudo`. |
| `i2c-1` | I2C0 | Real-time clock at `0x51`, audio codec at `0x1b` |
| `i2c-2` | I2C1 | Display connectors J11 and JP1; touch controller at `0x38` |
| `i2c-3` | I2C2 | LVDS bridge at `0x2c` |

I2C1 is wired to the display connectors J11 and JP1 and is shared between them, so both cannot drive a display at the same time. Check the voltage and address of your device before you write to a bus.

The SDK device tree uses SPI0 for the 4 MB SPI NOR flash on the EVM.

#### ADC {#core62l-application-development-gpio-and-peripherals--adc}

The module provides 4 analog input channels at 1.8 V. On the Core62L-EVM, the four channels measure on-board voltages; there is no external connector for them. The raw values of the channels can be read from the IIO device files of the kernel.

#### Permissions {#core62l-application-development-gpio-and-peripherals--permissions}

The first user `debian` can use serial ports, GPIO, I2C and SPI devices and read logs without `sudo`. Docker is the exception: the user is not in the `docker` group, so container commands need `sudo`. Changing network settings, such as bringing a CAN port up, also needs `sudo`.

#### Related pages {#core62l-application-development-gpio-and-peripherals--related-pages}

- [Hardware interfaces](#core62l-hardware-development-hardware-interfaces): connector positions and the complete pin map.
- [Containers](#core62l-application-deployment-containers): passing these devices into a container.

### Build applications {#core62l-application-development-build-applications}

Compile your application on a computer for the Arm 64-bit target, copy it to the board, and keep it running as a service. Python programs can also run directly on the board.

#### Build on the board {#core62l-application-development-build-applications--build-on-the-board}

The board runs Python 3.13.5 with the `venv` module and pip preinstalled. Create a virtual environment in your home directory and install packages on the board:

**On the board**

```bash
python3 -m venv ~/venv
~/venv/bin/pip install PACKAGE
```

Your home directory is on the writable layer, so the environment survives a reboot and a firmware update.

You can also keep applications under `/userdata`. A new directory there belongs to root, so create it first with:

**On the board**

```bash
sudo install -d -o debian -g debian /userdata/app
```

The `python3-can`, `python3-libgpiod` and `python3-serial` modules are already installed in the system Python, so you can use CAN, GPIO and serial ports from Python without extra packages.

The image contains no C or C++ compiler. Compile C programs with the SDK cross-compiler on your computer.

#### Cross-compile {#core62l-application-development-build-applications--cross-compile}

Install the cross-compiler on your computer and export `CROSS_COMPILE` as described in [Get the SDK](#core62l-low-level-development-get-the-sdk). Then compile with that prefix:

```bash
${CROSS_COMPILE}gcc -O2 -o myapp myapp.c
```

#### Copy to the board {#core62l-application-development-build-applications--copy-to-the-board}

SSH is available once the first password is set in [First boot](#core62l-getting-started-first-boot). Copy the binary from your computer:

```bash
scp myapp debian@BOARD_IP:~
```

The home directory is on the writable layer of the board, so the binary stays after a reboot and after a firmware update.

#### Debug remotely {#core62l-application-development-build-applications--debug-remotely}

The board has `gdbserver` installed. Start it on the board and point it at your program:

**On the board**

```bash
gdbserver :2345 ./myapp
```

On your computer, connect to the board address and port with the gdb of your cross toolchain, using `target remote BOARD_IP:2345`.

#### Run as a service {#core62l-application-development-build-applications--run-as-a-service}

The board uses systemd. To keep the program running in the background and restart it at boot, create a unit file in `/etc/systemd/system/`, then enable and start it:

**On the board**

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

`ExecStart` is the command to run, `User=debian` runs it as the first user, and `Restart=on-failure` makes systemd restart it if it exits. The unit starts at boot through `WantedBy=multi-user.target`. Check the result with:

**On the board**

```bash
systemctl status myapp.service --no-pager
```

`systemctl --failed --no-pager` lists any unit that failed at boot.

!!! note "Note"

    Files you change on the board, including in your home directory, stay on the writable layer after an update, and they hide the updated version of the same system file. Keep your own files there and do not overwrite system files. See [Storage & boot](#core62l-system-configuration-storage-and-boot).


#### Related pages {#core62l-application-development-build-applications--related-pages}

- [Containers](#core62l-application-deployment-containers): run your application as a container instead of a service.
- [GPIO & peripherals](#core62l-application-development-gpio-and-peripherals): device names your application uses.
- [Get the SDK](#core62l-low-level-development-get-the-sdk): clone the SDK repository and install the toolchain.

## Hardware development {#core62l-hardware-development}

This section covers designing with the Core62L system on module and the Core62L-EVM carrier board: interfaces and pinouts, power supply and temperature, dimensions, schematics and hardware revisions.

Start with [Overview & specifications](#core62l-hardware-development-overview) for the module components and the evaluation kit.

- [Overview & specifications](#core62l-hardware-development-overview)
- [Hardware interfaces](#core62l-hardware-development-hardware-interfaces)
- [Power & thermal](#core62l-hardware-development-power-and-thermal)
- [Mechanical](#core62l-hardware-development-mechanical)
- [Schematics](#core62l-hardware-development-schematics)
- [Hardware revisions](#core62l-hardware-development-hardware-revisions)

### Overview & specifications {#core62l-hardware-development-overview}

Core62L is a low-power, cost-effective system on module based on the TI AM62L31 SoC. It runs Debian 13 on a single Arm Cortex-A53 core and suits HMI, industrial control and edge gateway designs.

![Core62L module, component side](images/core62l-top-2300.webp)

#### Main components {#core62l-hardware-development-overview--main-components}

| Component | Part or value |
|---|---|
| SoC | TI AM62L31, single Arm Cortex-A53 @ 1.25 GHz, BGA package |
| Memory | 1 GB DDR4, upgradeable |
| Storage | 8 GB eMMC 5.1, upgradeable |
| Power management | TPS6521402 power architecture |
| Module power input | 3.3 V / 1 A |
| Board-to-board connectors | 2 x HRS DF40C-100DP-0.4V, 0.4 mm pitch, 2 x 100 pins, 200 pins in total |
| Secure boot | Hardware and software capability. Public images are signed with the TI public development key `custMpk` and are for evaluation only; build with your own keys before shipping. This does not mean a device is locked. |

The display output of the module is one MIPI DSI port with 4 lanes. LVDS panels are supported through a bridge chip on the carrier board. The full specification tables for the module and the evaluation board are at the end of this page.

#### Evaluation kit {#core62l-hardware-development-overview--evaluation-kit}

The Core62L-EVK kit contains a Core62L module mounted on the Core62L-EVM evaluation board. The EVM brings the module interfaces out to standard connectors, so you can evaluate the module without designing a carrier board first:

| Kit item | What it gives you |
|---|---|
| Core62L module | The system on module described in this documentation |
| Core62L-EVM evaluation board | 12 V DC input, dual Ethernet, debug UART, 2 x RS-485, 2 x CAN FD, LVDS display with touch, headset jack, USB host, microSD socket, Wi-Fi/Bluetooth and a Mini PCIe socket for 4G |

![Core62L-EVM evaluation board](images/core62l-evm-9571.webp)

The connector locations, pin tables and check commands for the EVM are in [Hardware interfaces](#core62l-hardware-development-hardware-interfaces).

#### Where to go next {#core62l-hardware-development-overview--where-to-go-next}

- [Hardware interfaces](#core62l-hardware-development-hardware-interfaces): connector locations, pin tables, levels and check commands.
- [Power & thermal](#core62l-hardware-development-power-and-thermal): supply requirements and the temperature sensor.
- [Mechanical](#core62l-hardware-development-mechanical): dimensions, mounting holes and connectors.
- [Hardware revisions](#core62l-hardware-development-hardware-revisions): published document versions. The current SDK version is V1.0.1.
- [Resource download](#core62l-resource-download): datasheet, pinout documents and firmware files.

#### Specifications {#core62l-hardware-development-overview--specifications}

| Specification | Value |
| --- | --- |
| Processor | TI AM62L, single-core Arm Cortex-A53 @ 1.25 GHz |
| Memory | 1 GB DDR4 |
| Storage | 8 GB eMMC 5.1 |
| Operating system | Debian 13, Linux 6.18 |
| Interfaces | 3 x CAN FD, 2 x Ethernet, 8 x UART, 2 x USB 2.0, 4 x I2C, 4 x SPI, 1 x MIPI DSI |
| Dimensions | 45 mm x 40 mm |
| Power supply | 3.3 V DC |
| Operating temperature | -25 to 85°C |
| Applications | HMI, industrial control, edge gateway |
| Connector | 2 x 100-pin DF40 board-to-board, 0.4 mm pitch |
| Ethernet | 2 x RGMII/RMII |
| USB | 2 x USB 2.0 |
| UART | 8 x UART |
| CAN | 3 x CAN FD |
| I2C | 4 x I2C |
| SPI | 4 x SPI |
| ADC | 4 x analog input, 1.8 V |
| GPIO | 20 or more |
| Display | 1 x MIPI DSI, 4 lanes |
| Audio | 3 x McASP |
| SD and SDIO | 2 x MMC, SD 3.0 and SDIO 3.0 |
| PWM | 3 x ePWM |
| Capture and encoder inputs | 3 x eCAP, 3 x eQEP |
| Pin multiplexing | Interfaces share pins, so not all are available at once |
| Connector part number | HRS DF40C-100DP-0.4V |
| Carrier board connector | 2 x HRS DF40HC(3.0)-100DS-0.4V, 3 mm mated height |
| Mounting holes | 4 x 2.5 mm diameter, 40 mm x 35 mm spacing |
| Board thickness | 1.6 mm |

#### Software {#core62l-hardware-development-overview--software}

| Item | Value |
| --- | --- |
| SDK version | V1.0.1 |
| SDK repository | https://github.com/inhandnet/Core62L |
| Linux kernel | 6.18.38, TI Linux RT |
| Bootloader | U-Boot 2026.01 |
| Trusted firmware | TF-A 2.14, OP-TEE 4.10 |
| Root file system | Debian 13 (arm64), read-only with a writable layer |
| System update | Signed A/B updates with RAUC |
| Container support | Docker |
| System integrity | Signed boot images and dm-verity |
| Image installation | SD card installer for the eMMC |
| Build host | Ubuntu 24.04 LTS (x86&#95;64) |

#### Evaluation board {#core62l-hardware-development-overview--evaluation-board}

| Item | Value |
| --- | --- |
| Board | Core62L-EVM |
| Kit | Core62L-EVK |
| Kit contents | Core62L module and Core62L-EVM evaluation board |
| Power input | 12 V DC, DC jack (J5) |
| Ethernet | 2 x 10/100 Mbps, RJ45 (J15) |
| Wireless | Wi-Fi and Bluetooth module, Mini PCIe socket for 4G |
| USB | 1 x USB 2.0 Type-A host (J16) |
| Serial ports | 1 x 3.3 V debug UART (J3), 2 x RS-485 (J17) |
| CAN | 2 x CAN FD, terminal block (J18) |
| Display | LVDS, 40-pin FPC (J11), 1024 x 600, I2C touch |
| Audio | 3.5 mm headset jack (J12), TLV320AIC3106 codec |
| Storage | microSD card socket, 4 MB SPI NOR flash |
| Expansion | 40-pin boot mode header (J10), 5 x 8-pin headers |
| RTC | PCF8563-compatible, CR1220 battery holder |

### Hardware interfaces {#core62l-hardware-development-hardware-interfaces}

This page shows how to connect and check each interface on the Core62L-EVM carrier board and the Core62L module. Find the connector in the map, check the signal level, then wire and run the check command.

![Core62L-EVM connector locations](images/core62l-evm-interfaces-e7d3.webp)

!!! warning "Disconnect power before wiring"

    J1 and J2 of the module mix 1.8 V and 3.3 V signals. Do not drive a 1.8 V pin with 3.3 V and do not apply 5 V to any signal pin. J6, J7 and J8 pin 7 of the EVM use 1.8 V logic. Use a level shifter where the voltages differ.


#### Connector map {#core62l-hardware-development-hardware-interfaces--connector-map}

| Ref. | Interface | Connector |
|---|---|---|
| J5 | DC power input, 12 V | DC jack |
| J4 | Alternative power input, 12 V | 2-position terminal block footprint, 3.81 mm |
| J15 | 2 x 10/100 Mbps Ethernet | Dual RJ45 |
| J16 | USB 2.0 host | USB Type-A |
| J3 | Debug UART (UART0) | 1 x 3 header, 2.54 mm |
| J17 | RS-485, 2 ports | 5-position terminal block, 3.5 mm |
| J18 | CAN, 2 ports | 5-position terminal block, 3.5 mm |
| J12 | Headset, CTIA | 3.5 mm jack |
| J11 | LVDS display and touch | 40-pin FPC, 0.5 mm |
| JP1 | MIPI DSI display | 22-pin FPC, 0.5 mm, vertical |
| U33 / U35 | Cellular modem (Mini PCIe) / SIM | Mini PCIe socket / Micro SIM, push-push |
| U7 | microSD card | Card slot |
| J10 | Boot mode and GPIO header | 2 x 20 header, 2.54 mm |
| J6, J7 | 1.8 V GPIO headers | 1 x 8 header, 2.54 mm |
| J8 | 3.3 V GPIO and control header | 1 x 8 header, 2.54 mm |
| J19, J20 | Buffered 8-bit ports | 1 x 8 header, 2.54 mm |
| J9 | Watchdog disable jumper | 1 x 2 header, 2.54 mm |
| SW1 / SW2 | Cold / warm reset buttons | Push button |
| BT1 | RTC backup battery, CR1220 | Battery holder |
| J21, J22, CON1 | Wi-Fi and cellular antennas | RF connectors |
| D12 | Status LED, top, green; power LED, bottom, red | LEDs |
| D22, D23 | Indicators for the two 3.3 V rails | LEDs |

When the board is powered, the bottom LED of D12 lights red; the green status LED is the top one. If the board seems dead, check these LEDs first.

On V1.0.0, the commands and outputs below come from one Core62L-EVM running the V1.0.0 image.

#### The Core62L module {#core62l-hardware-development-hardware-interfaces--the-core62l-module}

The module connects to the carrier through J1 and J2, two HRS DF40 board-to-board connectors with 100 pins each. The [pinout document](#core62l-resource-download) lists every pin with its level, alternate functions and boot mode.

Design points for a carrier board:

- Module power enters on VCC_3V3_MAIN, J2 pins 1, 3, 5, 7 and 9, at 3.3 V. See [Power & thermal](#core62l-hardware-development-power-and-thermal).
- Boot mode pins are J2.34 to J2.48 and J2.52 to J2.66 (even pins). The SoC reads them at reset. With the module pull resistors the module boots from eMMC, with the SD card as backup.
- Reserved pins J2.63, J2.69 and J2.73 must stay unconnected, as must the NC pins.
- I2C0, I2C1 and I2C2 already have 4.7 kΩ pull-ups on the module. I2C2 also has 22 pF to ground. Take this into account before adding pull-ups on the carrier board.
- VDD_MMC1_SD (J1.88) is a power input for the SD card interface. VDDSHV_SD_IO (J1.86) is a power output for MMC1 pull-ups. Do not feed power into it.
- USB VBUS sense pins J1.76 and J1.80 must not receive 5 V directly. Use a resistor divider, as in the USB0 circuit of the Core62L-EVM schematic.
- VCC_3V3_SYS_EN (J1.77) is a module output. On the EVM it switches on the 3.3 V supply of the carrier board circuits.

#### Debug console {#core62l-hardware-development-hardware-interfaces--debug-console}

J3 is a 1 x 3 header with 3.3 V debug UART signals. The console is `ttyS0` at 115200 baud, 8 data bits, no parity, 1 stop bit. Use a 3.3 V USB-UART adapter, not an RS-232 adapter, and do not connect the power pin of the adapter.

| J3 pin | Board mark | Signal | Level |
|---|---|---|---|
| 1 | RX | UART0_RX_3V3 | 3.3 V |
| 2 | TX | UART0_TX_3V3 | 3.3 V |
| 3 | GND | GND | — |

The wiring table for the adapter, the Windows and Linux terminal steps and a first-login example are in [Serial console](#core62l-low-level-development-serial-console).

#### Ethernet {#core62l-hardware-development-hardware-interfaces--ethernet}

J15 carries two 10/100 Mbps RJ45 ports. The port next to the CAN terminal block J18 is `end0`. It gets its address with DHCP by default. The second port is `end1` with the fixed address `192.168.4.100/24` and no default route.

Check the addresses:

**On the board**

```bash
ip -br address
```

On a connected board, `end0` shows the DHCP address and `end1` shows the fixed address. The full output, including `can0`, `can1` and `wlan0`, and the network setup steps are in [Network](#core62l-core-os-network).

#### RS-485 {#core62l-hardware-development-hardware-interfaces--rs-485}

J17 is a 5-position terminal block with two RS-485 ports. Both ports have a 120 Ω termination resistor and 750 Ω bias resistors on the board, so place the board at the end of the bus. The ports are not isolated; pin 3 is the board ground.

| Pin | Board mark | Signal | Linux device |
|---|---|---|---|
| 1 | 1A | Port 1, line A | `/dev/ttyS1` (UART1) |
| 2 | 1B | Port 1, line B | `/dev/ttyS1` (UART1) |
| 3 | G | Common ground | — |
| 4 | 4A | Port 4, line A | `/dev/ttyS4` (UART4) |
| 5 | 4B | Port 4, line B | `/dev/ttyS4` (UART4) |

![RS-485 wiring: J17 pin 1 1A to device A, pin 2 1B to device B, pin 3 G to device ground](images/rs-485-wiring-on-j17-2ac1.webp)

Transmit direction is automatic. Port 1 uses the UART1 RTS signal with the kernel RS-485 mode; port 4 switches direction in hardware. On V1.0.0, the serial device list includes `ttyS1` and `ttyS4`:

**On the board**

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

Only `ttyS0` (the debug console), `ttyS1` and `ttyS4` are wired to connectors. `ttyS7` is reserved for the Bluetooth module. The other `ttyS` devices are created by the kernel but have no external connection.

#### CAN {#core62l-hardware-development-hardware-interfaces--can}

J18 is a 5-position terminal block with two CAN FD ports. Each port has a split termination of 2 x 60.4 Ω on the board, so place the board at the end of the bus. The ports are not isolated; pin 3 is the board ground. The port marked CAN2 is `can1` in Linux.

| Pin | Board mark | Signal | Linux device |
|---|---|---|---|
| 1 | CAN0_H | MCAN0 high | `can0` |
| 2 | CAN0_L | MCAN0 low | `can0` |
| 3 | G | Common ground | — |
| 4 | CAN2_H | MCAN2 high | `can1` |
| 5 | CAN2_L | MCAN2 low | `can1` |

![CAN wiring: J18 pin 1 CAN0_H to device CAN H, pin 2 CAN0_L to device CAN L, pin 3 G to device ground](images/can-wiring-on-j18-f2d0.webp)

Check that both controllers are present:

**On the board**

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

#### USB host and cellular modem {#core62l-hardware-development-hardware-interfaces--usb-host-and-cellular-modem}

J16 is one USB 2.0 Type-A host port. Check that a USB stick is detected with `lsblk`; the image does not include `lsusb`:

**On the board**

```bash
lsblk
```

The Mini PCIe socket U33 carries the USB 2.0 and SIM signals of a cellular modem; PCI Express lanes are not connected. The SIM card sits in the push-push micro SIM holder U35.

!!! warning "The Mini PCIe socket runs at about 3.8 V"

    U33 is supplied with about 3.8 V, not the standard 3.3 V. Use only a modem that accepts about 3.8 V. A card that expects 3.3 V can be damaged.


#### Storage {#core62l-hardware-development-hardware-interfaces--storage}

U7 is the microSD card socket. A 4 MB SPI NOR flash is also on the board; Linux shows it as `mtdblock0`. The eMMC is `mmcblk0`. The partition layout and mount points are in [Storage & boot](#core62l-system-configuration-storage-and-boot).

When the eMMC is empty, the boot ROM starts from the installer card on its own; no jumper is needed. Only when the eMMC holds another bootloader, put a jumper on J10 pins 29 and 30 (marked B9) to force a boot from the SD card. See [Force a boot from the SD card](#core62l-getting-started-install-os--force-a-boot-from-the-sd-card).

!!! warning "The boot jumper is for the installer card only"

    There is no system that runs directly from the card. The card image is the installer, and starting the board with it erases the eMMC user area without a prompt.


#### GPIO headers {#core62l-hardware-development-hardware-interfaces--gpio-headers}

J6 and J7 use 1.8 V logic. J8 uses 3.3 V logic except pin 7, which is 1.8 V. The headers have no ground pin; take ground from J3 pin 3. The signal names below are the default processor functions, not the function in use. The SDK sets the GPIO pins as inputs at boot. For controlling GPIO lines from software, see [GPIO & peripherals](#core62l-application-development-gpio-and-peripherals).

##### J6, 1.8 V GPIO header {#core62l-hardware-development-hardware-interfaces--j6-18-v-gpio-header}

| Pin | Signal | Level | GPIO chip / offset |
|---|---|---|---|
| 1 | CPSW_RGMII1_TD3 | 1.8 V | gpiochip1 / 58 |
| 2 | CPSW_RGMII1_TD2 | 1.8 V | gpiochip1 / 57 |
| 3 | CPSW_RGMII1_RD3 | 1.8 V | gpiochip1 / 64 |
| 4 | CPSW_RGMII1_RD2 | 1.8 V | gpiochip1 / 63 |
| 5 | CPSW_RGMII2_TD3 | 1.8 V | gpiochip1 / 72 |
| 6 | CPSW_RGMII2_TD2 | 1.8 V | gpiochip1 / 71 |
| 7 | CPSW_RGMII2_RD3 | 1.8 V | gpiochip1 / 78 |
| 8 | CPSW_RGMII2_RD2 | 1.8 V | gpiochip1 / 77 |

##### J7, 1.8 V GPIO header {#core62l-hardware-development-hardware-interfaces--j7-18-v-gpio-header}

| Pin | Signal | Level | GPIO chip / offset |
|---|---|---|---|
| 1 | OSPI0_DQ1 | 1.8 V | gpiochip1 / 4 |
| 2 | OSPI0_DQ0 | 1.8 V | gpiochip1 / 3 |
| 3 | OSPI0_CLK | 1.8 V | gpiochip1 / 0 |
| 4 | OSPI0_CSN0 | 1.8 V | gpiochip1 / 11 |
| 5 | NC | — | — |
| 6 to 8 | Do not connect | — | Reserved |

##### J8, 3.3 V GPIO and control header {#core62l-hardware-development-hardware-interfaces--j8-33-v-gpio-and-control-header}

| Pin | Signal | Level | GPIO chip / offset | Description |
|---|---|---|---|---|
| 1 | GPMC0_CSN1 | 3.3 V | gpiochip1 / 42 | GPIO. Enables the J20 buffer when low |
| 2 | GPMC0_CSN0 | 3.3 V | gpiochip1 / 41 | GPIO. Enables the J19 buffer when low |
| 3 | GPMC0_DIR | 3.3 V | gpiochip1 / 40 | GPIO. Direction of the J19 buffer |
| 4 | GPMC0_WPN | 3.3 V | gpiochip1 / 39 | GPIO. Direction of the J20 buffer |
| 5 | MMC1_SDWP | 3.3 V | gpiochip1 / 123 | GPIO |
| 6 | MCASP0_AXR3 | 3.3 V | gpiochip1 / 79 | GPIO |
| 7 | nWAKEUP | 1.8 V | — | Wake-up input, active low. Do not apply 3.3 V |
| 8 | Do not connect | — | — | Reserved |

Check the GPIO controller names on your system:

**On the board**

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

`gpiochip1` is `600000.gpio`, the GPIO0 bank of the processor. Confirm with `gpiodetect` instead of assuming the chip index.

##### J19 and J20, buffered 8-bit ports {#core62l-hardware-development-hardware-interfaces--j19-and-j20-buffered-8-bit-ports}

J19 carries bits 15 to 8 and J20 carries bits 7 to 0 of the GPMC0_AD signals, through SN74ALVC245 buffers at 3.3 V. The signals are the same as the even pins of J10. Both ports are off after boot; drive the enable signal low to connect the header. Direction high is processor to header, direction low is header to processor. Set the processor pins to match the buffer direction before you enable the buffer.

J19 and J20 use 3.3 V logic and have no ground pin. Take ground from J3 pin 3.

| Header | Enable, active low | Direction | Direction without software control |
|---|---|---|---|
| J19 | GPMC0_CSN0, gpiochip1 / 41 | GPMC0_DIR, gpiochip1 / 40 | Output, processor to header |
| J20 | GPMC0_CSN1, gpiochip1 / 42 | GPMC0_WPN, gpiochip1 / 39 | Input, header to processor |

The full pin tables for J19 and J20 are in the [EVM pinout document](#core62l-resource-download).

#### Boot mode header J10 {#core62l-hardware-development-hardware-interfaces--boot-mode-header-j10}

J10 is a 2 x 20 header. It carries the 16 boot mode pins of the module, each pair marked B0 to B15. With no jumper, the module boots from eMMC. If the eMMC is empty, the boot ROM then starts from the microSD card. A jumper on pins 29 and 30 (B9) sets BOOTMODE09 high, and the module boots from the microSD card first. Disconnect power before you fit or remove the jumper, and remove the jumper to return to eMMC boot.

Pins 11, 13 and 15 are marked Do not connect; leave them open. The full pin table for J10 is in the [EVM pinout document](#core62l-resource-download).

This is not a Raspberry Pi compatible header. It has no 3.3 V, 5 V or ground supply pins. Do not attach HAT boards. The even pins use 3.3 V logic and must not drive the boot signals while the board starts. After boot, the SDK sets the even pins 2 to 32 as GPIO inputs.

#### I2C buses {#core62l-hardware-development-hardware-interfaces--i2c-buses}

On V1.0.0, there are four I2C adapters:

**On the board**

```bash
i2cdetect -l
```

```text
i2c-0	i2c      	OMAP I2C adapter               	I2C adapter
i2c-1	i2c      	OMAP I2C adapter               	I2C adapter
i2c-2	i2c      	OMAP I2C adapter               	I2C adapter
i2c-3	i2c      	OMAP I2C adapter               	I2C adapter
```

The Linux bus number is one higher than the processor I2C number:

| Linux bus | Processor bus | Devices |
|---|---|---|
| `i2c-0` | Power management IC on the module | Do not write to this bus. It carries the module power chip, and the `debian` user can write to it without sudo |
| `i2c-1` | I2C0 | RTC at 0x51, audio codec at 0x1b |
| `i2c-2` | I2C1 | Connectors J11 and JP1, touch controller at 0x38 |
| `i2c-3` | I2C2 | LVDS bridge at 0x2c |

I2C1 on the carrier is shared between the LVDS connector J11 and the DSI connector JP1.

#### Display {#core62l-hardware-development-hardware-interfaces--display}

J11 is a 40-pin FPC connector for an LVDS panel with I2C touch. The SDK is set up for a 1024 x 600 panel with VESA 24-bit data mapping, driven by the SN65DSI83 bridge from the module MIPI DSI output. The touch controller has I2C address 0x38.

| J11 pin | Signal | Level |
|---|---|---|
| 1 to 3 | VCC_5V_LCD, panel supply | 5 V |
| 5 | BL_EN, backlight enable | 3.3 V |
| 6 | BL_PWM, backlight PWM | 3.3 V |
| 11 | CTP_RST, touch reset, active low | 3.3 V |
| 12 | CTP_INT, touch interrupt | 3.3 V |
| 20, 21, 23, 24, 26, 27, 29, 30, 32, 33 | LVDS data and clock pairs | LVDS |
| 34, 35 | Touch I2C data and clock | 3.3 V |
| 37 to 39 | VCC3V3_LCD, panel supply | 3.3 V |
| 8, 9, 10, 13, 16, 19, 22, 25, 28, 31 | GND | — |

Check the panel cable orientation before connecting: the metal tabs of the connector are grounded, and a reversed cable can damage the panel.

Check the display status:

**On the board**

```bash
grep -Hs . /sys/class/drm/*/status
```

On V1.0.0 the status line always reads `connected`, also without a panel. It only shows that the display driver is loaded. Check the picture on the panel instead. The display check output and what it means are in [Display & audio](#core62l-core-os-display-and-audio).

JP1 is a 22-pin FPC connector for a MIPI DSI panel. On the standard board the DSI data and clock pins of JP1 are not connected; the series resistors R90 to R92 and R95 to R101 are not fitted, and the DSI signals go to the LVDS bridge for J11. DSI on JP1 and LVDS on J11 are alternatives selected by resistors. I2C1 is shared between J11 and JP1, so both cannot drive a display at the same time.

#### Audio {#core62l-hardware-development-hardware-interfaces--audio}

J12 is a 3.5 mm headset jack with CTIA order (L, R, GND, MIC), driven by the TLV320AIC3106 codec. Check the sound card with `cat /proc/asound/cards`; the output is in [Display & audio](#core62l-core-os-display-and-audio).

#### Wi-Fi, Bluetooth and cellular {#core62l-hardware-development-hardware-interfaces--wi-fi-bluetooth-and-cellular}

The EVM carries a Wi-Fi and Bluetooth module. The Wi-Fi antenna connector is J21, the module antenna connector is CON1, and the cellular antenna connector is J22. On V1.0.0, the system shows the `wlan0` Wi-Fi interface. See [Network](#core62l-core-os-network) for setup.

#### RTC and reset {#core62l-hardware-development-hardware-interfaces--rtc-and-reset}

The RTC backup battery is a CR1220 in holder BT1. The external RTC is PCF8563-compatible. If the RTC lost power, the boot log shows `low voltage detected`; connect to the network and wait for time synchronization.

SW1 (Cold RST) pulls the cold reset input low and SW2 (Warm RST) pulls the warm reset input low. Both inputs are pulled up to 3.3 V on the board.

#### Watchdog {#core62l-hardware-development-hardware-interfaces--watchdog}

The module has an external watchdog. J9 is a 2-pin jumper marked DIS WTD. Open, the external watchdog stays enabled. A jumper on pins 1 and 2 disables it.

#### Check scope {#core62l-hardware-development-hardware-interfaces--check-scope}

The checks above show the devices present on one Core62L-EVM running the V1.0.0 image. RS-485 and CAN passed a loopback test with data transfer on both ports of each; see [Works with Core62L](#core62l-application-deployment-works-with). USB host and cellular data transfer have not been tested yet. A running driver does not prove that an interface works; test each interface you need on your carrier board.

### Power & thermal {#core62l-hardware-development-power-and-thermal}

This page gives the supply requirements of the Core62L module and the Core62L-EVM carrier board, and shows how to read the board temperature.

#### Power supply {#core62l-hardware-development-power-and-thermal--power-supply}

##### Core62L module {#core62l-hardware-development-power-and-thermal--core62l-module}

| Item | Value |
|---|---|
| Input voltage | 3.3 V DC on VCC_3V3_MAIN |
| Input current | 3.3 V / 1 A |
| Input pins | J2 pins 1, 3, 5, 7 and 9 |
| Power architecture | TPS6521402 |

The module power enters through the board-to-board connectors. A carrier board must supply a regulated 3.3 V to J2 pins 1, 3, 5, 7 and 9. VCC_3V3_SYS_EN (J1.77) is a module output that can switch the carrier 3.3 V rail; on the EVM it switches on the 3.3 V supply of the carrier board circuits.

##### Core62L-EVM evaluation board {#core62l-hardware-development-power-and-thermal--core62l-evm-evaluation-board}

| Item | Value |
|---|---|
| Input voltage | 12 V DC |
| Input connector | DC jack J5, centre contact positive |
| Alternative connector | J4, 2-position terminal block footprint, 3.81 mm |

J5 pins 1 and 2 are ground, pin 3 is VIN+ at 12 V. J4 pin 1 is VIN+, pin 2 is ground. J4 and J5 feed the same input, so use only one of them at a time. The J4 terminal block may not be fitted on your board. The board is marked 12V next to J5.

#### Power-up notes {#core62l-hardware-development-power-and-thermal--power-up-notes}

**1.** Remove any SDFLASH installer card before you turn on the power.

!!! warning "An SDFLASH card erases the eMMC"

    Starting the board with an accepted SDFLASH card erases the eMMC user area without a prompt.


**2.** Check the watchdog jumper J9 (marked DIS WTD). Open, the external watchdog stays enabled. A jumper on pins 1 and 2 disables it.
**3.** Connect the 12 V supply to J5. Boot messages appear on the debug console.
**4.** The board boots from eMMC by default. If the eMMC is empty, the boot ROM starts from the installer card on its own, without a jumper. Put a jumper on J10 pins 29 and 30 only if the bootloader in the eMMC does not check the SD card, or if the signing keys were changed; this forces boot from the microSD card. Disconnect power before you fit or remove the jumper. See *Force a boot from the SD card* in [Install the OS](#core62l-getting-started-install-os).

!!! warning "The boot jumper is for the installer card only"

    There is no system that runs directly from the card. The card image is the installer, and starting the board with the jumper fitted erases the eMMC user area.


The reset buttons pull the reset inputs low: SW1 (Cold RST) for a cold reset, SW2 (Warm RST) for a warm reset.

If the boot log shows `low voltage detected, date/time is not reliable until set`, the RTC lost power or was never set. Connect to the network and wait for time synchronization. If the message returns after a power cycle, check the RTC backup supply (CR1220 in holder BT1).

#### Read the temperature {#core62l-hardware-development-power-and-thermal--read-the-temperature}

The kernel exposes thermal zones in `/sys/class/thermal`. Read the zone type and its temperature:

**On the board**

```bash
grep -Hs . /sys/class/thermal/thermal_zone*/type /sys/class/thermal/thermal_zone*/temp
```

```text
/sys/class/thermal/thermal_zone0/type:wkup0-thermal
/sys/class/thermal/thermal_zone0/temp:42693
```

The `temp` value is in millidegrees Celsius. The zone `wkup0-thermal` is an on-chip sensor reading, not the ambient temperature.

Power consumption figures and a thermal design guide are not published with V1.0. Contact us for power consumption data and thermal design guidance. Size the carrier supply from the module rating of 3.3 V / 1 A plus your carrier circuits.

### Mechanical {#core62l-hardware-development-mechanical}

This page gives the module outline, mounting holes and connector heights for planning a carrier board and enclosure.

A photo of the module is in [Overview & specifications](#core62l-hardware-development-overview).

#### Dimensions and mounting {#core62l-hardware-development-mechanical--dimensions-and-mounting}

| Item | Value |
|---|---|
| Board outline | 45 mm x 40 mm |
| Board thickness | 1.6 mm |
| Mounting holes | 4 x 2.5 mm diameter |
| Mounting-hole spacing | 40 mm x 35 mm |
| Board-to-board connectors | 2 x HRS DF40, 0.4 mm pitch, 2 x 100 pins, 200 pins in total |

!!! warning "Reference dimensions only"

    The datasheet states that all dimensions are approximate, for reference only, and must not be used for production or machining. Dimensions can change without notice. Use the datasheet values for space planning only. For the confirmed mechanical drawing of the module, contact us.


#### Connectors and stacking height {#core62l-hardware-development-mechanical--connectors-and-stacking-height}

| Item | Value |
|---|---|
| Module connector | 2 x HRS DF40C-100DP-0.4V, 0.4 mm pitch |
| Carrier board connector | 2 x HRS DF40HC(3.0)-100DS-0.4V |
| Mated height | 3 mm |

Allow clearance above and below the module for the 3 mm mated height plus component heights on both boards.

#### Design files {#core62l-hardware-development-mechanical--design-files}

Download from [Resource download](#core62l-resource-download):

- Module DXF, with the board outline, the mounting holes and the pads of both connectors. Use it to place the connectors and holes on your carrier board.
- EVM dimension drawing, for the connector positions and outline of the Core62L-EVM.
- EVM STEP 3D model, for enclosure and carrier board fit checks.
- Core62L datasheet with the module dimension drawing, and the pinout documents.

Use the EVM drawing and STEP model to plan connector cutouts and enclosure fit. The module dimension drawing in the datasheet is for reference only and is not a production drawing; contact us for the confirmed module drawing. The pinout document tells you to take the footprint from the mechanical drawing.

### Schematics {#core62l-hardware-development-schematics}

This page lists the published schematic files and shows where to find each circuit in the Core62L-EVM schematic.

#### Files {#core62l-hardware-development-schematics--files}

| Document | Version | Where to get it |
|---|---|---|
| Core62L-EVM schematic | V1.0 | [Resource download](#core62l-resource-download) |
| Core62L-EVM component placement map | V1.0 | [Resource download](#core62l-resource-download) |

A schematic of the Core62L module itself is not published. Use the [Core62L pinout document](#core62l-resource-download) for module signals, levels and boot mode pins.

#### Sheet index {#core62l-hardware-development-schematics--sheet-index}

Sheet index of the Core62L-EVM schematic V1.0. The full sheet list is in the schematic itself.

| Sheet | Circuits |
|---|---|
| 5 | DC power input J5, alternative power input J4, debug UART J3 |
| 7 | GPIO headers J6, J7, J8, watchdog disable jumper J9 |
| 8 | Boot mode and GPIO header J10, buffered 8-bit ports J19 and J20 |
| 11, 12 | LVDS display J11, MIPI DSI display JP1 |
| 19 | Reset buttons SW1 and SW2 |
| 21 | RS-485 J17 |
| 22 | CAN J18 |

#### How to use them {#core62l-hardware-development-schematics--how-to-use-them}

**1.** Check that the schematic revision matches your board revision. The V1.0 documents apply to Core62L-EVM V1.0. See [Hardware revisions](#core62l-hardware-development-hardware-revisions).
**2.** Find the connector in the [Hardware interfaces](#core62l-hardware-development-hardware-interfaces) connector map, then trace its circuit on the sheet above.
**3.** Use the schematic for circuit design details that the pin tables do not show. For example, the module pinout note on USB VBUS sensing refers to the resistor divider in the USB0 circuit of the Core62L-EVM schematic.
**4.** Do not treat a drawn circuit as a tested function. Test each interface on the target carrier.

### Hardware revisions {#core62l-hardware-development-hardware-revisions}

This page lists the published V1.0 documents and shows how to identify your board and its software.

#### Published documents {#core62l-hardware-development-hardware-revisions--published-documents}

| Document | Version | Note |
|---|---|---|
| Core62L Datasheet | V1.0 | Product overview, hardware and software specifications |
| Core62L pinout | V1.0, issued 2026-12-22 | Module J1/J2 pins, levels, alternate functions, boot mode |
| Core62L-EVM pinout | V1.0, issued 2026-12-22 | EVM connectors and pin tables, board revision V1.0 |
| Core62L SDK | V1.0.1 | Firmware images, update bundle and source; see the [SDK repository](https://github.com/inhandnet/Core62L) |

All documents are available from [Resource download](#core62l-resource-download).

#### Identify your board {#core62l-hardware-development-hardware-revisions--identify-your-board}

- The module model is Core62L31: TI AM62L31, single Cortex-A53, 1 GB DDR4, 8 GB eMMC 5.1.
- The EVM pinout document applies to Core62L-EVM board revision V1.0. The SD-card boot instructions in the SDK apply only to Core62L-EVM V1.0 with the 2 x 20 J10 header; check the carrier documentation if your board differs.
- Contact us for the location of the board revision marking and how to read it.
- The installed system reports the carrier in the device tree. On a Core62L-EVM this is `InHand Core62L on Core62L-EVM`; the SD installer, which uses only SOM hardware, reports `InHand Core62L (core only)`.

#### Identify the software {#core62l-hardware-development-hardware-revisions--identify-the-software}

Check the firmware version and product:

**On the board**

```bash
cat /etc/som-release
```

The output includes `SOM_PRODUCT=Core62L` and `SOM_VERSION=V1.0.0`. `sudo somctl status` shows the firmware version and the RAUC status together.

!!! note "Note"

    The `SOM_VERSION=V1.0.0` line is a captured example from an earlier build. The current release is V1.0.1. Your board reports the version that it actually runs.


Check the operating system and kernel:

**On the board**

```bash
grep PRETTY_NAME /etc/os-release
uname -srmo
```

The operating system line reads `PRETTY_NAME="Debian GNU/Linux 13 (trixie)"`. The full outputs of both commands are in [Using Core OS](#core62l-core-os-using-core-os).

The U-Boot version appears in the first lines of the serial console at boot, for example `2026.01-core62l-1.0.0`. Match the firmware version to the image file names in [Resource download](#core62l-resource-download).

## Compliance {#core62l-compliance}

This section lists the compliance information for the Core62L system on module: certifications, declarations and test reports, and notes for building the module into a final product. It also collects the safety information for powering and handling the module and the Core62L-EVM evaluation board.

- [Certifications](#core62l-compliance-certifications)
- [Declarations & test reports](#core62l-compliance-declarations)
- [Integration notes](#core62l-compliance-integration-notes)
- [Regulatory & safety information](#core62l-compliance-regulatory-and-safety)

### Certifications {#core62l-compliance-certifications}

Coming soon.

### Declarations & test reports {#core62l-compliance-declarations}

Coming soon.

### Integration notes {#core62l-compliance-integration-notes}

This page is for customers who build the Core62L module into their own product. It lists what to keep in mind for the certification of that product. It does not state any certification results for the module.

As of 2026-12-26, no certification certificates or test reports for the Core62L module have been published. Do not assume that the module carries any approval.

#### What the module is and is not {#core62l-compliance-integration-notes--what-the-module-is-and-is-not}

The Core62L module is a component with two board-to-board connectors. It has no enclosure, no power supply of its own and no antenna. Your carrier board, enclosure, power supply and cables are part of what gets certified.

The module itself has no radio. The Wi-Fi and Bluetooth module (RTL8821CS) sits on the Core62L-EVM carrier board. The Core62L module therefore has no radio certification number and no antenna requirements of its own.

The Core62L-EVM is for evaluation. Its layout, connectors and test results are not a reference conclusion for a final product or a certification sample.

#### Plan the certification of your product {#core62l-compliance-integration-notes--plan-the-certification-of-your-product}

The certification of the final product is done on the whole product, by you as the manufacturer of that product. Plan it with the final hardware and the final software:

- Choose the target markets first, because they decide which test scope applies.
- Reserve time for the tests in your project schedule.
- Keep the module documentation at hand. If you need module data to support your certification, [contact us](https://developer.inhand.com/contact/).

This page gives planning advice only. It does not replace the requirements of the test labs or authorities in your markets.

#### Design points that affect EMC and safety {#core62l-compliance-integration-notes--design-points-that-affect-emc-and-safety}

These points about the module come from the hardware documentation. Check them on your carrier board:

| Point | Value | Where |
|---|---|---|
| Main supply | 3.3 V, 1 A, on VCC_3V3_MAIN, J2 pins 1, 3, 5, 7 and 9 | [Power & thermal](#core62l-hardware-development-power-and-thermal) |
| Operating temperature | -25 to 85 °C | [Power & thermal](#core62l-hardware-development-power-and-thermal) |
| Board-to-board connector | 2 x 100 pins, 3 mm mated height | [Mechanical](#core62l-hardware-development-mechanical) |
| Signal levels | 1.8 V and 3.3 V signals are mixed on J1 and J2 | [Hardware interfaces](#core62l-hardware-development-hardware-interfaces) |

Because 1.8 V and 3.3 V signals share the same connectors, keep the two domains apart in your carrier routing and respect the level limits of each pin.

General advice for the carrier design:

- Connect all ground pins of the module connectors to a solid ground plane.
- Route high-speed differential pairs with controlled impedance.
- Place ESD and surge protection on external interfaces, close to the connector.
- Plan for thermal headroom around the module.

#### If your product has a radio {#core62l-compliance-integration-notes--if-your-product-has-a-radio}

The module has no radio of its own. If you add a wireless module to your carrier board:

- Use the certification documents of the wireless module vendor for that module.
- Follow the vendor's integration instructions for antenna selection, module placement and routing.
- Label the product as the vendor's integration instructions require.

#### Labels and documents {#core62l-compliance-integration-notes--labels-and-documents}

Keep the product identification consistent across the product:

- Record the model and hardware version of the module, and the firmware version on the board.
- Prepare the product label with your own product name and marking; the module markings alone do not identify your product.
- Archive the carrier schematic, the bill of materials and the firmware version that the certification samples ran.

#### Before you send samples to a test lab {#core62l-compliance-integration-notes--before-you-send-samples-to-a-test-lab}

Check that you have:

- Module model and hardware version
- Firmware version, shown by `cat /etc/som-release`
- Carrier board schematic
- Power adapter model
- List of all cables and peripherals used in the tests
- Enclosure and cooling method as used in the final product
- Certification documents of the wireless module, if your product has a radio
- A test program that makes all interfaces work at the same time

#### Related pages {#core62l-compliance-integration-notes--related-pages}

- [Hardware interfaces](#core62l-hardware-development-hardware-interfaces): connector map, signal levels and the 1.8 V / 3.3 V mix on J1 and J2.
- [Power & thermal](#core62l-hardware-development-power-and-thermal): supply requirements and operating temperature.
- [Mechanical](#core62l-hardware-development-mechanical): module dimensions and connector heights.

### Regulatory & safety information {#core62l-compliance-regulatory-and-safety}

This page lists the power, handling and electrical safety information for the Core62L module and the Core62L-EVM evaluation board.

#### Power supply {#core62l-compliance-regulatory-and-safety--power-supply}

The module takes 3.3 V DC on `VCC_3V3_MAIN` (J2 pins 1, 3, 5, 7 and 9) and is specified for 3.3 V / 1 A. Power management on the module uses a TPS6521402.

The Core62L-EVM takes 12 V DC through the J5 DC jack. A 2-position terminal block footprint (J4, 3.81 mm) is provided as an alternative power input.

The module is rated for an operating temperature of -25 to 85 °C.

#### Signal levels {#core62l-compliance-regulatory-and-safety--signal-levels}

The module connectors J1 and J2 mix 1.8 V and 3.3 V signals.

!!! warning "Warning"

    Do not apply 5 V to any signal pin. Do not drive a 1.8 V pin with 3.3 V. Use a level shifter where the voltages differ.


USB data and MIPI DSI are differential pairs, not general-purpose I/O. The ADC0 inputs are analog and use 1.8 V.

On the evaluation board, the J6 and J7 GPIO headers and pin 7 of J8 use 1.8 V logic. Do not apply 3.3 V or 5 V to them.

The debug UART on J3 uses 3.3 V signals. Do not use an RS-232 adapter or 5 V signals, and do not connect the power pin of the USB to serial adapter.

Do not connect 5 V VBUS directly to the USB VBUS sense pins J1.76 and J1.80. Use a resistor divider, as in the USB0 circuit of the Core62L-EVM schematic.

`VDDSHV_SD_IO` (J1.86) is a power output for the MMC1 pull-ups on the carrier board. Do not feed power into it.

#### Connecting equipment {#core62l-compliance-regulatory-and-safety--connecting-equipment}

!!! warning "Warning"

    Disconnect power before you connect or move a wire, jumper or flat cable.


Do not connect the reserved pins J2.63, J2.69 and J2.73, and leave the pins marked NC open.

The boot mode pins (J2.34 to J2.48 and J2.52 to J2.66, even pins) are read by the SoC at reset to select the boot device. Circuits on the carrier board must not change their level at that time.

#### Installer cards and data loss {#core62l-compliance-regulatory-and-safety--installer-cards-and-data-loss}

!!! warning "Warning"

    Starting the board with an accepted SDFLASH card erases the eMMC user area without a prompt. Remove installer cards before normal power-on and store them safely.


## Low-level development {#core62l-low-level-development}

Use this section to build the Core62L firmware from source with the SDK, get a serial console, and check a board before you deploy it. It also covers the signing keys used for secure boot.

Start with [Get the SDK](#core62l-low-level-development-get-the-sdk) if you want to compile boot firmware, the kernel or the root file system yourself. Start with [Serial console](#core62l-low-level-development-serial-console) or [Board checks](#core62l-low-level-development-board-checks) if you only want to inspect a running board.

- [Get the SDK](#core62l-low-level-development-get-the-sdk)
- [Build from source](#core62l-low-level-development-build-from-source)
- [Customize the SDK](#core62l-low-level-development-customize)
- [Serial console](#core62l-low-level-development-serial-console)
- [Secure boot & signing keys](#core62l-low-level-development-secure-boot)
- [Board checks](#core62l-low-level-development-board-checks)

### Get the SDK {#core62l-low-level-development-get-the-sdk}

The Core62L SDK builds the boot firmware, the Linux kernel and the Debian root file system for the Core62L SOM and the Core62L-EVM carrier. This page prepares a build host for the SDK.

#### What is in the SDK {#core62l-low-level-development-get-the-sdk--what-is-in-the-sdk}

| Directory | Contents |
| --- | --- |
| `board-support/` | TF-A, OP-TEE, U-Boot and kernel sources, TI firmware |
| `configs/` | Kernel fragments and `security.toml` |
| `filesystem/` | Base package list, system overlay, initramfs, SD installer |
| `layout/` | A/B partition layout |
| `rootfs/` | Account setup and standalone SD image files |
| `scripts/` | Build, image, signing and check entry points |
| `tests/` | Host tests |

The build entry points are in `scripts/`. The SDK has no top-level Makefile.

#### Host requirements {#core62l-low-level-development-get-the-sdk--host-requirements}

| Item | Requirement |
| --- | --- |
| OS | Ubuntu 24.04 LTS (x86_64) |
| Filesystem | Case-sensitive, with symbolic link support |
| Paths | No whitespace in the source, tool or output paths |
| Privileges | Build as a normal user. Package installation and root file system assembly use sudo. |

Use Bash and the system Python. Exit any active Python virtual environment.

#### Clone the repository {#core62l-low-level-development-get-the-sdk--clone-the-repository}

Changelog generation needs the full Git history, so do not use a shallow clone. Check out the release tag after cloning:

```bash
git clone https://github.com/inhandnet/Core62L.git
cd Core62L
git checkout --detach V1.0.1
git config --local core.hooksPath .githooks
git config --local commit.template .github/commit-template.txt
```

Run the commands on the rest of this page from the repository root.

#### Install the host packages {#core62l-low-level-development-get-the-sdk--install-the-host-packages}

Read the package script before you run it. The second script builds the RAUC 1.13 host tool used for update bundles:

```bash
cat scripts/ci-prepare-host.sh
bash scripts/ci-prepare-host.sh
export RAUC=$(bash scripts/setup-rauc.sh "$PWD/out/rauc")
```

To reuse RAUC in a new terminal, run `export RAUC="$PWD/out/rauc/bin/rauc"`.

#### Install the toolchain {#core62l-low-level-development-get-the-sdk--install-the-toolchain}

The installer downloads Arm GNU Toolchain 15.2.Rel1 for AArch64 and verifies its SHA-256:

```bash
export PATH="/usr/bin:/bin:/usr/sbin:/sbin:$PATH"
gcc=$(bash scripts/setup-toolchain.sh "$PWD/out/compiler")
export CROSS_COMPILE="${gcc%gcc}"
"${CROSS_COMPILE}gcc" -dumpmachine
"${CROSS_COMPILE}gcc" -dumpfullversion
```

The first check prints `aarch64-none-linux-gnu`, the second a 15.2.x version. To reuse the compiler in a new terminal:

```bash
export PATH="/usr/bin:/bin:/usr/sbin:/sbin:$PATH"
export CROSS_COMPILE="$PWD/out/compiler/arm-gnu-toolchain-15.2.rel1-x86_64-aarch64-none-linux-gnu/bin/aarch64-none-linux-gnu-"
```

!!! note "Note"

    For an offline install, pass the original Arm archive as the second argument to `setup-toolchain.sh`. For an offline boot build, set `SOM_FIXTURE_CACHE` to a directory with the public inputs listed in `scripts/prepare-dev-inputs.sh`. Both are checked against pinned digests.


#### Download the base root file system {#core62l-low-level-development-get-the-sdk--download-the-base-root-file-system}

The Debian 13 arm64 base archive `filesystem/debian/debian13-arm64-base.tar.zst` is stored with Git LFS. Download it after cloning:

```bash
git lfs install --skip-repo
git lfs pull
```

If the file is still an LFS pointer, the build stops and tells you to run `git lfs pull`.

#### Check the setup {#core62l-low-level-development-get-the-sdk--check-the-setup}

Both tools must respond before you start a build:

```bash
"${CROSS_COMPILE}gcc" -dumpfullversion
"$RAUC" --version
cat filesystem/debian/base.sha256
```

The compiler prints a 15.2.x version and RAUC prints its version. `base.sha256` is the digest that the build checks the base archive against. On a new terminal, set `PATH`, `CROSS_COMPILE` and `RAUC` again, as in the steps above, before you run any build command.

### Build from source {#core62l-low-level-development-build-from-source}

This page builds the Core62L firmware with the SDK. Set up the build host first, as described in [Get the SDK](#core62l-low-level-development-get-the-sdk). Run the commands from the repository root.

#### Build everything {#core62l-low-level-development-build-from-source--build-everything}

The default build signs the boot chain, the FIT images and the update bundle with the public TI `custMpk` development key. Use the default images for evaluation and development only. Before you ship a product, build with your own keys, as described in [Secure boot & signing keys](#core62l-low-level-development-secure-boot).

Use a new `OUT` directory for every full build. The build creates it itself and stops if it already exists:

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

To rebuild only the images after a security policy or root file system change, keep `OUT`, `BASE`, `VER` and any `KEYS` setting, and use a new `BUILD_DIR`:

```bash
export BUILD_DIR="$HOME/som-images-02"
export POLICY="$PWD/configs/security.toml"
bash scripts/build-ab.sh images
(cd "$BUILD_DIR/package/images" && sha256sum -c SHA256SUMS)
```

`VER` sets the firmware version. The released V1.0.0 firmware has been tested on a board. A fresh V1.0.1 build has not: its images contain a `PENDING-VALIDATION.txt` file until it passes board testing.

#### Build the boot firmware {#core62l-low-level-development-build-from-source--build-the-boot-firmware}

The full build already includes these steps. Use this section to check boot firmware changes separately. Set `CROSS_COMPILE` first, as in [Get the SDK](#core62l-low-level-development-get-the-sdk):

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

!!! warning "Warning"

    These files are for the standalone SD development image, not for the A/B system that runs on the board. Do not copy them to the board; the board does not boot from them. The loader for the board is built by `build-ab-uboot.sh` and packaged by the full firmware build above.


| File under `$OUT/boot` | Contents |
| --- | --- |
| `tiboot3.bin` | BL1, TI system firmware, board configuration and certificate |
| `tispl.bin` | BL31, BL32, SPL, TI system firmware, board configuration and certificate |
| `u-boot.img` | U-Boot, its device tree and FIT hashes |

TF-A initializes the 1 GiB DDR4 module. Changing the Linux memory node alone does not support another memory size.

#### Build the kernel {#core62l-low-level-development-build-from-source--build-the-kernel}

Continue in the same terminal:

```bash
bash scripts/build-linux.sh
dtb="$OUT/linux/arch/arm64/boot/dts/ti/k3-am62l3-evm.dtb"
/usr/bin/python3 -I scripts/check-linux.py "$dtb" AM62L31
cat "$OUT/linux/include/config/kernel.release"
```

| File under `$OUT/linux` | Contents |
| --- | --- |
| `arch/arm64/boot/Image` | Kernel image |
| `arch/arm64/boot/dts/ti/k3-am62l3-*.dtb` | Core62L device trees |
| `modules.order`, `**/*.ko` | Module list and kernel modules |

To check a device tree change only, build the device trees in a separate directory. This output cannot be used to assemble an image:

```bash
(
  set -e
  export OUT="$PWD/out/dtb-only"
  bash scripts/build-linux.sh dtb
  /usr/bin/python3 -I scripts/check-linux.py \
    "$OUT/linux/arch/arm64/boot/dts/ti/k3-am62l3-evm.dtb" AM62L31
)
```

#### Build output {#core62l-low-level-development-build-from-source--build-output}

| File | Purpose |
| --- | --- |
| `Core62L-SDFLASH-*.img.xz` | SD card installer. Verifies the board, target and payload, then writes the eMMC. |
| `Core62L-BURN-*.img` | Initial eMMC user area image. The same image is embedded in SDFLASH. |
| `Core62L-*.raucb` | Signed update for a system that already uses this A/B layout. |
| `SHA256SUMS` | Checksums for detecting transfer errors. |

The build verifies the partition table, U-Boot environment, boot certificates, FIT signatures, dm-verity and RAUC contents.

#### Write your build to the board {#core62l-low-level-development-build-from-source--write-your-build-to-the-board}

Your build produces the same `Core62L-SDFLASH-*.img.xz` installer as the released image, so writing the card is the procedure in [Install the OS](#core62l-getting-started-install-os).

##### Install on a board that runs the A/B loader {#core62l-low-level-development-build-from-source--install-on-a-board-that-runs-the-ab-loader}

With the default firmware on the board, insert the card and power on with the normal eMMC boot setting. The loader checks the card and starts the flasher.

With your own signing keys this changes: the loader on the board was built with the default keys and rejects your card. U-Boot prints `SDFLASH card not used` and continues from eMMC; nothing is written. Install your build with the boot-mode jumper instead:

**1.** Disconnect power.
**2.** On J10, the 2 x 20 boot-mode header, place a jumper on pins 29 and 30, marked B9. This selects microSD card boot. Leave the other jumpers in place.
**3.** Insert the card and power on. Check for `startup: boot medium SD card (mmc1)` and `SDFLASH card; starting the flasher` on the serial console.
**4.** Wait for `done:` and `written to the eMMC`.
**5.** Disconnect power before you remove the card and the jumper, then power on again.

An empty eMMC starts from the installer card on its own, without the jumper. Use the jumper method only on a board that runs other firmware and whose bootloader does not check the SD card. Disconnect power before you fit or remove the jumper.

The installer reports the model as `InHand Core62L (core only)` because it runs with SOM hardware only. The installed system reports `InHand Core62L on Core62L-EVM`.

#### Troubleshooting {#core62l-low-level-development-build-from-source--troubleshooting}

| What you see | What to do |
| --- | --- |
| Output or compiler directory already exists | Reuse the compiler. Choose a new `OUT` or `BUILD_DIR` for the build. |
| Wrong compiler target | Check the full `CROSS_COMPILE` path, including the final hyphen. |
| Development input is missing or rejected | Check network access, or compare the cached files with the pinned digests. |
| Kernel option is missing | Check the fragment and the option's dependencies in the generated `linux/.config`. |
| Device tree, memory or module mismatch | Run a full build with a new `OUT`. |
| Base archive is rejected | Compare the file name, size and digest with the matching lock file. |
| Enabled unit list differs | Review the service change, then update `filesystem/debian/enabled-units.list`. |
| SDFLASH card is ignored | Check the loader version and boot medium on the serial console, then install with the boot-mode jumper as described above. |

### Customize the SDK {#core62l-low-level-development-customize}

This page changes the Core62L SDK to match your hardware and software needs. Build from source first, as described in [Build from source](#core62l-low-level-development-build-from-source).

#### Change the device tree {#core62l-low-level-development-customize--change-the-device-tree}

The device trees are in `board-support/ti-linux-kernel-6.18.38+git-ti-rt/arch/arm64/boot/dts/ti/`:

| File | Contents |
| --- | --- |
| `k3-am62l3-core62l.dtsi` | SOM hardware shared by both device trees |
| `k3-am62l3-evm.dts` | Complete Core62L-EVM device tree |
| `k3-am62l3-core62l.dts` | SOM-only device tree used by the SD installer |

The build only compiles and packs `k3-am62l3-evm.dts` and `k3-am62l3-core62l.dts`. A new device tree file that you add is not picked up. Make your changes in these files:

**1.** Edit `k3-am62l3-evm.dts` directly. Enable only the interfaces that your hardware uses, and remove the nodes that you do not need.
**2.** The build check `scripts/check-linux.py` requires the model name `InHand Core62L on Core62L-EVM` and expects the two Ethernet ports, the RTC, the touch controller, USB, SDIO and the display pipeline to be present and enabled. If you remove or change one of them, update the matching check in `scripts/check-linux.py` in the same change.
**3.** Check the device trees compile: `bash scripts/build-linux.sh dtb` with the check from the kernel build step.
**4.** Rebuild fully with a new `OUT`: `bash scripts/build-ab.sh`.
**5.** Test every interface that you changed on your hardware before you ship.

To confirm on the board, read the model that the running system uses:

**On the board**

```bash
cat /proc/device-tree/model
```

**Output**

```text
InHand Core62L on Core62L-EVM
```

#### Change the kernel configuration {#core62l-low-level-development-customize--change-the-kernel-configuration}

The build applies the fragments in this order: `defconfig`, `ti_arm64_prune.config`, `ti_rt.config`, `configs/hardware.config` and `configs/runtime.config`. Put permanent changes in `hardware.config` or `runtime.config`.

**1.** Add your option to `configs/hardware.config` or `configs/runtime.config`.
**2.** Rebuild fully with a new `OUT`: `bash scripts/build-ab.sh`.
**3.** Confirm the option is set in the generated `linux/.config`. If it is missing, check the option's dependencies in that file.

#### Add packages {#core62l-low-level-development-customize--add-packages}

Debian packages that are not in the base archive go into a rebuilt base root file system. This needs a separate host with network access, `mmdebstrap` and AArch64 QEMU binfmt:

**1.** Edit the package list `filesystem/debian/packages.list`.
**2.** Build a new base archive on that host:

```bash
sudo bash filesystem/debian/build.sh "$HOME/som-inputs/new-base.tar.zst"
```

**3.** Review the new archive's accounts, permissions, firmware and licenses before you update `base.sha256`. A new archive has a different digest, because Debian packages change over time. Do not change the digest only to pass the check.
**4.** Set `BASE` to the new archive and rebuild fully with a new `OUT`: `bash scripts/build-ab.sh`.
**5.** Install the image on the board and check the package. Set `PKG` to the package name in quotes:

**On the board**

```bash
PKG="<package-name>"
dpkg -l | grep "$PKG"
```

#### Add your own files or services {#core62l-low-level-development-customize--add-your-own-files-or-services}

The build packs `filesystem/overlay/`, `rootfs/enroll` and the kernel modules into the image. Files elsewhere are not included.

**1.** Add your files under `filesystem/overlay/`. The path inside the overlay is the path on the board: `filesystem/overlay/etc/example.conf` becomes `/etc/example.conf`.
**2.** For a service that must start at boot, place a symlink in `filesystem/overlay/etc/systemd/system/multi-user.target.wants/` that points to your unit, and add the same line to `filesystem/debian/enabled-units.list`. If the list does not match the enabled units, the build stops with `enabled units differ ...`.
**3.** Rebuild only the images with a new `BUILD_DIR`: `bash scripts/build-ab.sh images`.
**4.** Confirm on the board. Set `UNIT` to the unit name in quotes:

**On the board**

```bash
UNIT="<unit-name>"
systemctl status "$UNIT"
```

#### Change the security settings {#core62l-low-level-development-customize--change-the-security-settings}

The policy file is `configs/security.toml`. It is signed as part of the system initramfs.

| Section | Setting | Allowed values |
| --- | --- | --- |
| `[ota]` | `rollback` | `current`, `minimum` or `none` |
| `[ota]` | `minimum` | A version such as `V1.0.0` |
| `[audit]` | `access` | `true` or `false` |
| `[ssh]` | `password_login` | `true` or `false`. Test public key and serial login before disabling it. |
| `[account]` | `min_length` | 12 to 128 |
| `[account]` | `min_classes` | 3 or 4 |
| `[account]` | `max_failures` | 1 to 100 |
| `[account]` | `unlock_seconds` | 1 to 86400 |
| `[provision]` | `enabled` | `false` by default. See [Secure boot & signing keys](#core62l-low-level-development-secure-boot). |

Values outside these ranges stop the build.

**1.** Edit `configs/security.toml`, or keep a local copy and set `POLICY` to it.
**2.** Rebuild only the images with a new `BUILD_DIR`:

```bash
export POLICY="$PWD/configs/security.toml"
export BUILD_DIR="$HOME/som-images-02"
bash scripts/build-ab.sh images
```

**3.** Confirm on the board:

**On the board**

```bash
sudo somctl security
```

#### Set the version {#core62l-low-level-development-customize--set-the-version}

`VER` sets the firmware version, for example `V1.0.0`. `LOADER_VERSION` sets the U-Boot version suffix and defaults to `1.0.0`. Local test builds can add a `-devN` suffix, for example `V1.0.1-dev1`.

A suffix marks a pre-release that is older than the release itself: the update policy treats `V1.0.0-dev1` as older than `V1.0.0` and rejects it on a board that runs `V1.0.0`. Use a higher base version for test builds, for example `V1.0.1-dev1`.

If you change U-Boot or TF-A, raise `LOADER_VERSION` as well. The loader on the board is only replaced when the update bundle has a higher `LOADER_VERSION`; with the same value, the update leaves the old loader in place.

**1.** Set `VER` (and `LOADER_VERSION` if needed) in the environment of a full build.
**2.** Rebuild fully with a new `OUT`.
**3.** Confirm on the board:

**On the board**

```bash
cat /etc/som-release
```

**Output**

```text
SOM_PRODUCT=Core62L
SOM_VERSION=V1.0.0
SOM_BUILD_TIME=2026-12-23T03:25:49Z
SOM_LAYOUT=ab1
```

!!! note "Note"

    The output above is a historical example from an earlier build. The current release is V1.0.1. A board reports the version from `VER` that it was built with.


The U-Boot version also appears in the first lines on the serial console, for example `U-Boot 2026.01-core62l-1.0.0`.

#### Adapt to your own carrier board {#core62l-low-level-development-customize--adapt-to-your-own-carrier-board}

The SDK targets the Core62L-EVM carrier. Your own carrier board changes the device tree, not the SOM sources:

**1.** Keep `k3-am62l3-core62l.dtsi` unchanged. It describes the SOM hardware shared by all boards.
**2.** Edit `k3-am62l3-evm.dts` in place. Enable only the interfaces that your board connects, and remove the nodes that your board does not use. Do not create a new device tree file; the build and the pack step only use the existing files.
**3.** The build check `scripts/check-linux.py` requires the model name and the EVM interfaces listed under *Change the device tree*. Update the matching checks in `scripts/check-linux.py` in the same change, so that the build reflects what your board really has.
**4.** Rebuild fully with a new `OUT`.
**5.** Confirm on the board with `cat /proc/device-tree/model`, then test every interface that your board uses. A driver or running service does not prove that an interface works. Test each required interface on your carrier board before you ship.

### Serial console {#core62l-low-level-development-serial-console}

The debug UART gives you a local console on the Core62L-EVM. You see boot messages, log in for the first time and watch installs on it. It needs no network.

#### Connect the adapter {#core62l-low-level-development-serial-console--connect-the-adapter}

The debug console is on J3, the 3-pin header marked RX, TX and GND. It is a 3.3 V UART on UART0. Disconnect the 12 V power before wiring.

The data wires cross: board RX goes to adapter TX, and board TX goes to adapter RX. Connect GND to GND. Leave the power pin of the adapter unconnected.

| J3 pin | Board mark | Signal | Adapter pin |
| --- | --- | --- | --- |
| 1 | RX | UART0_RX_3V3 | TX |
| 2 | TX | UART0_TX_3V3 | RX |
| 3 | GND | GND | GND |

Do not use an RS-232 adapter or 5 V signals. They can damage the board.

A photo of the adapter connected at J3 is on [First boot](#core62l-getting-started-first-boot).

#### Open a terminal {#core62l-low-level-development-serial-console--open-a-terminal}

Set 115200 baud, 8 data bits, no parity, 1 stop bit (8N1) and no flow control.

On Linux, use picocom:

```bash
picocom -b 115200 /dev/ttyUSB0
```

Replace `/dev/ttyUSB0` with the device name of your adapter. Leave picocom with Ctrl+A, then Ctrl+X.

On Windows, use PuTTY. Select **Connection type: Serial**, enter the COM port of the adapter and **Speed: 115200**, then set **8** data bits, **1** stop bit, parity **None** and flow control **None** under **Connection > Serial**.

Open the terminal before you power the board, so you capture the whole boot.

#### Read the boot messages {#core62l-low-level-development-serial-console--read-the-boot-messages}

The console shows the boot in this order: TF-A, U-Boot SPL, U-Boot, the Linux kernel, the system services and the login prompt. This excerpt runs from power-on to the login prompt; `...` marks omitted lines:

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

The full boot log and an animated overview of these stages are on [Storage & boot](#core62l-system-configuration-storage-and-boot).

The first-stage init verifies the root file system before it mounts it; `som-init: slot A rootfs verified` confirms slot A. The kernel messages and the service status stay visible on the console.

The console also shows these messages on a working board:

| Message | Meaning |
| --- | --- |
| `low voltage detected, date/time is not reliable until set` | The RTC lost power or was never set. Connect the network and wait for time synchronization. If it returns after a power cycle, check the RTC backup supply. |
| `Use random MAC address` | The board has no factory identity record. The first Ethernet port uses the SoC address; the second port gets a random address at each boot. |
| `Fixed dependency cycle(s)` | Information only. The kernel resolved references between display devices. |

Kernel messages can appear on the same line as the `login:` prompt. Press Enter to get a clean prompt.

#### Troubleshooting {#core62l-low-level-development-serial-console--troubleshooting}

| What you see | What to do |
| --- | --- |
| No text at all | Check the 12 V supply, the crossed RX and TX wires, the GND wire, and the 115200 8N1 settings. |
| Garbled characters | Check the baud rate and that the adapter is 3.3 V, not RS-232. |
| Text appears but you cannot type | Swap the adapter TX and RX wires, and turn flow control off. |
| No login prompt after the kernel starts | New installations run their setup on the first boot. Wait until `Setup complete` appears on the console; see [First boot](#core62l-getting-started-first-boot). |

### Secure boot & signing keys {#core62l-low-level-development-secure-boot}

Core62L images are signed. The boot chain, the FIT images and the RAUC update bundle all carry signatures, and the root file system is read-only with dm-verity. This page explains how each stage is verified, which keys the SDK uses by default, how to build with your own keys, and how device locking with eFuses works. Public images are signed with the public TI `custMpk` development key and are for evaluation only; build with your own keys before you ship.

#### How the boot chain is verified {#core62l-low-level-development-secure-boot--how-the-boot-chain-is-verified}

At each start, every stage is checked before it runs. The serial console shows the checks:

```text
## Checking hash(es) for config conf-0 ... sha512,rsa4096:custMpk+ OK
## Checking hash(es) for Image uboot ... sha512+ OK
Authentication passed
```

| Image | Checked by | Key |
| --- | --- | --- |
| `tiboot3.bin` (BL1, TI system firmware, board configuration) and `tispl.bin` (BL31, BL32, SPL) | The boot ROM on the chip starts `tiboot3.bin`. On a locked device, the ROM compares the signing key with the key hash fused into the chip (SMPKH). Both files carry the same chip certificate. | Boot key (`custMpk` in the default image) |
| `u-boot.img` | SPL, which runs from `tispl.bin`, verifies it before it starts U-Boot. | Boot key (`custMpk` in the default image) |
| System FIT: kernel, device trees, initramfs | U-Boot, before it starts the kernel. | FIT key: `custMpk` in the default image, `som` when you build with your own keys |
| Root file system | `som-init` in the initramfs verifies the dm-verity root hash of the active slot before it mounts it: `som-init: slot A rootfs verified`. | dm-verity root hash, part of the signed FIT |
| Update bundle `.raucb` | RAUC checks the signature, the product and the version of every bundle, and rejects firmware older than the running version unless you change the `[ota]` policy. | OTA signing key and certificate |

See [System updates](#core62l-system-configuration-system-updates) for the update policy.

#### Development keys {#core62l-low-level-development-secure-boot--development-keys}

The SDK is signed with the public TI `custMpk` development key by default. Without `KEYS`, the build uses this key for the boot chain, the FIT images and RAUC. OP-TEE trusted applications use a separate key. The build profile is stored in `${XDG_CACHE_HOME:-$HOME/.cache}/core62l/ti-dev`.

!!! warning "Warning"

    The TI development private key is public and cannot prove who built the firmware. A device locked to the TI key would accept anyone's loader, for ever. Use the default images for evaluation and development only. Before shipping a product, build with your own keys as described below. Never use the TI key for production or eFuse programming.


#### Create your own keys {#core62l-low-level-development-secure-boot--create-your-own-keys}

The SDK stores keys in a directory outside the repository and checks it before every build. Set `KEYS` to your directory and run the check:

```bash
export KEYS=/path/to/som-keys
python3 -IB scripts/sdk-security.py check --keys "$KEYS"
```

| Path under `KEYS` | Purpose |
| --- | --- |
| `boot/custMpk.key`, `boot/custMpk.crt` | Boot chain and SPL. RSA-4096, exponent 65537. |
| `fit/som.key`, `fit/som.crt` | System and installer FIT. Use a separate RSA-4096 pair. |
| `optee/ta-public.pem` | OP-TEE trusted application public key. RSA-3072 or 4096, exponent 65537. |
| `ota/signer.key`, `ota/signer.crt`, `ota/keyring.pem` | RAUC signing key, certificate and trusted certificates |

The SDK does not generate production keys. One way to create the files, with the parameters that the check requires:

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

The check enforces these rules:

- Every purpose uses a distinct key. The public TI key must not appear in a custom key directory or OTA trust store.
- Boot and FIT keys are RSA-4096 with exponent 65537; the TA public key is RSA-3072 or 4096.
- Certificates must be currently valid, and each certificate must match its private key.
- Private keys stay outside the source tree with mode 0600 or 0400.

The check does not verify the directory permissions. Set the key directory itself to 0700, as in the commands above.

The tool also provides two helpers: `init-dev` stages a separate TI development profile, and `init-test` creates independent 30-day test credentials. Keep production keys offline and never upload private keys, factory records or a full build output directory.

#### Build with your own keys {#core62l-low-level-development-secure-boot--build-with-your-own-keys}

With `KEYS` set, the build signs the boot chain with your boot key and the FIT with `fit/som.*`; RAUC trusts the certificates in `ota/keyring.pem`. A key change affects the whole chain, so build fully with a new `OUT`:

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

An explicitly supplied `KEYS` directory is used as it is; the build does not fall back to the TI development profile. Without `KEYS`, the build uses the TI development profile and requires a plain `VX.Y.Z` or `VX.Y.Z-devN` version.

##### Install it on a board {#core62l-low-level-development-secure-boot--install-it-on-a-board}

A board that runs the factory firmware, signed with the default key, rejects your installer card: U-Boot prints `SDFLASH card not used` and continues from eMMC. A normal update with your bundle is rejected as well, because both slots share one loader and it checks the FIT key. Install your build with the boot-mode jumper on J10 instead; the steps are in [Build from source, Write your build to the board](#core62l-low-level-development-build-from-source).

#### Lock the device with eFuses {#core62l-low-level-development-secure-boot--lock-the-device-with-efuses}

!!! danger "Danger"

    Burning the eFuses is irreversible. A wrong key hash leaves the board unable to boot, for ever. Validate power, reset, device type and recovery on dedicated sample hardware before you lock anything.

    After you install provisioning firmware, the board locks itself: it confirms the new slot, reboots and burns the fuses without any confirmation prompt. Every installer card and every update bundle from the same build carries the fuse record, so installing one on any board locks that board. Mark and store these cards and files separately, and never pass them on casually.


Provisioning is disabled in standard builds. It requires separate approval, a dedicated full build, non-test keys and an external factory record. The TI development profile and the 30-day test credentials cannot provision.

Prepare before you build:

**1.** Firmware keys of your own, as in the section above. The build and the loader refuse the public TI key.
**2.** A local copy of `configs/security.toml` with `[provision] enabled = true`, passed to the build with `POLICY`.
**3.** The factory record: the keywriter-lite data for your boot key, as an external file of at most 12 KiB, passed with `FACTORY_RECORD`. The SDK embeds it unmodified as `EFUSE.BIN`. The SDK does not generate this data; create it with TI's keywriter tooling for your boot key, and confirm the exact tool and procedure with InHand support before you use it.

Build a provisioning firmware in a separate full build:

```bash
unset BASE BUILD_DIR FACTORY_RECORD POLICY SDFLASH_LEGACY_PREFIX LOADER_VERSION
export KEYS=/path/to/som-keys
export POLICY=/path/to/security.toml
export FACTORY_RECORD=/path/to/efuse.bin
export OUT="$HOME/som-build-lock-01"
export VER=V1.0.1 JOBS=4
bash scripts/build-ab.sh
```

With `[provision] enabled = true`, the build enables the fuse commands in U-Boot (`CONFIG_SOM_PROVISION`), writes `PROVISION=1` and `FACTORY_SHA256=<record digest>` into the system policy, and puts `EFUSE.BIN` into the `loader` partition and `EFUSE_REQ=2` into the boot environment. The build checks the record first: it must be keywriter-lite data containing an SMPKH, and its key hash must match the key that signs the `tiboot3.bin` of this build. On a mismatch, the build stops and prints the reason, for example `EFUSE.BIN holds key ..., the loader is signed with key ...`. The TI default key is always rejected. A standard build with provisioning disabled must not contain any provisioning code, and fails if it does.

##### What happens on the board {#core62l-low-level-development-secure-boot--what-happens-on-the-board}

| `EFUSE_REQ` | Meaning |
| --- | --- |
| `0` | Nothing requested. |
| `1` | U-Boot burns the fuses at the next boot of a confirmed slot. |
| `2` | Installed with this firmware. After the first confirmed boot the board checks the record again, sets the request to `1` and restarts by itself. Installing another update or a rollback withdraws the request. |

U-Boot burns only after its own checks at that boot: it re-validates the keywriter-lite data, compares the key against the running `tiboot3.bin`, and refuses the TI default key, whose private part is public. If a check fails, the device does not burn and stays unlocked. If the board cannot disable the programming supply (VPP) after a burn attempt, it stops with `startup: cannot disable VPP; waiting for reset` and waits for a reset.

An update bundle from the same build is only accepted by firmware whose policy allows provisioning; other firmware rejects it. See *What happens on the board* above and the danger note at the start of this section.

##### Withdraw a request {#core62l-low-level-development-secure-boot--withdraw-a-request}

**On the board**

```bash
sudo efuse cancel
```

`sudo efuse cancel` withdraws a request as long as U-Boot has not burned the fuses. It sets the request back to `0` and records the withdrawal in the audit log. The window is short: with request `1`, the burn happens at the next boot of a confirmed slot, and with request `2` the board arms the request and reboots on its own. There is no command that undoes a burn.

##### See the result {#core62l-low-level-development-secure-boot--see-the-result}

Run `sudo efuse show` after each step; its output and the possible results are described under *Check the state on the board* below. After a successful burn, `Result:` reads `ok`. On a failed attempt it reads an error such as `err:key-mismatch` (the record does not match the running loader) or `err:default-key` (the record holds the TI default key). `efuse show` can also report `EFUSE.BIN: unusable: ...` with the reason.

!!! note "Note"

    This procedure has not been tested on a board. Try it on a sample first.


#### Update keys on systems in the field {#core62l-low-level-development-secure-boot--update-keys-on-systems-in-the-field}

- **RAUC (update bundle key):** first ship an update signed by the old key that trusts both the old and the new certificate. Verify the new signature and rollback behaviour before you remove the old certificate.
- **FIT key:** both slots share one loader, so a normal update rejects a different FIT public key.
- **Boot root:** a locked device always requires the key already fused into the chip.

#### Check the state on the board {#core62l-low-level-development-secure-boot--check-the-state-on-the-board}

The loader passes the device type to the kernel. A factory-fresh board reports `HS-FS` (unlocked); a locked device reports `HS-SE`:

**On the board**

```bash
cat /proc/cmdline
```

**Output**

```text
console=ttyS0,115200n8 rauc.slot=A som.bootdev=mmc0 som.device_type=HS-FS gpt
```

The same value appears on the serial console in the U-Boot header, for example `SoC:   AM62LX SR1.1 HS-FS`.

`sudo efuse show` reports the lock state, the loader key, the fuse record, the pending request and the result of the last U-Boot attempt:

**On the board**

```bash
sudo efuse show
```

**Output**

```text
Device:    HS-FS, not locked
Loader:    signed with key 1f6002b07cd9b0b7 (TI default key: cannot be locked)
EFUSE.BIN: none
Request:   none
Result:    none (last attempt by U-Boot)
```

| Line | Meaning |
| --- | --- |
| `Device:` | `HS-FS, not locked` or `HS-SE, locked`. |
| `Loader:` | Key hash of the `tiboot3.bin` in the `loader` partition. The official images are signed with the TI default key, which cannot be used to lock the board. |
| `EFUSE.BIN:` | The fuse record in the `loader` partition, or `none`. |
| `Request:` | `none`, or the pending burn, as in the `EFUSE_REQ` table above. |
| `Result:` | `ok` after a successful burn, or an error such as `err:key-mismatch` or `err:default-key`. |

The active policy is readable without changing anything:

**On the board**

```bash
sudo somctl security
sudo somctl audit
```

`somctl security` shows the policy that this system enforces; its last line is the SHA-256 fingerprint of the update certificate that this board trusts. `somctl audit` shows access events such as logins, account locks, sudo and su.

### Board checks {#core62l-low-level-development-board-checks}

Use these checks on a new Core62L-EVM to confirm that the system runs as expected. All commands are read-only and run over SSH or the serial console. The outputs below are from a working Core62L-EVM with firmware V1.0.0.

#### Check the version {#core62l-low-level-development-board-checks--check-the-version}

**On the board**

```bash
cat /etc/som-release
```

**Output**

```text
SOM_PRODUCT=Core62L
SOM_VERSION=V1.0.0
```

**On the board**

```bash
uname -srmo
```

The kernel version, the build time and how to read every line of `som-release` are in [Using Core OS](#core62l-core-os-using-core-os).

Confirm the board identifies itself as the EVM carrier:

**On the board**

```bash
cat /proc/device-tree/model
```

**Output**

```text
InHand Core62L on Core62L-EVM
```

#### Check the update slots {#core62l-low-level-development-board-checks--check-the-update-slots}

**On the board**

```bash
rauc status
```

**Output**

```text
Booted from: rootfs.0 (A)
```

How to read the slot states, and why slot B shows `bad` on a new installation, is in [System updates](#core62l-system-configuration-system-updates).

#### Check memory and storage {#core62l-low-level-development-board-checks--check-memory-and-storage}

**On the board**

```bash
free -h
```

**Output**

```text
               total        used        free      shared  buff/cache   available
Mem:           959Mi       128Mi       653Mi       1.2Mi       194Mi       831Mi
Swap:             0B          0B          0B
```

List the block devices with `lsblk -o NAME,SIZE,TYPE,FSTYPE,MOUNTPOINT`. The eMMC shows up as a 7.3 G disk; the full partition table is in [Storage & boot](#core62l-system-configuration-storage-and-boot).

The read-only root file system always shows 100% used; that is expected. Writable data goes to `/userdata`:

**On the board**

```bash
df -h /userdata
```

**Output**

```text
Filesystem          Size  Used Avail Use% Mounted on
/dev/mmcblk0p8      6.2G   19M  5.9G   1% /userdata
```

#### Check the network {#core62l-low-level-development-board-checks--check-the-network}

List the interfaces with `ip -br address`. The first Ethernet port has its DHCP address:

**Output**

```text
end0             UP             192.0.2.97/24 fe80::200:5eff:fe00:5301/64
```

The full listing and how to read it are in [Network, Check the connection](#core62l-core-os-network).

`end0` is the first Ethernet port with a DHCP address. `end1` is the second port with its fixed address. `can0`, `can1` and `wlan0` stay `DOWN` until you configure them.

#### Check the temperature {#core62l-low-level-development-board-checks--check-the-temperature}

The command for reading the SoC temperature and how to interpret the value are in [Power & thermal](#core62l-hardware-development-power-and-thermal).

#### Check for failed services {#core62l-low-level-development-board-checks--check-for-failed-services}

**On the board**

```bash
systemctl --failed --no-pager
```

**Output**

```text
  UNIT LOAD ACTIVE SUB DESCRIPTION

0 loaded units listed.
```

Zero loaded units means all services are fine. Any unit in this list needs attention before you deploy the board.

For an annotated terminal with these read-only checks, see [Using Core OS](#core62l-core-os-using-core-os).

#### Interface checks {#core62l-low-level-development-board-checks--interface-checks}

The commands above show that the system detects the interfaces. They do not prove that an interface works with your wiring. For CAN, RS-485, USB, display and audio, wire the device first and run the test for that interface:

- CAN: `ip -details link show type can` lists `can0` and `can1`; both show `can state STOPPED` until you configure them. See [Hardware interfaces](#core62l-hardware-development-hardware-interfaces).
- I2C: `i2cdetect -l` lists the buses; the EVM has `i2c-0` to `i2c-3`.
- Display: `grep -Hs . /sys/class/drm/*/status` lists the LVDS connector. The status line reads `connected` whenever the display driver is loaded, also without a panel; it does not tell you whether a panel is attached. Check the panel itself for an image. See [Display & audio](#core62l-core-os-display-and-audio).
- Audio: `cat /proc/asound/cards` lists the `Core62L-EVM` sound card.
- Serial ports: the system creates `ttyS0` to `ttyS11` except `ttyS7`, plus the cellular modem ports `ttyUSB0` to `ttyUSB5`. Only `ttyS0`, `ttyS1` and `ttyS4` have hardware behind them; `ttyS7` is used by the Bluetooth module. The full list with the connectors is in [Hardware interfaces](#core62l-hardware-development-hardware-interfaces).

#### What to include in a support request {#core62l-low-level-development-board-checks--what-to-include-in-a-support-request}

When you contact support about a board, include:

**1.** The output of `cat /etc/som-release` and `rauc status`.
**2.** The output of `systemctl --failed --no-pager`.
**3.** The serial console log from power-on to the failure.
**4.** What you connected to the board, and what you expected to happen.

## Accessories {#core62l-accessories}

The Core62L-EVK evaluation kit contains the Core62L module mounted on the Core62L-EVM carrier board. This page lists what is in the kit and the accessories you can add. For a carrier-board design, see the last section.

### In the kit {#core62l-accessories--in-the-kit}

The kit contains the Core62L module and the Core62L-EVM carrier board. The carrier's connectors, power input and interfaces are listed on [Overview & specifications](#core62l-hardware-development-overview); sizes and connector part numbers are on [Mechanical](#core62l-hardware-development-mechanical).

To use the kit you also need a 12 V DC supply that fits the DC jack, a USB to serial adapter with 3.3 V signals, three jumper wires, and an Ethernet cable with a DHCP router. See [Getting started](#core62l-getting-started).

For a photo of the carrier board, see [Overview & specifications](#core62l-hardware-development-overview).

### Accessories you can add {#core62l-accessories--accessories-you-can-add}

Each entry says what was checked on the board. "Detected only" means the system recognized the device; the function itself was not tested. See [Works with Core62L](#core62l-application-deployment-works-with) for the test scope.

| Accessory | Connector | Checked |
| --- | --- | --- |
| 1024 x 600 LVDS panel with I2C touch | 40-pin FPC (J11) | Detected only. The display driver loaded and created a frame buffer. Rendering and touch were not tested. The connector status always reads `connected`, also without a panel; check the panel itself for an image. |
| Wi-Fi and Bluetooth (RTL8821CS) | On-board module | Detected only. The SDIO interface and the Bluetooth HCI UART registered. No connection was made during the check. |
| 4G cellular modem, EC200M / EC200S / EC200G | Mini PCIe socket | Detected only. A USB cellular modem was recognized and registered as `ttyUSB0` to `ttyUSB5`. No data connection test. |
| Headset with microphone | 3.5 mm jack (J12) | Detected only. The system lists the `Core62L-EVM` sound card with the TLV320AIC3106 codec. Audio playback and recording were not tested. |
| CR1220 battery | RTC battery holder | Socket provided by the board; the RTC appears as `rtc0`. |

!!! warning "Warning"

    The Mini PCIe socket supplies about 3.8 V, not the standard 3.3 V that most Mini PCIe cards expect. Use only a modem that accepts about 3.8 V; a standard card can be damaged.


The system does not include an antenna, antenna adapter or other cables beyond the kit contents above.

For an overview of the EVM connectors, see [Hardware interfaces](#core62l-hardware-development-hardware-interfaces).

### Build your own carrier board {#core62l-accessories--build-your-own-carrier-board}

The Core62L is a system on module. You can design your own carrier board instead of the EVM. The module connector, the mating carrier connector, the module power supply, the mounting holes and the board dimensions are on [Mechanical](#core62l-hardware-development-mechanical).

Interfaces share pins, so not all interfaces are available at the same time. Plan your pin usage with the pinout documents in [Resource download](#core62l-resource-download), and adapt the device tree as described in [Customize the SDK](#core62l-low-level-development-customize). Schematics of the EVM are on the [Schematics](#core62l-hardware-development-schematics) page. A driver or running service does not prove that an interface works. Test each required interface on your carrier board.

## FAQ {#core62l-faq}

Short answers to common questions. Each answer links to the page with the full procedure.

### Is there a default password? {#core62l-faq--is-there-a-default-password}

Yes. The initial account is `debian` with the password shown in [First boot](https://developer.inhand.com/docs/core62l/getting-started/first-boot/#set-the-first-password). Log in on the serial console or over SSH; the system forces you to set a new password of at least 12 characters from three of these classes: lowercase, uppercase, digits and symbols. Root stays locked, and the initial password is public, so complete the first login on a direct connection or a trusted network. See [First boot](#core62l-getting-started-first-boot) and [Users & security settings](#core62l-core-os-users-and-security).

### How do I install or restore the system? {#core62l-faq--how-do-i-install-or-restore-the-system}

Write the `Core62L-SDFLASH` installer image to a microSD card and start the board with the card inserted. The installer verifies the board, target and payload, then writes the eMMC. The card is only an installer; the system always runs from the eMMC, and you cannot run the system from the card day to day.

How the board starts the flasher depends on the eMMC: with this product's A/B bootloader in the eMMC, U-Boot checks the card and starts the flasher; with an empty eMMC, the boot ROM starts from the card directly, no jumper needed; other firmware that does not check the SD card, or replaced signing keys, needs a jumper to force a boot from the card. See [Install the OS](#core62l-getting-started-install-os).

!!! warning "Warning"

    Starting the board with an accepted SDFLASH card erases the eMMC user area without a prompt. Back up your data first, and store installer cards safely.


### Why do I see "low voltage detected, date/time is not reliable until set"? {#core62l-faq--why-do-i-see-low-voltage-detected-datetime-is-not-reliable-until-set}

The real-time clock lost power or was never set. Connect the board to the network and wait for time synchronization. If the message returns after a power cycle, check the RTC backup supply — the Core62L-EVM has a CR1220 battery holder. See [Watchdog & RTC](#core62l-system-configuration-watchdog-and-rtc).

### Why does the board print "Use random MAC address"? {#core62l-faq--why-does-the-board-print-use-random-mac-address}

The board has no factory identity record. The first Ethernet port uses the address stored in the SoC, and the second port gets a random address at each boot. A board without a valid record still starts normally. See [Network](#core62l-core-os-network).

### Can I use all interfaces at the same time? {#core62l-faq--can-i-use-all-interfaces-at-the-same-time}

No. The interfaces share pins on the module, so not all of them are available at once. Check the pin multiplexing table before you design your carrier board. See [Hardware interfaces](#core62l-hardware-development-hardware-interfaces).

### Can I run Docker without sudo? {#core62l-faq--can-i-run-docker-without-sudo}

Docker is included and starts on first use, or after boot if containers already exist. Your user is not added to the `docker` group, so Docker commands that talk to the daemon need sudo. You can read logs and use serial port, GPIO, I2C and SPI devices without sudo. See [Containers](#core62l-application-deployment-containers).

### Why does slot B show "boot status: bad"? {#core62l-faq--why-does-slot-b-show-boot-status-bad}

This is normal on a new installation. Slot A is the confirmed system, and slot B stays empty until the first update. Check the slots with `sudo rauc status`. See [System updates](#core62l-system-configuration-system-updates).

### Can I install an older firmware version? {#core62l-faq--can-i-install-an-older-firmware-version}

The default update policy rejects firmware older than the running version. The SDFLASH installer does not apply this limit, but it erases the eMMC. See [System updates](#core62l-system-configuration-system-updates).

### Does the Core62L work with the dual-core AM62L32? {#core62l-faq--does-the-core62l-work-with-the-dual-core-am62l32}

No. The SDK targets the AM62L31 with one Arm Cortex-A53 core. An experimental dual-core configuration exists, but it does not establish AM62L32 compatibility. Check the release notes of each SDK version for the supported hardware scope. See [Get the SDK](#core62l-low-level-development-get-the-sdk).

### Which cellular modems are supported? {#core62l-faq--which-cellular-modems-are-supported}

The system supports USB modems EC200M, EC200S and EC200G. A supported modem with a SIM dials automatically; the APN follows the SIM operator, and Ethernet is preferred. See [Network](#core62l-core-os-network).

## Resource download {#core62l-resource-download}

### Hardware files {#core62l-resource-download--hardware-files}

| Document | File |
| --- | --- |
| Datasheet | [Core62L_datasheet_V1.0-20261222.pdf](https://developer.inhand.com/docs/downloads/hardware/core62l/Core62L_datasheet_V1.0-20261222.pdf) |
| User manual (PDF) | [Core62L_user_manual_V1.0.1-20261228.pdf](https://developer.inhand.com/docs/downloads/hardware/core62l/Core62L_user_manual_V1.0.1-20261228.pdf) |
| Pinout | [Core62L_pinout_V1.0-20261222.pdf](https://developer.inhand.com/docs/downloads/hardware/core62l/Core62L_pinout_V1.0-20261222.pdf) |
| Mechanical drawing (2D) | [Core62L_mechanical_drawing_V1.0-20261215.pdf](https://developer.inhand.com/docs/downloads/hardware/core62l/Core62L_mechanical_drawing_V1.0-20261215.pdf) |
| Mechanical drawing (DXF) | [Core62L_2d_dxf_V1.0-20261224.dxf](https://developer.inhand.com/docs/downloads/hardware/core62l/Core62L_2d_dxf_V1.0-20261224.dxf) |
| Evaluation board schematics | [Core62L_evm_schematic_V1.0-20261215.pdf](https://developer.inhand.com/docs/downloads/hardware/core62l/Core62L_evm_schematic_V1.0-20261215.pdf) |
| Evaluation board pinout | [Core62L_evm_pinout_V1.0-20261222.pdf](https://developer.inhand.com/docs/downloads/hardware/core62l/Core62L_evm_pinout_V1.0-20261222.pdf) |
| Evaluation board mechanical drawing (2D) | [Core62L_evm_mechanical_drawing_V1.0-20261216.pdf](https://developer.inhand.com/docs/downloads/hardware/core62l/Core62L_evm_mechanical_drawing_V1.0-20261216.pdf) |
| Evaluation board mechanical drawing (DXF) | [Core62L_evm_2d_dxf_V1.0-20261215.zip](https://developer.inhand.com/docs/downloads/hardware/core62l/Core62L_evm_2d_dxf_V1.0-20261215.zip) |
| Evaluation board 3D model (STEP) | [Core62L_evm_3d_model_V1.0-20261216.stp.zip](https://developer.inhand.com/docs/downloads/hardware/core62l/Core62L_evm_3d_model_V1.0-20261216.stp.zip) |
| Evaluation board component placement | [Core62L_evm_component_placement_V1.0-20261215.pdf](https://developer.inhand.com/docs/downloads/hardware/core62l/Core62L_evm_component_placement_V1.0-20261215.pdf) |

Every file’s SHA-256 is in [SHA256SUMS.txt](https://developer.inhand.com/docs/downloads/hardware/core62l/SHA256SUMS.txt). Check downloads with `sha256sum -c SHA256SUMS.txt --ignore-missing`. Withdrawn versions are not listed.

### Software and source {#core62l-resource-download--software-and-source}

**SD-to-eMMC installer (SDFLASH)** · [V1.0.0](https://developer.inhand.com/software/#os-images)

!!! warning "Warning"

    Booting from this card automatically erases the eMMC user area. Back up your data first. For evaluation and development only. Use production keys before shipment.


- [Core62L-SDFLASH-V1.0.1-20261225.img.xz](https://github.com/inhandnet/Core62L/releases/download/V1.0.1/Core62L-SDFLASH-V1.0.1-20261225.img.xz)
- [SHA256SUMS](https://github.com/inhandnet/Core62L/releases/download/V1.0.1/SHA256SUMS)
- [Release notes and all assets](https://github.com/inhandnet/Core62L/releases/tag/V1.0.1)
- [Source code (SDK, BSP)](https://github.com/inhandnet/Core62L)
- [Certifications · Status and documents](https://developer.inhand.com/hardware/#certifications)

### Release notes {#core62l-resource-download-release-notes}

- [All Core62L releases on GitHub](https://github.com/inhandnet/Core62L/releases)
- [Latest release included in this website version](https://github.com/inhandnet/Core62L/releases/tag/V1.0.1)

### Version map {#core62l-resource-download-version-map}

This page lists the component versions in the Core62L SDK V1.0.1 release and shows how to read the running versions on the board.

V1.0.1 (2026-12-25) is a small update on top of V1.0.0. It adds exFAT support and fixes an access audit issue. The kernel, U-Boot, TF-A and OP-TEE versions did not change.

#### Versions in this release {#core62l-resource-download-version-map--versions-in-this-release}

| Component | Version |
| --- | --- |
| SDK release | V1.0.1 (Git tag `V1.0.1`) |
| Linux kernel | 6.18.38, TI Linux RT |
| Bootloader | U-Boot 2026.01 (`2026.01-core62l-1.0.0`) |
| Trusted firmware | TF-A 2.14, OP-TEE 4.10 |
| Root file system | Debian 13 (trixie), arm64 |
| Containers | Docker 26.1.5+dfsg1, Docker Compose 2.26.1-4 |
| Update framework | RAUC |
| Build toolchain | Arm GNU Toolchain 15.2.Rel1 for AArch64 |
| Build host | Ubuntu 24.04 LTS (x86_64) |

On the board, BL1 and BL31 report version 2.14.0 on the serial console; see the boot output below.

The firmware version follows the release file name and `/etc/som-release`. The U-Boot version suffix follows the `LOADER_VERSION` setting and defaults to `1.0.0`. The file names of the release downloads carry the same version, for example `Core62L-SDFLASH-V1.0.1-20261225.img.xz`. You can download the release files from [Software and images](https://developer.inhand.com/software/).

#### Check the versions on the board {#core62l-resource-download-version-map--check-the-versions-on-the-board}

Run these commands on the board to read the running versions:

**On the board**

```bash
head -n 30 /etc/*-release
uname -srmo
docker --version
docker compose version
```

The outputs below were recorded on a board running firmware V1.0.0. A board running V1.0.1 reports `SOM_VERSION=V1.0.1`; the V1.0.0 build time shown here belongs to that V1.0.0 board.

The release files show the product, firmware version, build time and Debian version:

**Output**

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

The kernel reports:

**Output**

```text
Linux 6.18.38-core62l aarch64 GNU/Linux
```

The container tools report:

**Output**

```text
Docker version 26.1.5+dfsg1, build a72d7cd
Docker Compose version 2.26.1-4
```

#### Check the bootloader and the active slot {#core62l-resource-download-version-map--check-the-bootloader-and-the-active-slot}

The first lines on the serial console show the trusted firmware and U-Boot versions, for example:

**Output**

```text
NOTICE:  BL1: v2.14.0(release):12.01.00.05
U-Boot SPL 2026.01-core62l-1.0.0 (Dec 23 2026 - 03:25:49 +0000)
```

This example comes from a board running V1.0.0; the bootloader versions are the same on V1.0.1.

The full boot log is on the [Storage & boot](#core62l-system-configuration-storage-and-boot) page. See [Serial console](#core62l-low-level-development-serial-console) for the connection settings.

To see the active A/B slot and its status, run:

**On the board**

```bash
sudo rauc status
```

On a new installation the output shows `Booted from: rootfs.0 (A)` and slot A with `boot status: good`. Slot B shows `boot status: bad` because it is empty until the first update. See [System updates](#core62l-system-configuration-system-updates).
