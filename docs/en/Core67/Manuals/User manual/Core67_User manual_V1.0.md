# Core67 User Manual {#core67-document}

Core67 · Core67-EVM · Firmware V1.0.0 · Document revision V1.0

## Core67 {#core67}

This is the documentation for the Core67 system on module (SOM) and the Core67-EVM evaluation board. Start with [Getting started](#core67-getting-started) to prepare the kit, install the operating system and log in for the first time. The other sections cover the Core OS, system configuration, application deployment, application development, real-time cores, hardware development and compliance. Downloads and release notes are on the [resource download page](#core67-resource-download).

- [Getting started](#core67-getting-started)
- [Core OS](#core67-core-os)
- [System configuration](#core67-system-configuration)
- [Application deployment](#core67-application-deployment)
- [Application development](#core67-application-development)
- [Real-time cores](#core67-real-time-cores)
- [Hardware development](#core67-hardware-development)
- [Compliance](#core67-compliance)
- [Low-level development](#core67-low-level-development)
- [Accessories](#core67-accessories)
- [FAQ](#core67-faq)
- [Resource download](#core67-resource-download)

## Getting started {#core67-getting-started}

This section takes you from an unopened Core67-EVK to a logged-in system: prepare the hardware, install Debian 13 on the eMMC with an SD card, then connect the board, set your own password and log in over the serial console or SSH. The pages below follow that order.

- [Preparation](#core67-getting-started-preparation)
- [Install the OS](#core67-getting-started-install-os)
- [First boot](#core67-getting-started-first-boot)
- [Next steps](#core67-getting-started-next-steps)

### Preparation {#core67-getting-started-preparation}

This page lists what you need before you set up the Core67-EVK. The kit contains the Core67 module mounted on the Core67-EVM evaluation board.

#### Required items {#core67-getting-started-preparation--required-items}

| Item | Notes |
| --- | --- |
| Core67-EVK | Core67 module on the Core67-EVM evaluation board |
| 12 V DC power supply | For the DC jack J1. The center contact is positive. The schematic specifies 12 V, 1.5 A. |
| USB to serial adapter | With 3.3 V signals, for the debug UART J4 |
| Three jumper wires | For the serial console connection |
| Ethernet cable | And a network that assigns addresses with DHCP |
| Computer | With a serial terminal and an SSH client |
| microSD card | Only needed to install or restore the operating system. 1 GB or larger. See [Choosing a card](#core67-getting-started-preparation--choosing-a-card). |

#### Connections and access {#core67-getting-started-preparation--connections-and-access}

The system sets itself up on the first boot, without a serial console and without a restart. The initial account is `debian` with the password shown in [First boot](https://developer.inhand.com/docs/core67/getting-started/first-boot/#set-the-first-password). At the first login the system makes you set a new password. See [First boot](#core67-getting-started-first-boot).

| Method | When | Notes |
| --- | --- | --- |
| Serial console | Recommended. Shows the installer and boot messages. Not needed if you log in over SSH. | USB to serial adapter on the 3-pin header J4. 115200 baud, 8 data bits, no parity, 1 stop bit (8N1), no flow control. For wiring, see [First boot](#core67-getting-started-first-boot). |
| SSH | Available from the first login (log in with the initial password and change it when prompted) | `debian` is the user name. The first Ethernet port (J8) gets an address with DHCP; find the address with `ip -br address` on the serial console, as shown in [First boot](#core67-getting-started-first-boot). The module's second Ethernet port is a switch with five RJ45 sockets (J9, J10) and has the fixed address `192.168.4.100` for a direct cable to your computer. |

#### Optional accessories {#core67-getting-started-preparation--optional-accessories}

Prepare these only if you need their functions.

| Accessory | Notes |
| --- | --- |
| Display | LVDS panel on the 40-pin FPC connector J5 or J6, or a MIPI DSI panel on JP1. The default software drives a 1024 x 600 panel on J5. See [Display & audio](#core67-core-os-display-and-audio). |
| Camera | MIPI CSI-2 camera on a 22-pin FPC connector JP2 to JP5 |
| Headset | 3.5 mm headset jack J7 |
| USB device | USB 3.0 Type-A host connector USB1 |
| Wi-Fi antenna | Connect it to the SMA connector CON1 on the EVM |
| Cellular modem and SIM | 4G modem in the Mini PCIe socket U51. The socket carries USB 2.0 and SIM signals only; PCI Express cards do not work. The SIM card goes into the Micro SIM socket U52. See [Network](#core67-core-os-network). |
| NVMe drive | M.2 Key M socket U50 |

!!! note "Note"

    The real-time clock on the EVM has no backup battery. After a power loss the board starts with the firmware build time, and once it is online it synchronizes the clock with network time.


#### Choosing a card {#core67-getting-started-preparation--choosing-a-card}

You need a microSD card only to install or restore the operating system, following [Install the OS](#core67-getting-started-install-os). The card goes into the microSD socket U11 on the EVM. The installer image needs a card of at least 1 GB.

Writing the installer image erases the whole card, including files you stored on it before. Back up anything you need first. You do not need to format the card; the writing step replaces everything on it.

### Install the OS {#core67-getting-started-install-os}

The Core67 stores its system on the 8 GB eMMC. To install or restore the system, you write the SDFLASH installer to a microSD card and start the board with that card. The installer verifies the board, target and payload, then writes the Debian 13 image to the eMMC and erases the eMMC user area on its own.

!!! warning "Warning"

    Writing the image erases the whole microSD card. An SDFLASH card also erases the eMMC user area, without a prompt, whenever the board starts with the card inserted. Back up your data before you continue, and store finished installer cards safely.


#### Download the image {#core67-getting-started-install-os--download-the-image}

Download `Core67-SDFLASH-V1.0.0-20261225.img.xz` from the [resource download page](#core67-resource-download). The SD card installation needs only this file. The checksums are in the `SHA256SUMS` file on the same page, and the release notes on [GitHub](https://github.com/inhandnet/Core67/releases) list them as well. Which firmware, SDK and image versions belong together is on the [Version map page](#core67-resource-download-version-map). If you also need the plain eMMC image `Core67-BURN-V1.0.0-20261225.img.xz`, click **Release notes and all assets** on the resource download page and download it from the Assets section of the GitHub V1.0.0 release.

The released images are signed with the public TI `custMpk` development key. Use them for evaluation and development. Before you ship a product, build images with your own signing keys, as described in [Secure boot & signing keys](#core67-low-level-development-secure-boot).

#### Check the download {#core67-getting-started-install-os--check-the-download}

**1.** Open the release page for the version you downloaded and find the SHA-256 checksum of the image, or use the `SHA256SUMS` file.
**2.** Compute the checksum on your computer. On Linux or macOS:

```bash
sha256sum Core67-SDFLASH-V1.0.0-20261225.img.xz
```

On Windows, use PowerShell or the command prompt:

```bash
certutil -hashfile Core67-SDFLASH-V1.0.0-20261225.img.xz SHA256
```

**3.** Compare the two values. If they differ, download the image again.

#### Write the image with Armbian Imager {#core67-getting-started-install-os--write-the-image-with-armbian-imager}

This is the recommended method. Download Armbian Imager from [imager.armbian.com](https://imager.armbian.com/) and install it. You also need a microSD card reader on your computer.

**1.** Open Armbian Imager and click **Use Custom Image** at the lower left. Select the image file that you downloaded, then click **Open**.

![Armbian Imager: select Use Custom Image and pick the image file](images/armbian-imager-1-select-the-image-3a95.webp)

**2.** In the list of storage devices, select your microSD card. Check its name and size, so that you do not erase another drive.

![Armbian Imager: select the microSD card](images/armbian-imager-2-select-the-card-d43a.webp)

**3.** Check the summary under **Confirm Selection**, then click **Erase & Flash**. Keep the card connected while the image is written and verified. When **Flash complete!** appears, click **Done**.

![Armbian Imager: write the image and wait for completion](images/armbian-imager-3-write-the-card-94fb.webp)

**4.** Remove the card from the reader.

#### Write the image from the Linux command line {#core67-getting-started-install-os--write-the-image-from-the-linux-command-line}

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
xz -dc Core67-SDFLASH-V1.0.0-20261225.img.xz | sudo dd of=/dev/sdX bs=4M conv=fsync status=progress
sync
```

**4.** Remove the card.

#### Optional: change the settings on the card {#core67-getting-started-install-os--optional-change-the-settings-on-the-card}

After writing, insert the card again and open the `SDFLASH` drive on your computer. Edit the existing `sysconfig.txt` with a text editor. It holds the user name, password, SSH public key, host name and time zone. Keep the file name and safely eject the card.

The installer copies the file to the new system, and the system deletes it after the first boot. The card keeps its own copy, so delete the password from the card before you store it or pass it on.

If the file contains a mistake, the default settings apply, and the message about the mistake appears only on the serial console.

#### Install on the board {#core67-getting-started-install-os--install-on-the-board}

Keep the serial console connected, as described in [First boot](#core67-getting-started-first-boot). You watch the progress there. Write and check the card as described above before you start: depending on the eMMC, the board may start only from that card.

**1.** Disconnect the 12 V power supply.
**2.** Insert the SDFLASH card into the microSD socket U11.
**3.** Reconnect the power. The board starts the installer in one of these three ways:

| Situation | What the board does | Serial console |
| --- | --- | --- |
| The eMMC has the A/B loader | U-Boot finds the card, checks and verifies `flasher.itb`, and starts the flasher. | `startup: boot medium eMMC (mmc0)`, `startup: checking SD for flasher.itb`, `startup: SDFLASH card; starting the flasher` |
| The eMMC is empty | The boot ROM starts the SD card in its backup boot mode. | `Trying to boot from MMC2`, `startup: boot medium SD card (mmc1)`, `startup: SDFLASH card; starting the flasher` |
| You force the SD boot | Needed when the loader in the eMMC does not check the SD card. Short the boot points as described in the hardware instructions for your board revision, and release them again before the board returns to normal boot. The serial console shows the same SD boot lines as with an empty eMMC. | `Trying to boot from MMC2`, `startup: boot medium SD card (mmc1)` |

The serial console then shows the installer at work:

**Output**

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

**4.** Keep the power on until the line with `done:` appears: `SDFLASH [80s]: done: V1.0.0 written to the eMMC; remove the SD card to restart`. On our board, writing the 432 MiB image took about 80 seconds.
**5.** Remove the card. The board waits for the removal and then restarts from the eMMC on its own; the serial console shows `SD card removed; restarting from the eMMC`.

Do not power off while `SDFLASH ...` messages are still running.

!!! warning "Warning"

    If the loader in the eMMC stops before it checks the SD card, the serial console may stay silent even with the card inserted. Do not erase anything in this situation. Check the module revision and contact support for its SD recovery procedure.


The installer reports the model as `InHand Core67 (core only)` because it uses only SOM hardware. The installed system reports `InHand Core67 on Core67-EVM`.

#### Check the result {#core67-getting-started-install-os--check-the-result}

After the restart, wait for the login prompt and log in as described in [First boot](#core67-getting-started-first-boot). The serial console shows `startup: boot medium eMMC (mmc0)` while the board boots from the eMMC. Then check the module and carrier:

**On the board**

```bash
cat /proc/device-tree/model
```

**Output**

```text
InHand Core67 on Core67-EVM
```

Check the installed version:

**On the board**

```bash
cat /etc/som-release
```

After this installation the file lists `SOM_VERSION=V1.0.0`, the build time and `SOM_LAYOUT=ab1`.

Then check that the board runs slot A of the A/B layout:

**On the board**

```bash
rauc status
```

On a new installation you see `Booted from: rootfs.0 (A)` with slot A at `boot status: good`; slot B stays empty until the first update. The full output and what it means are in [System updates](#core67-system-configuration-system-updates--check-the-active-version).

#### If the installation fails {#core67-getting-started-install-os--if-the-installation-fails}

| What you see | What to do |
| --- | --- |
| The board boots the old system and never mentions the flasher | The board already runs this A/B system, so check that the card is fully inserted and holds the SDFLASH image written from the downloaded file. Look for `startup: SDFLASH card; starting the flasher` in the serial output. If the eMMC runs other firmware whose loader does not check the SD card, force the SD boot as described in [Install on the board](#core67-getting-started-install-os--install-on-the-board). |
| `SDFLASH card not used` in the serial output | The installer signature was rejected and the board continued from eMMC. Write the card again with the downloaded image. |
| The board restarts on its own during the install | When the board started from the SD card and the flasher failed to boot, U-Boot waits 30 seconds and restarts the board. Check that the card holds the image written from the downloaded file, and start again from [Install on the board](#core67-getting-started-install-os--install-on-the-board). |
| The install stops before the `done:` line | Keep the power on and leave the card in while `SDFLASH ...` messages are running. If the board lost power, start again from [Install on the board](#core67-getting-started-install-os--install-on-the-board). |
| No output on the serial console | Check the 12 V supply, the crossed RX and TX wires, the GND wire, and the 115200 8N1 settings. If the loader in the eMMC stops before it checks the SD card, the console may stay silent even with the card inserted; see the note in [Install on the board](#core67-getting-started-install-os--install-on-the-board) and contact support for the SD recovery procedure. |
| The new system does not start after the restart | Leave the SDFLASH card out of the socket and power cycle the board. An installer card left in erases the eMMC at the next start. |

### First boot {#core67-getting-started-first-boot}

This page takes you through the first boot of the Core67-EVK: connect the board, log in for the first time and set your own password. You need the items listed in [Preparation](#core67-getting-started-preparation): the kit, a 12 V power supply, a USB to serial adapter with jumper wires, an Ethernet cable and a computer. If the board has no system installed, follow [Install the OS](#core67-getting-started-install-os) first.

#### Connect the board {#core67-getting-started-first-boot--connect-the-board}

Keep the power disconnected. Connect the adapter to the 3-pin header J4 on the EVM. The header is marked RX, TX and GND. The data wires cross:

| J4 on the board | Adapter |
| --- | --- |
| RX (pin 1) | TX |
| TX (pin 2) | RX |
| GND (pin 3) | GND |

![Wiring the 3.3 V USB-UART adapter to the debug UART J4 on the Core67-EVM](images/core67-j4-crossed-d0af.webp)


Open a serial terminal on the adapter at 115200 baud, 8N1, no flow control. The system console is `ttyS2`. How to install and use a terminal program is in [Serial console](#core67-low-level-development-serial-console--open-a-terminal).

Connect your Ethernet cable to the gigabit RJ45 port J8. Linux names this port `end0` and it gets an address with DHCP. The module's second Ethernet port is a switch with five RJ45 sockets (J9, J10); it has the fixed address `192.168.4.100` for a direct cable to your computer.

#### Power on {#core67-getting-started-first-boot--power-on}

Remove any SDFLASH installer card before you turn on the power.

!!! warning "Warning"

    An SDFLASH card erases the eMMC when the board starts with the card inserted.


Connect the 12 V supply to the DC jack J1. Boot messages appear in the serial terminal.

While it boots, the system sets itself up. The serial console shows the progress and generates the SSH host keys, then finishes with:

```text
You will be asked for a new password at the first login.
256 <fingerprint> root@core67 (ED25519)

Setup complete. Starting the system. Log in as debian on this console or over SSH.
```

Note the fingerprint of the ED25519 key. You compare it when you first connect over SSH.

Wait for the login prompt. Kernel messages can appear on the same line, so press Enter if you do not see it clearly.

```text
core67 login:
```

#### Set the first password {#core67-getting-started-first-boot--set-the-first-password}

The initial account is `debian` and the initial password is listed in [First boot](https://developer.inhand.com/docs/core67/getting-started/first-boot/#set-the-first-password). Until you change the password, it gives no shell: at the first login, on the serial console or over SSH, the system makes you set a new password.

**1.** At the login prompt, enter `debian`.
**2.** Enter the initial password shown in [First boot](https://developer.inhand.com/docs/core67/getting-started/first-boot/#set-the-first-password). The system asks for the current password again.
**3.** Enter the initial password once more.
**4.** Enter your new password. Use at least 12 characters from three of these classes: lowercase letters, uppercase letters, digits and symbols. The characters are not shown.
**5.** Enter the new password again.

Over SSH, the connection closes after the change. Connect again with the new password. This run on the serial console shows the whole sequence:

![First login on the serial console with the forced password change and a second login with the new password](images/core67-first-login-password-9fa1.webp)

!!! warning "Warning"

    The initial password is public, and whoever logs in first sets the new password. Complete the first login on a direct connection or a trusted network, or set your own password in `sysconfig.txt` before you install, as described in [Install the OS](#core67-getting-started-install-os).


#### Log in {#core67-getting-started-first-boot--log-in}

##### On the serial console {#core67-getting-started-first-boot--on-the-serial-console}

At the `core67 login:` prompt, enter `debian` and your password. You get a shell as `debian@core67`. The first time, the password change above happens before you get the shell.

##### With SSH {#core67-getting-started-first-boot--with-ssh}

On your computer, replace `BOARD_IP` with the IP address of `end0`:

```bash
ssh debian@BOARD_IP
```

To find the address, run this on the serial console:

**On the board**

```bash
ip -br address
```

The `end0` line shows the address with its netmask. On the first connection, compare the host key fingerprint with the one shown on the serial console, then enter `yes`. At the first login, the system makes you change the password before you get a shell; over SSH the connection then closes and you log in again with the new password.

##### Without a router {#core67-getting-started-first-boot--without-a-router}

Connect the second Ethernet port (J9 or J10) directly to your computer, set the computer to an unused address in the same network as `192.168.4.100`, then run:

```bash
ssh debian@192.168.4.100
```

#### Check your setup {#core67-getting-started-first-boot--check-your-setup}

Check the module and carrier that the system runs on:

**On the board**

```bash
cat /proc/device-tree/model
```

**Output**

```text
InHand Core67 on Core67-EVM
```

Check the network devices:

**On the board**

```bash
nmcli device status
```

**Output**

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

#### If something goes wrong {#core67-getting-started-first-boot--if-something-goes-wrong}

| What you see | What to do |
| --- | --- |
| No text in the serial terminal | Check the 12 V supply, the crossed RX and TX wires, the GND wire, and the 115200 8N1 settings. |
| Text appears but you cannot type | Connect adapter TX to board RX, and turn off flow control. |
| The system asks for the current password again | Enter the initial password shown in [First boot](https://developer.inhand.com/docs/core67/getting-started/first-boot/#set-the-first-password) the second time, then set your new password. |
| The new password is rejected | Use at least 12 characters from three of these classes: lowercase letters, uppercase letters, digits and symbols. |
| SSH closes right after the password change | This is expected. Connect again and log in with the new password. |
| SSH cannot connect at all | Check the IP address of `end0`, or use the fixed address `192.168.4.100` on the second Ethernet port. |
| `RTC lost power, using firmware build time until synchronized` in the boot messages | Wait for network time after power loss. The EVM real-time clock has no backup battery. |

### Next steps {#core67-getting-started-next-steps}

Your Core67-EVK now boots Debian 13 and you can log in. Pick the task that matches your project next.

#### Choose your next task {#core67-getting-started-next-steps--choose-your-next-task}

| I want to… | Start here |
| --- | --- |
| Configure Ethernet, Wi-Fi or cellular | [Network](#core67-core-os-network) — the first Ethernet port uses DHCP by default, the second port (the switch on J9 and J10) has the fixed address 192.168.4.100/24. |
| Use a display, camera or headset | [Display & audio](#core67-core-os-display-and-audio) — the default software drives a 1024 x 600 panel on the LVDS connector J5. |
| Run the application in a container | [Containers](#core67-application-deployment-containers) — the system ships with Docker. |
| Use the CAN, RS-485, GPIO and other connectors | [GPIO & peripherals](#core67-application-development-gpio-and-peripherals) — check connector locations and pinouts before wiring. |
| Read the full module specification | [Overview & specifications](#core67-hardware-development-overview) — processor, memory, interfaces and connector details of the Core67 module. |
| Build firmware from the SDK | [Build from source](#core67-low-level-development-build-from-source) — build boot firmware, the Linux kernel and the system images. |
| Run firmware on the real-time cores | [Real-time cores](#core67-real-time-cores-overview) — the AM6734 has three Cortex-R5F cores, two of them for user firmware. |
| Design a carrier board for the module | [Hardware development](#core67-hardware-development) — start with the overview, then the interface and mechanical pages. |

#### Check the version you run {#core67-getting-started-next-steps--check-the-version-you-run}

Before you plan updates or builds, check what the board runs. `cat /etc/som-release` shows the firmware version and layout. Compare with the [Version map](#core67-resource-download-version-map) to see which firmware, SDK and image versions belong together.

#### Get help {#core67-getting-started-next-steps--get-help}

- For common questions, see the [FAQ](#core67-faq).
- For which firmware, SDK and image versions belong to a release, see the [Version map](#core67-resource-download-version-map).
- When you contact support, include the firmware version, what you did, the expected result and the relevant part of the serial console output. Remove passwords and private network details from anything you share.

## Core OS {#core67-core-os}

Core OS on Core67 is Debian 13 (arm64) with Linux 6.12.57 and real-time preemption. These pages cover everyday use: checking versions, working with files and storage, networking, display and audio, remote access, and accounts and security.

- [Using Core OS](#core67-core-os-using-core-os)
- [Network](#core67-core-os-network)
- [Display & audio](#core67-core-os-display-and-audio)
- [Remote access](#core67-core-os-remote-access)
- [Users & security settings](#core67-core-os-users-and-security)

### Using Core OS {#core67-core-os-using-core-os}

Core OS is Debian 13 (arm64) with the Linux 6.12.57 kernel and real-time preemption. The root file system is read-only and protected by dm-verity; your data lives in a writable layer and on separate partitions. The system has no graphical desktop, so you use the serial console or SSH.

#### Identify the software {#core67-core-os-using-core-os--identify-the-software}

Before you debug a problem or ask for support, record the versions:

**On the board**

```bash
cat /etc/som-release
grep PRETTY_NAME /etc/os-release
cat /proc/device-tree/model
```

`SOM_VERSION` in `/etc/som-release` is the firmware version. Release V1.0.0 reports `V1.0.0`, and `SOM_BUILD_TIME` shows the build time of the installed image, `2026-12-25T07:04:24Z` for this release. `SOM_LAYOUT` shows the A/B update layout of the installed system. `PRETTY_NAME` shows the Debian release, `Debian GNU/Linux 13 (trixie)`. On a Core67-EVK, the model file prints `InHand Core67 on Core67-EVM`.

The login banner on the serial console shows the kernel release, for example `Linux core67 6.12.57-core67`.

`sudo somctl status` shows the firmware version and the RAUC A/B slot status together.

Check memory and storage with `free -h` and `df -h`.

#### Work with files and storage {#core67-core-os-using-core-os--work-with-files-and-storage}

Keep your own files under `/userdata`. The eMMC is laid out like this:

| Path | What it is | Kept after an update |
| --- | --- | --- |
| `/` | Read-only system with a writable layer on `/userdata` | Changes in the writable layer stay |
| `/userdata` | User data and the writable system layer, ext4 | Yes |
| `/persist` | Persistent system data, ext4 | Yes |
| `/audit` | Audit log partition, ext4 | Yes |
| `/tmp` | Memory-backed tmpfs | No, cleared on restart |

The writable layer that collects changes to system files shares `/userdata`, so your files and installed files use the same space. Check free space with `df -h /userdata`.

List the storage with:

**On the board**

```bash
lsblk -o NAME,SIZE,TYPE,FSTYPE,MOUNTPOINT
```

**Output**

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

`sda` in this example is a connected USB stick. On the eMMC, `mmcblk0p1` holds the bootloader, `p2`–`p5` are the A and B boot and root file system slots, and `p6`–`p8` are the shared partitions. The full partition layout is in [Storage & boot](#core67-system-configuration-storage-and-boot).

System updates use RAUC A/B slots. An update writes the inactive slot; `/userdata`, `/persist` and `/audit` are not rolled back. See [System updates](#core67-system-configuration-system-updates).

New directories under `/userdata` belong to `root`, so create one and give it to your user before you put files there:

**On the board**

```bash
sudo install -d -o debian -g debian /userdata/YOUR_DIR
```

#### Install Debian packages {#core67-core-os-using-core-os--install-debian-packages}

Install a package with `apt`. Refresh the package index, then install:

**On the board**

```bash
sudo apt-get update
sudo apt-get install PACKAGE_NAME
```

Installed files go into the writable layer on `/userdata`, together with your own files. They stay installed across a system update, because the update does not roll back `/userdata`. Check the remaining space with `df -h /userdata`.

For a product, bake the packages you need into a custom image with the SDK instead of installing them on each board. See [Customize the SDK](#core67-low-level-development-customize).

#### Run administrative commands {#core67-core-os-using-core-os--run-administrative-commands}

The first user is `debian`. Prefix a command with `sudo` when it needs administrator rights:

**On the board**

```bash
sudo somctl status
```

Enter your password when prompted. The characters are not displayed.

The `debian` user can read logs and use serial ports, GPIO, I2C and SPI devices without sudo. The user is not in the `docker` group; Docker administration needs sudo. Account and password settings are covered in [Users & security settings](#core67-core-os-users-and-security).

`somctl` is the board tool for status, security and updates:

| Command | What it does |
| --- | --- |
| `sudo somctl status` | Shows the firmware version and the RAUC A/B slot status |
| `sudo somctl security` | Shows the security policy |
| `sudo somctl audit` | Shows audit records |
| `sudo somctl update FILE` | Installs a `.raucb` update bundle and logs the result to the audit log |

#### Manage services and logs {#core67-core-os-using-core-os--manage-services-and-logs}

The board runs systemd. List failed services:

**On the board**

```bash
systemctl --failed --no-pager
```

On a healthy board this prints:

**Output**

```text
0 loaded units listed.
```

Inspect one service and read its log for the current boot:

**On the board**

```bash
systemctl status SERVICE_NAME --no-pager
sudo journalctl -u SERVICE_NAME -b -n 100 --no-pager
```

Press Ctrl+C to stop `journalctl -f` if you follow new messages.

Access events are written to the journal and to `/audit/som.log`; see [Audit log](#core67-core-os-users-and-security--audit-log).

Docker and Docker Compose are installed. Docker starts on first use, or after boot if containers already exist:

**On the board**

```bash
docker --version
docker compose version
```

**Output**

```text
Docker version 26.1.5+dfsg1, build a72d7cd
Docker Compose version 2.26.1-4
```

Container deployment is covered in [Containers](#core67-application-deployment-containers).

#### Set the time and time zone {#core67-core-os-using-core-os--set-the-time-and-time-zone}

The board keeps time with a PCF8563-compatible real-time clock (`rtc0`) and synchronizes over the network with chrony. Check the clock:

**On the board**

```bash
timedatectl
chronyc tracking
```

On a board with the time synchronized, `timedatectl` prints:

**Output**

```text
               Local time: Thu 2026-12-24 09:37:37 UTC
           Universal time: Thu 2026-12-24 09:37:37 UTC
                 RTC time: Thu 2026-12-24 09:37:37
                Time zone: Etc/UTC (UTC, +0000)
System clock synchronized: yes
              NTP service: active
          RTC in local TZ: no
```

!!! warning "Warning"

    The evaluation board has no RTC backup battery, so the clock loses time when power is removed. After a power loss the system starts at the firmware build time and waits for network time. Once synchronized, chrony writes the clock back to `rtc0` while synchronized. For time-sensitive applications, make sure the board has network access.


A fresh board starts in UTC. To set another time zone, replace `Region/City` with a value from the list:

**On the board**

```bash
timedatectl list-timezones
sudo timedatectl set-timezone Region/City
```

If boot messages show `RTC lost power, using firmware build time until synchronized`, wait for network time after a power loss. If the clock repeatedly loses time after synchronization and writeback, check the RTC supply on the carrier board.

#### Restart and power off {#core67-core-os-using-core-os--restart-and-power-off}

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

Wait for shutdown to finish before you disconnect the 12 V supply on the evaluation board.

#### Troubleshooting {#core67-core-os-using-core-os--troubleshooting}

| What you see | What to do |
| --- | --- |
| A command is not found | Check the spelling. Confirm the command exists on your image version. |
| `/userdata` is full | Use `df -h` and `du` to find large files. The writable system layer and installed packages share this partition. |
| A changed system file hides the updated version of the same file after an update | Move your change out of the system paths, then remove the file from the writable layer. |
| `RTC lost power, using firmware build time until synchronized` at every boot | Check the RTC supply on the carrier board. |
| A service does not start | Run `systemctl status SERVICE_NAME --no-pager` and `sudo journalctl -u SERVICE_NAME -b --no-pager`, then fix the first error. |
| The board does not come back after power off | Remove power, wait a few seconds, and reapply the 12 V supply. |
| The board hangs before the login prompt | The SoC watchdog starts with a 60-second runtime setting; a hang before that point may require a power cycle. |

### Network {#core67-core-os-network}

Core67-EVM has one 10/100/1000 Mbps Ethernet port and five 10/100 Mbps ports on a switch, plus Wi-Fi and a Mini PCIe socket for a cellular modem. NetworkManager manages the network interfaces. This page shows the defaults, how to check them and how to change them. The connector positions are shown in the interface diagram in [Hardware interfaces](#core67-hardware-development-hardware-interfaces).

#### Ethernet {#core67-core-os-network--ethernet}

Linux names the RGMII port `end0` and the five-port switch `end1`. `end0` is the RJ45 connector J8. `end1` is the switch behind connectors J9 and J10, so all five of those RJ45 ports are the same interface. Check the interface names with `ip link`. Default configuration:

| Interface | Port | Default configuration |
| --- | --- | --- |
| `end0` | J8, 10/100/1000 Mbps | IPv4 DHCP |
| `end1` | J9 and J10, five 10/100 Mbps ports | Static `192.168.4.100/24`, no default route |

Connect `end0` to a router that assigns addresses with DHCP. To give `end0` a static address, replace every address with values for your network:

**On the board**

```bash
sudo nmcli connection modify primary ipv4.method manual ipv4.addresses YOUR_ADDRESS/PREFIX ipv4.gateway YOUR_GATEWAY ipv4.dns YOUR_DNS
sudo nmcli connection up primary
```

!!! note "Note"

    Changing the connection on the port your SSH session uses can end the session. Make address changes from the serial console when possible.


Use the fixed `192.168.4.100` address on the switch ports to reach the board directly from a computer without a router. Give your computer an unused address in the same subnet.

#### Wi-Fi {#core67-core-os-network--wi-fi}

The board has an RTL8821CS Wi-Fi module on SDIO. Linux names the interface `wlan0`.

Connect the Wi-Fi antenna to the SMA connector CON1 on the EVM. Disconnect the power before you connect or move the antenna cable.

To connect to a network:

**On the board**

```bash
sudo nmcli radio wifi on
sudo nmcli --ask device wifi connect "YOUR_WIFI_SSID" ifname wlan0
```

Enter the Wi-Fi password at the prompt. The characters are hidden.

!!! note "Note"

    The release tests for this version cover Wi-Fi scanning. Connecting to a network is not part of these tests, so check your own network after setup.


#### Bluetooth {#core67-core-os-network--bluetooth}

The Bluetooth part of the Wi-Fi module shares UART0 with the debug console on the EVM and is not enabled. Do not plan on Bluetooth in your application.

#### Cellular {#core67-core-os-network--cellular}

The Mini PCIe socket U51 accepts a USB cellular modem in Mini PCIe format. It does not support PCI Express cards. The system supports the EC200M, EC200S and EC200G USB modems. The Micro SIM card goes into the push-push socket U52.

To fit the modem and SIM:

**1.** Disconnect the 12 V power supply.
**2.** Insert the modem into the Mini PCIe socket U51 and fix it in place.
**3.** Insert a Micro SIM card into the SIM socket U52.
**4.** Reconnect the power.

List the detected modems with:

**On the board**

```bash
mmcli -L
```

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

#### Check the connection {#core67-core-os-network--check-the-connection}

Run `ip -br address` and `nmcli device status` on the board to list the interfaces and the devices NetworkManager has activated. The full device status output is in [Check your setup](#core67-getting-started-first-boot--check-your-setup) in First boot.

The `end0` line shows the address the DHCP server assigned, with its IPv6 link-local address; `end1` always shows `192.168.4.100/24`. In the device status, `ttyUSB5` shows the cellular modem as `connected` when the modem has dialed. The `can*` interfaces are unmanaged by NetworkManager; CAN is covered in [GPIO & peripherals](#core67-application-development-gpio-and-peripherals). A link state alone does not prove Internet access; check your route with `ip route`.

#### Troubleshooting {#core67-core-os-network--troubleshooting}

| What you see | What to do |
| --- | --- |
| `end0` has no address | Check the cable and that the router provides DHCP. |
| You cannot reach `192.168.4.100` | Give your computer an unused address in the same subnet, and connect the cable to a port on J9 or J10. |
| `wlan0` shows `disconnected` | Check that the Wi-Fi antenna is connected at CON1, then run `sudo nmcli radio wifi on` and connect with `sudo nmcli --ask device wifi connect`. |
| The modem is not detected | Run `mmcli -L`. Check that the modem is one of the supported models, seated in U51, and that the SIM is in U52. Restart the board. |
| Boot messages show `Use random MAC address` | The board has no valid identity record. Run `ip link` to identify the address assigned to each interface. |
| The board changes IP addresses | `end0` uses DHCP. Set a static address as shown above, or use the switch ports at `192.168.4.100`. |

### Display & audio {#core67-core-os-display-and-audio}

The display and audio functions on this page are on the Core67-EVM evaluation board. A custom carrier board uses the Core67 module interfaces differently. The default software drives a 1024 x 600 LVDS panel. The MIPI DSI display, the cameras and the second LVDS output are not enabled in the software.

#### Connect a display {#core67-core-os-display-and-audio--connect-a-display}

Connect an LVDS panel to the 40-pin FPC connector J5. The panel must match the supported 1024 x 600 LVDS timing. The EVM also has a second LVDS connector J6 and a 22-pin FPC connector JP1 for a MIPI DSI panel, but the software enables only the LVDS panel on J5.

A different panel needs a device tree change: edit the panel node in the EVM device tree and rebuild the image, as described in [Customize the SDK](#core67-low-level-development-customize).

Keep the power disconnected while you connect the FPC cable. Insert the cable straight into the connector and lock it before applying the 12 V supply to J1.

#### Check the display {#core67-core-os-display-and-audio--check-the-display}

After boot, check that the display driver is loaded:

**On the board**

```bash
grep -Hs . /sys/class/drm/*/status
```

On a Core67-EVM running the released firmware, this prints:

**Output**

```text
/sys/class/drm/card0-LVDS-1/status:connected
```

This confirms that the display driver is loaded. Whether the panel shows a picture you can only see on the panel itself; the picture appears when the kernel starts.

!!! note "Note"

    The release tests for this version did not include a connected LVDS panel, a touch panel or audio playback. Check your panel and audio devices on your own setup.


#### Sound {#core67-core-os-display-and-audio--sound}

The EVM has a 3.5 mm headset jack J7 wired to the TLV320AIC3106 codec. The codec provides headphone playback and microphone capture. Check that the system sees the sound card:

**On the board**

```bash
cat /proc/asound/cards
```

**Output**

```text
 0 [Core67EVM      ]: simple-card - Core67-EVM
                      Core67-EVM
```

Card 0 is the built-in codec.

`alsa-utils` is not preinstalled, but the ALSA library `libasound2` is. Play and record from your application through the ALSA library, or install the command-line tools yourself:

**On the board**

```bash
sudo apt-get install alsa-utils
```

Then record from the headset microphone and play the file back through the jack:

**On the board**

```bash
arecord -d 5 -f cd RECORDING.wav
aplay RECORDING.wav
```

#### Touch {#core67-core-os-display-and-audio--touch}

The display supports an optional I2C touch panel. The kernel registers a connected touch controller as an input device that your application reads like any Linux input device.

If no touch input appears, check that the panel assembly includes the I2C touch option and that the FPC cable is seated at J5.

#### Troubleshooting {#core67-core-os-display-and-audio--troubleshooting}

| What you see | What to do |
| --- | --- |
| No picture on the panel | Power off, reseat the FPC cable at J5, and power on again. Check that the panel matches the supported 1024 x 600 timing. |
| A DSI panel or camera is not detected | The MIPI DSI display, cameras and the second LVDS output are not enabled in the software. Use the LVDS panel on J5, or change the device tree and rebuild. |
| No sound card in `/proc/asound/cards` | Check that the carrier board is a Core67-EVM; the codec is on the evaluation board. |
| `aplay` or `arecord` is not found | Install `alsa-utils` with `sudo apt-get install alsa-utils`. |
| No touch input | Check that the panel assembly includes the I2C touch option, then power off and reseat the FPC cable at J5. |

### Remote access {#core67-core-os-remote-access}

You can log in to Core OS from another computer on the same network with SSH. The board runs an OpenSSH server and accepts password login from the first boot. On a new board, log in with the initial password, and the system immediately requires a password change; the first login is shown in [Users & security settings](#core67-core-os-users-and-security--accounts-created-at-first-boot). There is no remote desktop in Core OS.

#### Log in with SSH {#core67-core-os-remote-access--log-in-with-ssh}

**1.** Connect the board to your network with an Ethernet cable.
**2.** Find the board address with `ip -br -4 addr show end0` on the serial console. For a direct cable to one of the switch ports, use the fixed address `192.168.4.100`; see [Network](#core67-core-os-network--ethernet).
**3.** On your computer, run:

```bash
ssh debian@BOARD_IP
```

**4.** On the first connection, SSH shows the board's host key fingerprint. Each board creates its own SSH host keys during the first-boot setup, and the serial console prints the fingerprint of the ED25519 key then. Compare the two, then enter `yes`.
**5.** Enter the password for `debian`; the characters are not shown. On a new board this is the initial password shown in [First boot](https://developer.inhand.com/docs/core67/getting-started/first-boot/#set-the-first-password), and the system makes you set a new password before you get a shell. Over SSH, the connection closes after the change; log in again with the new password.

The `root` account is locked and cannot log in over SSH.

Type `exit` or press Ctrl+D to close the session.

!!! warning "Warning"

    The first login must happen on a direct connection or a trusted network, because the initial password is public; see [First boot](#core67-getting-started-first-boot) for why, and [Install the OS](#core67-getting-started-install-os) for setting your own password in `sysconfig.txt` before installation.


If the board is reinstalled, it creates a new host key and SSH refuses to connect with a `REMOTE HOST IDENTIFICATION HAS CHANGED` warning. Remove only the old entry, then connect again and check the new fingerprint:

```bash
ssh-keygen -R BOARD_IP
```

An unexpected key change can mean you reached a different device.

#### Use SSH keys {#core67-core-os-remote-access--use-ssh-keys}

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

After key login works for every account that needs remote access, you can turn off password login in the SSH policy. See [Users & security settings](#core67-core-os-users-and-security--ssh-policy), and keep the serial console available while you change SSH settings.

#### Transfer files {#core67-core-os-remote-access--transfer-files}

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

#### Troubleshooting {#core67-core-os-remote-access--troubleshooting}

| What you see | What to do |
| --- | --- |
| `Connection timed out` or `No route to host` | Check that the board is powered and connected, and that your computer is on the same network. Use the address from the serial console. |
| `Connection refused` | Check that the board has finished booting and that the address is correct. Check the SSH service on the serial console with `systemctl status ssh --no-pager`. |
| Key login still asks for a password | Run `ssh -v debian@BOARD_IP` on your computer to see which private key is offered. On the board, check that `~/.ssh` has mode 700 and `~/.ssh/authorized_keys` has mode 600 and holds the key for the account you use. |
| `REMOTE HOST IDENTIFICATION HAS CHANGED` | If you reinstalled the board, remove the old entry with `ssh-keygen -R BOARD_IP`. Otherwise, check that you reached the right device. |
| The password is rejected | The password was set on first boot. Reset the system with the SD card installer if it is lost; this erases the eMMC. |

### Users & security settings {#core67-core-os-users-and-security}

This page describes accounts, passwords and SSH access on Core OS. Core67 ships one account, `debian`, with the initial password shown in [First boot](https://developer.inhand.com/docs/core67/getting-started/first-boot/#set-the-first-password). The rest of the system stays locked down: `root` is locked and the security policy controls passwords, SSH and audit logging.

#### Accounts created at first boot {#core67-core-os-users-and-security--accounts-created-at-first-boot}

The first boot sets the system up by itself, without a serial console or a restart. The console shows `som-enroll.service` enrolling the first local administrator and the board creating its own SSH host keys, then prints:

```text
Setup complete. Starting the system. Log in as debian on this console or over SSH.
```

The initial account is `debian` and the initial password is listed in [First boot](https://developer.inhand.com/docs/core67/getting-started/first-boot/#set-the-first-password). Until you change the password, the initial password gives no shell, runs no command and transfers no file. The steps of the first login are in [First boot](#core67-getting-started-first-boot--set-the-first-password).

The `root` account stays locked. Each board creates its own SSH host keys. The `debian` user can read logs and use serial ports, GPIO, I2C and SPI devices without sudo, and is not added to the `docker` group; Docker administration needs sudo.

#### Password rules and lockout {#core67-core-os-users-and-security--password-rules-and-lockout}

Every password must have at least 12 characters and characters from at least three of these classes: lowercase letters, uppercase letters, digits and symbols.

A password that does not meet the rules is rejected at first login and when you change it later. After 5 failed login attempts, login is locked for 600 seconds (10 minutes). Wait 10 minutes and try again.

These settings are in the `[account]` section of the security policy (`security.toml`), which is signed as part of the system initramfs. Change them by building a custom image with the SDK, not by editing a file on the board. See [Customize the SDK](#core67-low-level-development-customize). `sudo somctl security` shows the policy that is active on the board.

#### Change your password {#core67-core-os-users-and-security--change-your-password}

Run `passwd` as the user whose password you want to change. Enter the current password once and the new password twice. Nothing is displayed while you type.

**On the board**

```bash
passwd
```

The same rules apply to the new password. If the password is rejected, use more characters or more character classes.

#### Add a user {#core67-core-os-users-and-security--add-a-user}

Create the user and set a password that meets the rules above:

**On the board**

```bash
sudo adduser --gecos '' --disabled-password USERNAME
sudo passwd USERNAME
```

The new user can log in on the serial console and over SSH, but does not have the device access the first user has. Give the new user the access it needs with group membership; the change takes effect at the next login.

#### SSH policy {#core67-core-os-users-and-security--ssh-policy}

SSH password login is enabled by default and is controlled by the `[ssh]` section of the security policy in `security.toml`, which is signed into the system initramfs. Set up key login first, as described in [Remote access](#core67-core-os-remote-access--use-ssh-keys), and confirm key login works for every account before you disable password login. Keep the serial console available while you change SSH settings.

#### Firewall {#core67-core-os-users-and-security--firewall}

Core OS includes `nftables` and `iptables` for your own packet filtering rules. Check the rules that are active on the board with:

**On the board**

```bash
sudo nft list ruleset
```

#### Audit log {#core67-core-os-users-and-security--audit-log}

Access events are written to the journal and to `/audit/som.log`. The log rotates at 1 MiB and keeps 16 files. Arguments of sudo commands are omitted from the log.

`sudo somctl audit` shows audit records. `sudo somctl security` shows the security policy:

**On the board**

```bash
sudo somctl audit
sudo somctl security
```

#### Troubleshooting {#core67-core-os-users-and-security--troubleshooting}

| What you see | What to do |
| --- | --- |
| The new password is rejected | Use at least 12 characters from three classes: lowercase, uppercase, digits and symbols. |
| Login is locked | 5 failed login attempts lock login for 10 minutes. Wait 10 minutes and try again. |
| SSH logs in but immediately asks for a password change | This is normal on a board whose password has not been changed yet. Complete the change; over SSH the connection then closes, and you log in again with the new password. |
| You cannot run Docker commands without sudo | This is intended. The first user is not in the `docker` group. |
| You are locked out and lost the password | Reinstall the system with the SD card installer. This erases the eMMC. |

## System configuration {#core67-system-configuration}

These pages explain how Core67 stores data and boots, which settings you can change on the running device, how signed A/B system updates work, and how the watchdog and the real-time clock behave.

### About these pages {#core67-system-configuration--about-these-pages}

Read the pages in this section when you set up storage, change device settings, install a system update, or rely on the watchdog or the real-time clock in your product. Start with [Storage & boot](#core67-system-configuration-storage-and-boot) to see where your data lives and how the A/B slots work.


- [Storage & boot](#core67-system-configuration-storage-and-boot)
- [System settings](#core67-system-configuration-system-settings)
- [System updates](#core67-system-configuration-system-updates)
- [Watchdog & RTC](#core67-system-configuration-watchdog-and-rtc)

### Storage & boot {#core67-system-configuration-storage-and-boot}

Core67 boots from its 8 GB eMMC. The boot ROM, U-Boot SPL and U-Boot verify the images before they run, and the kernel runs from a read-only, dm-verity-protected root file system. This page explains the boot sequence, the eMMC layout, where your data is kept, and how the board starts from an SD card installer. To write an installer card, see [Install the OS](#core67-getting-started-install-os).

#### Boot sequence {#core67-system-configuration-storage-and-boot--boot-sequence}

Watch the boot on the [serial console](#core67-low-level-development-serial-console) at 115200 8N1.

| Stage | What happens | What you see on the serial console |
| --- | --- | --- |
| Boot ROM and first SPL stage | The boot ROM starts the Cortex-R5F SPL from the eMMC. The SPL loads the TI system firmware and holds the PMIC watchdog. | `PMIC watchdog: on hold`, `Trying to boot from MMC1` |
| TF-A (BL31) | Trusted Firmware-A 2.13 starts on the Cortex-A53. | `NOTICE:  BL31: v2.13.0(release):11.02.02.05` |
| U-Boot | U-Boot SPL and U-Boot 2025.01 load from the `loader` partition on the eMMC (`mmc0`). They verify each image against RSA-4096 signatures, print the boot medium and the active slot, and check the SD card for an installer payload. | `U-Boot 2025.01-core67-1.0.0`, `startup: boot medium eMMC (mmc0)`, `startup: mmc0 slot A` |
| Kernel FIT | U-Boot loads the signed FIT with Linux 6.12.57 and starts it. | `Verifying Hash Integrity ... sha512,rsa4096:custMpk+ OK`, `Starting kernel ...` |
| Linux | The kernel mounts the read-only root file system of the active slot (partition 3). The initramfs verifies it with dm-verity and puts the writable layer on `/userdata`. | `Linux version 6.12.57-core67`, `som-init: slot A rootfs verified` |
| Login prompt | Debian 13 finishes starting, and the console shows the login prompt. | `Debian GNU/Linux 13 core67 ttyS2`, `core67 login:` |

#### Full boot log {#core67-system-configuration-storage-and-boot--full-boot-log}

The following log shows a complete normal start, from power-on to the login prompt. It was recorded on a Core67-EVM running firmware V1.0.0 on the first boot after installation, so it also shows the initial setup. Long hash values are left out.

**Output**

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

#### Partition layout {#core67-system-configuration-storage-and-boot--partition-layout}

The eMMC layout is defined in `layout.toml` in the SDK:

| Partition | Start | Size | Contents |
| --- | ---: | ---: | --- |
| `loader` | 1 MiB | 15 MiB | `tiboot3.bin`, `tispl.bin`, `u-boot.img` |
| `boot_a` | 16 MiB | 32 MiB | Signed FIT for slot A |
| `rootfs_a` | 48 MiB | 384 MiB | Read-only EROFS and dm-verity data for slot A |
| `boot_b` | 432 MiB | 32 MiB | Signed FIT for slot B |
| `rootfs_b` | 464 MiB | 384 MiB | Read-only EROFS and dm-verity data for slot B |
| `audit` | 848 MiB | 32 MiB | Audit log |
| `persist` | 880 MiB | 32 MiB | Persistent system data |
| `userdata` | 912 MiB | Remaining space | Writable system layer and user data |

On the device, the partitions appear as `mmcblk0p1` to `mmcblk0p8` in the order of this table, with the eMMC as `mmcblk0`. A newly written image lists only `loader` in its partition table. U-Boot creates the full partition table at first boot and prints `startup: creating complete GPT on mmc0`. Slot A starts as the confirmed system and slot B starts empty. Check the layout on the board with `lsblk`:

**On the board**

```bash
lsblk -o NAME,SIZE,TYPE,FSTYPE,MOUNTPOINT
```

The full `lsblk` output is in [Using Core OS](#core67-core-os-using-core-os--work-with-files-and-storage); the key lines are:

**Output**

```text
mmcblk0        7.3G disk
`-mmcblk0p8    6.4G part ext4   /userdata
```

#### Where data is kept {#core67-system-configuration-storage-and-boot--where-data-is-kept}

The root file system is read-only. Your writes go to a writable layer on top of it, and they survive a reboot and a system update.

| Path | What is stored there |
| --- | --- |
| `/userdata` | Writable system layer and your data |
| `/persist` | Persistent system data |
| `/audit` | Audit log. Rotates at 1 MiB and keeps 16 files. |
| Root file system | Read-only EROFS, protected by dm-verity. Changed only by a system update. |

Check the free space and the mounts with `df -h`. The writable layer is the `overlay` mount on `/`, backed by `/dev/mmcblk0p8`. On the measured device, `/userdata` is 6.2G with 5.9G available on a fresh system.

#### Boot from another device {#core67-system-configuration-storage-and-boot--boot-from-another-device}

The board can start from the SD card in three ways:

| Situation | What the board does | Serial console |
| --- | --- | --- |
| The eMMC is empty | The boot ROM starts the SD card in its backup boot mode. | `Trying to boot from MMC2`, `startup: boot medium SD card (mmc1)` |
| The eMMC has the A/B loader | U-Boot checks the SD card for an installer payload at every boot. If it finds a valid SDFLASH card, it checks and verifies `flasher.itb` and starts the installer. If the installer signature is rejected, U-Boot prints `SDFLASH card not used` and continues from eMMC, so an empty slot or a data card does not affect eMMC boot. | `startup: checking SD for flasher.itb`, `startup: SDFLASH card; starting the flasher` |
| You force the SD boot | Needed when the loader in the eMMC does not check the SD card. Short the boot points as described in the hardware instructions for your board revision, and release them again before the board returns to normal boot. | `Trying to boot from MMC2`, `startup: boot medium SD card (mmc1)` |

To write the installer card and flash the eMMC, follow the steps in [Install the OS](#core67-getting-started-install-os).

!!! warning "Warning"

    Starting the board with an accepted SDFLASH card erases the eMMC user area, including your data in `/userdata`; see [Install the OS](#core67-getting-started-install-os).


If the eMMC loader stops before checking the SD card, the serial console may stay silent even with the card inserted; contact support for the SD recovery procedure.

### System settings {#core67-system-configuration-system-settings}

The Core67 system is a read-only image with a writable layer. You can change the host name, the time zone, network settings and your own password on the running device, and the changes survive a reboot and an update. Only the kernel, the device trees and the security policy are fixed in the image and need a new build.

#### Host name {#core67-system-configuration-system-settings--host-name}

The host name is `core67` after installation. Show the current host name:

**On the board**

```bash
hostnamectl
```

Set a new host name:

**On the board**

```bash
sudo hostnamectl set-hostname core67-01
```

Log in again or run `hostnamectl` to confirm the new name. The setting survives a reboot.

You can also set the host name before installation: edit `sysconfig.txt` on the written installer card. See [Install the OS](#core67-getting-started-install-os).

#### Time zone {#core67-system-configuration-system-settings--time-zone}

The board ships with the `Etc/UTC` time zone. Show the current settings:

**On the board**

```bash
timedatectl
```

**Output**

```text
                Time zone: Etc/UTC (UTC, +0000)
```

The full `timedatectl` output, including the RTC lines, is shown in [Set the time and time zone](#core67-core-os-using-core-os--set-the-time-and-time-zone).

Set another time zone:

**On the board**

```bash
sudo timedatectl set-timezone Europe/Berlin
```

Run `timedatectl` again and check the `Time zone` line to confirm. Keep the RTC in UTC; the `RTC in local TZ: no` line shows the recommended setting.

#### Network profiles {#core67-system-configuration-system-settings--network-profiles}

| Port | Default configuration |
| --- | --- |
| First Ethernet port (`end0`) | IPv4 DHCP |
| Second Ethernet port (`end1`, five-port switch) | Static `192.168.4.100/24`, no default route |
| Cellular modem | Dials automatically when a supported modem and SIM are present. The APN follows the SIM operator. Ethernet is preferred. |

Check the current state with `nmcli device status`. On the measured board, `end0` and `end1` are connected and the modem interface `ttyUSB5` shows the cellular connection.

`end0` receives its address from the DHCP server on your network, so the address differs from site to site. To see the address each port has, run this on the board or on the serial console:

**On the board**

```bash
ip -br address
```

See [Network](#core67-core-os-network) for how to change the profiles with `nmcli`, how to stop the automatic cellular dialing, and how to set the APN. Changing network settings may need sudo.

#### Other settings {#core67-system-configuration-system-settings--other-settings}

- **Your password**: run `passwd` to change it. The rules are at least 12 characters from three of the classes lowercase, uppercase, digits and symbols. See [Users & security settings](#core67-core-os-users-and-security).
- **Audit log**: access events are logged on the device. See [Audit log](#core67-core-os-users-and-security--audit-log) for where the log is written and how it rotates.
- **System services**: you can enable and disable services on the device with `systemctl`. Check for failed units with `systemctl --failed`; the measured board reports `0 loaded units listed`.
- **Devices**: the first user can read logs and use serial ports, GPIO, I2C and SPI devices without sudo. The first user is not added to the `docker` group.

#### Settings that need a new image {#core67-system-configuration-system-settings--settings-that-need-a-new-image}

Files you change on the device are kept on the writable layer and survive a reboot and an update; see [Storage & boot](#core67-system-configuration-storage-and-boot). The following are fixed in the image and are changed only with the SDK:

- Kernel configuration, in the `hardware.config` and `runtime.config` fragments
- Device trees
- The security policy in `security.toml`: SSH password login, the password rules, login lockout, and the update downgrade policy in `[ota]`

Build a new image with the SDK and install it as a signed update. See [System updates](#core67-system-configuration-system-updates).

### System updates {#core67-system-configuration-system-updates}

Core67 uses signed A/B updates with RAUC. An update bundle is written to the inactive slot while the system keeps running. After a reboot, the new slot becomes active; if it fails to start, the board returns to the previous slot automatically.

!!! note "Note"

    The release board test for V1.0.0 passed an A/B update and a rollback on a board.


#### Before you start {#core67-system-configuration-system-updates--before-you-start}

**1.** Check the running version:

**On the board**

```bash
cat /etc/som-release
```

The file shows the product, the version in `SOM_VERSION` and the build time in `SOM_BUILD_TIME`. Compare the version with the [version map](#core67-resource-download-version-map) to identify your release.

**2.** Get the update bundle for Core67, named `Core67-<version>.raucb`, for example `Core67-V1.0.0.raucb`. Download it together with the matching `SHA256SUMS` file and check the bundle against it.
**3.** Copy the bundle to the board. Replace `BOARD_IP` with the address of the board; find it with `ip -br address` on the board:

```bash
scp Core67-V1.0.0.raucb debian@BOARD_IP:/tmp/
```

**4.** Make sure the board has stable power during the update and the following reboot.

The update writes only to the inactive slot, so the running system is not modified while `rauc install` runs. RAUC checks the signature, the product and the version of every bundle with either command below.

#### Install an update {#core67-system-configuration-system-updates--install-an-update}

**On the board**

```bash
sudo rauc install /tmp/Core67-V1.0.0.raucb
sudo reboot
```

`rauc install` writes the bundle to the inactive slot and reports its result. The new version starts only after the reboot.

Alternatively, run `sudo somctl update /tmp/Core67-V1.0.0.raucb`. It does the same as `rauc install` and also adds the result to the audit log.

#### Check the active version {#core67-system-configuration-system-updates--check-the-active-version}

After the restart, check the slots:

**On the board**

```bash
sudo rauc status
```

On a board before its first update, the output looks like this:

**Output**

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

`Booted from` names the slot the board runs from, and `Activated` under Bootloader names the slot the bootloader selects. Each slot in Slot States carries a `boot status`:

- On a new installation the board runs slot A (`Booted from: rootfs.0 (A)`) and slot B shows `boot status: bad`, because it is empty until the first update.
- After an update, `Booted from` names the new slot and its `boot status` must be `good`.

The new slot is confirmed only when setup is complete, the mounts work and dm-verity is healthy. After three unconfirmed attempts, the next boot returns to the previous slot.

`sudo somctl status` shows the firmware version and the RAUC status together.

#### Rollback {#core67-system-configuration-system-updates--rollback}

Rollback is automatic. If the new slot cannot be confirmed, the next boot returns to the previous slot after three unconfirmed attempts. No manual command is needed.

The shared loader and the user data are not rolled back. Which data an update keeps is listed in [Where data is kept](#core67-system-configuration-storage-and-boot--where-data-is-kept).

#### What is kept {#core67-system-configuration-system-updates--what-is-kept}

| Data | After an update |
| --- | --- |
| `/userdata`, including your files and the writable system layer | Kept |
| `/persist` | Kept |
| `/audit` | Kept |
| Root file system of the inactive slot | Replaced by the bundle |
| Shared loader (`loader` partition) | Replaced only when the bundle has a higher `LOADER_VERSION` |

#### If the update is rejected {#core67-system-configuration-system-updates--if-the-update-is-rejected}

| What you see | What to do |
| --- | --- |
| The bundle version is older than the running version | The default policy rejects downgrades. Install an older version with an SDFLASH installer card instead; see [Downgrade](#core67-system-configuration-system-updates--downgrade). |
| The bundle is for another product | Use a bundle built for Core67. RAUC compares the product in the bundle with the board. |
| The bundle signature is not trusted | The bundle was signed with different keys than the ones on the board. Use a bundle signed with the keys the board trusts. |

#### Downgrade {#core67-system-configuration-system-updates--downgrade}

The default policy rejects firmware older than the running version. `rauc install` and `somctl update` both apply this limit. SDFLASH does not apply this limit.

!!! warning "Warning"

    To install an older version, write it to the board with an SDFLASH installer card. Starting the board with an accepted installer card erases the eMMC user area. Back up your data first. See [Storage & boot](#core67-system-configuration-storage-and-boot).


The downgrade policy is part of the signed `security.toml` in the image (`[ota]` with `current`, `minimum` or `none`) and is changed with the SDK, not on the device.

The shared loader is replaced only when the bundle has a higher `LOADER_VERSION`. To replace an older loader that has the same version suffix, back up your data and reinstall with SDFLASH.

### Watchdog & RTC {#core67-system-configuration-watchdog-and-rtc}

Core67 has a watchdog on the PMIC and the SoC, and two real-time clocks. The real-time clock on the evaluation board has no backup battery and loses time when power is removed. This page explains how they work, how to check them and what the time-related boot messages mean.

#### Watchdog {#core67-system-configuration-watchdog-and-rtc--watchdog}

The boot firmware holds the PMIC watchdog so that early startup is not interrupted. On the [serial console](#core67-low-level-development-serial-console), the first SPL stage prints:

```text
PMIC watchdog: on hold
```

After the kernel starts, Linux runs the SoC watchdog with a 60-second runtime setting. If the system hangs before Linux starts the watchdog, the board does not restart by itself and may require a power cycle.

Confirm the watchdog stage from the boot output: the `PMIC watchdog: on hold` line appears in the [full boot log](#core67-system-configuration-storage-and-boot) on the Storage & boot page. The release board test for V1.0.0 passed the watchdog.

#### Real-time clock {#core67-system-configuration-watchdog-and-rtc--real-time-clock}

The board has two clocks:

| Device | Clock |
| --- | --- |
| `rtc0` | JSM8563T, PCF8563-compatible, on the I2C bus at address `0x51` |
| `rtc1` | SoC real-time clock |

!!! warning "Warning"

    The Core67-EVM has no backup battery for the real-time clock. The clock loses time when power is removed, and the board starts at the firmware build time until it synchronizes over the network. For time-sensitive applications, make sure the board has network access.


At boot, Linux reads `rtc0`. If the time is invalid after power loss, the system starts at the firmware build time.

Run `timedatectl` to see both clocks; the `RTC time` line is the real-time clock. The full output, with the RTC, time zone and synchronization lines, is shown in [Set the time and time zone](#core67-core-os-using-core-os--set-the-time-and-time-zone).

Check both clocks directly:

**On the board**

```bash
date -u
sudo hwclock --show --utc --rtc /dev/rtc0
```

You do not need to set the real-time clock by hand: once the system time is synchronized, the kernel writes it back to `rtc0` while synchronized. Keep the RTC in UTC, as shown by the `RTC in local TZ: no` line in the `timedatectl` output.

#### Time synchronization {#core67-system-configuration-watchdog-and-rtc--time-synchronization}

The board synchronizes its clock over the network with chrony. On a connected board, `timedatectl` shows `System clock synchronized: yes` and `NTP service: active`.

Check the synchronization state in detail:

**On the board**

```bash
chronyc tracking
```

#### Boot messages about the clock {#core67-system-configuration-watchdog-and-rtc--boot-messages-about-the-clock}

| What you see | What it means and what to do |
| --- | --- |
| `RTC lost power, using firmware build time until synchronized` | The real-time clock lost power. Wait for network time after power loss. If the clock repeatedly loses time after synchronization and writeback, check the RTC supply. |

## Application deployment {#core67-application-deployment}

This section covers running ready-made applications on Core67: Docker containers, and the list of verified software and peripherals.

### About these pages {#core67-application-deployment--about-these-pages}

Start with [Containers](#core67-application-deployment-containers) if you ship your application as a Docker image. Check [Works with Core67](#core67-application-deployment-works-with) to see which peripherals have been verified on the board and which functions have not been tested yet.


- [Containers](#core67-application-deployment-containers)
- [Partner applications](#core67-application-deployment-partner-applications)
- [Works with Core67](#core67-application-deployment-works-with)

### Containers {#core67-application-deployment-containers}

Core67 runs your applications in containers. Docker and Docker Compose are already installed, so you can package an application on your computer and run the same image on the board.

!!! note "Note"

    The versions below were checked on a Core67-EVM running the default software. The Docker commands in this page are generic Docker usage; pulling images from a registry needs Internet access.


#### What is included {#core67-application-deployment-containers--what-is-included}

The image ships with Docker and Docker Compose. Check the versions on the board:

**On the board**

```bash
docker --version
docker compose version
```

**Output**

```text
Docker version 26.1.5+dfsg1, build a72d7cd
Docker Compose version 2.26.1-4
```

Core67 is an Arm 64-bit (`arm64`, also called `aarch64`) system. Pull images that provide an `arm64` variant; images built only for `amd64` do not run.

Docker does not start at boot until containers exist. It starts on first use, or after boot once you have created containers. Docker commands need `sudo`: the first user is not a member of the `docker` group.

#### Run your first container {#core67-application-deployment-containers--run-your-first-container}

**1.** Connect to the board over SSH or the serial console.
**2.** Pull and run the `hello-world` test image:

**On the board**

```bash
sudo docker run --rm hello-world
```

The message confirms that the Docker client, the daemon and the connection to the registry work. With `--rm`, the container is removed when it exits.

#### Use Compose {#core67-application-deployment-containers--use-compose}

Put your services in a `compose.yaml` file and start them from its directory. This example serves a static page with nginx on port 8080:

**On the board**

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

`ports` publishes container port 80 on port 8080 of the board, and `volumes` makes the `html` directory available inside the container. From another computer on the network, open `http://BOARD_IP:8080/`.

Stop the services with `sudo docker compose down`.

#### Where data is stored {#core67-application-deployment-containers--where-data-is-stored}

The root file system is read-only. Application data, images and container layers go to the writable layer, which is backed by the `userdata` partition `/dev/mmcblk0p8`. `lsblk` lists this partition as 6.4G. After the first boot, `df -h` shows 6.2G with 5.9G available. Check your free space with `df -h`.

Docker stores its data under `/var/lib/docker` on this writable layer, so images, containers and volumes survive a reboot and a system update. Anything written inside a container is lost when the container is recreated; keep application data in a bind mount, for example a folder in your home directory.

#### Access devices from a container {#core67-application-deployment-containers--access-devices-from-a-container}

A container sees only the devices you pass to it. Give it the device nodes it needs with `--device`, for example a serial port:

**On the board**

```bash
sudo docker run --rm -it --device /dev/ttyS1 debian:trixie-slim bash
```

The RS-485 ports are `ttyS0`, `ttyS1` and `ttyS3` to `ttyS8`; the debug console is `ttyS2`. See [GPIO & peripherals](#core67-application-development-gpio-and-peripherals) for the device node of each interface. Your user can read serial ports, GPIO, I2C and SPI devices directly on the board, but a container still needs the matching `--device` option, and if the container does not run as root, add the matching groups with `--group-add`. Avoid `--privileged`: it exposes every device and removes most isolation.

#### Start at boot {#core67-application-deployment-containers--start-at-boot}

Docker starts after boot once containers exist. Add a restart policy so a container comes back with Docker:

**On the board**

```bash
sudo docker update --restart unless-stopped my-container
```

For Compose services, set `restart: unless-stopped` on each service in the Compose file, as in the example above.

#### Troubleshooting {#core67-application-deployment-containers--troubleshooting}

| What you see | What to do |
| --- | --- |
| `permission denied` on the Docker socket | The first user is not in the `docker` group. Run the command with `sudo`. |
| `Cannot connect to the Docker daemon` | Check the service with `sudo systemctl status docker --no-pager`. Docker starts on first use or after boot once containers exist. |
| `no matching manifest for linux/arm64` | The image has no Arm 64-bit variant. Pick a multi-architecture image or build your own for `arm64`. |
| Pulling an image times out | The board cannot reach the registry. Check Internet access and DNS. |
| `no space left on device` | The writable layer shares the `userdata` partition. Remove unused images with `sudo docker image prune` and check `df -h`. |
| Container does not start after reboot | Docker only starts after boot if containers already exist, and the container needs a restart policy. Check with `sudo docker ps -a`. |
| A published port is not reachable | Check `sudo docker compose ps` for the port mapping, and check the board address with `ip -br -4 addr`. |
| A service fails after boot | Run `systemctl --failed --no-pager`. On this image it reports `0 loaded units listed` in the default state. |

### Partner applications {#core67-application-deployment-partner-applications}

This page lists third-party applications that have actually been run on Core67. Each entry gives the version, the installation steps and the observed result. Applications without a test record on this board are not listed.

!!! note "Note"

    The Node-RED steps below were tested on 2026-12-26 on a Core67-EVM running firmware V1.0.0 with Docker 26.1.5. The commands, outputs and figures come from that test.


#### Node-RED {#core67-application-deployment-partner-applications--node-red}

Node-RED is a browser-based editor for connecting devices, APIs and online services. It runs in a Docker container from the `nodered/node-red` image (latest tag, pulled on 2026-12-26). The container runs Node-RED 5.0.12 on Node.js 24.24.0, for the `arm64` architecture. The image digest is `sha256:00fffe22270e5d7428240f1ba249dcb5ef7559e2744ffe0878d6d5eb94d032c8`. Docker commands need `sudo`; see [Containers](#core67-application-deployment-containers).

##### Start the container {#core67-application-deployment-partner-applications--start-the-container}

**1.** Connect to the board over SSH or the serial console.
**2.** Create a volume for the flows, start the container and check its status:

**On the board**

```bash
sudo docker volume create node_red_data
sudo docker run -d --name nodered --restart unless-stopped \
-p 1880:1880 -v node_red_data:/data nodered/node-red
sudo docker ps
```

The first run downloads the image from Docker Hub, so the board needs access to it. If the download times out, configure a registry mirror or a proxy as described in the Docker documentation. `docker images` reports the image at 695 MB; it takes about 800 MB of storage on the board.

`docker ps` first reports `health: starting`, then `(healthy)` after about 31 seconds. The editor answers about 9 seconds after the container starts:

**Output**

```text
CONTAINER ID   IMAGE              COMMAND             CREATED          STATUS                    PORTS                                       NAMES
94c2ee6a1979   nodered/node-red   "./entrypoint.sh"   33 seconds ago   Up 31 seconds (healthy)   0.0.0.0:1880->1880/tcp, :::1880->1880/tcp   nodered
```

##### Open the editor {#core67-application-deployment-partner-applications--open-the-editor}

**1.** Find the board address with `ip -br -4 address` on the board.
**2.** On a computer in the same network, open `http://BOARD_IP:1880/` in a browser.

The first visit asks whether to enable update notifications and shows a welcome wizard. You can dismiss both.

##### Deploy a first flow {#core67-application-deployment-partner-applications--deploy-a-first-flow}

This flow serves two HTTP endpoints.

First endpoint, `GET /hello`:

**1.** Drag an `http in` node into the workspace. Set the method to GET and the URL to `/hello`.
**2.** Add a `template` node after it and set the content to `Hello from Node-RED on this board`.
**3.** Add an `http response` node after the template node.
**4.** Wire the nodes together.

Second endpoint, `GET /temperature`:

**1.** Drag an `http in` node. Set the method to GET and the URL to `/temperature`.
**2.** Add a `read file` node after it. Set the filename to `/sys/class/thermal/thermal_zone0/temp` and the output to `a single utf8 string`.
**3.** Add a `function` node after the read file node and enter:

```javascript
msg.payload = { celsius: Number(msg.payload) / 1000 };
return msg;
```

**4.** Add an `http response` node after the function node.
**5.** Wire the nodes and click **Deploy**.

![Node-RED editor served from a Core67-EVM, showing a flow with two HTTP endpoints](images/node-red-editor-237f.webp)

Check both endpoints from your computer:

```bash
curl http://BOARD_IP:1880/hello
curl http://BOARD_IP:1880/temperature
```

**Output**

```text
Hello from Node-RED on this board
{"celsius":50.158}
```

The temperature is the reading of the SoC's internal temperature sensor; it changes with each request.

##### Protect the editor {#core67-application-deployment-partner-applications--protect-the-editor}

!!! warning "Warning"

    The editor has no login by default, and port 1880 is reachable from the whole network. Set up a login or restrict the port to the board itself before you use Node-RED permanently.


To set up a login, run each step on the board:

**1.** Create a password hash:

**On the board**

```bash
sudo docker exec -it nodered npx node-red admin hash-pw
```

Enter a password. The command prints one line starting with `$2`.

**2.** Copy the settings file out of the container:

**On the board**

```bash
sudo docker cp nodered:/data/settings.js settings.js
```

**3.** Edit `settings.js`. Remove the `//` from the start of each line of the `adminAuth` block and replace the value of `password` with the hash from step 1.
**4.** Copy the file back and restart the container:

**On the board**

```bash
sudo docker cp settings.js nodered:/data/settings.js
sudo docker restart nodered
```

After this change, a request to `/flows` without logging in returns 401. The flow's own HTTP endpoints are not protected by the editor login: `/hello` and `/temperature` still answer without a login.

To keep the port to the board itself, start the container with `-p 127.0.0.1:1880:1880` instead of `-p 1880:1880`. Connections from the network are then refused. On your computer, open a tunnel to the board:

```bash
ssh -N -L 18800:127.0.0.1:1880 debian@BOARD_IP
```

Then open `http://127.0.0.1:18800/` in a browser.

See the official [Securing Node-RED](https://nodered.org/docs/user-guide/runtime/securing-node-red) notes for more ways to protect the editor.

##### Update or remove {#core67-application-deployment-partner-applications--update-or-remove}

The flows are stored in the `node_red_data` volume. In the test, the flows survived a `docker restart`, removing the container and recreating it with the same volume, and restarting the Docker service; the endpoints kept responding. `--restart unless-stopped` brings the container back when the Docker service starts. Recovery after a power cycle of the whole board was not tested.

To update to a newer image, pull it and replace the container:

**On the board**

```bash
sudo docker pull nodered/node-red
sudo docker rm -f nodered
```

Then run the same `docker run` command as in [Start the container](#core67-application-deployment-partner-applications--start-the-container). The flows are kept in the `node_red_data` volume.

To remove Node-RED completely:

**On the board**

```bash
sudo docker rm -f nodered
sudo docker volume rm node_red_data
```

!!! warning "Warning"

    `sudo docker volume rm node_red_data` deletes the flows together with the volume.


##### Resource use {#core67-application-deployment-partner-applications--resource-use}

On the Core67-EVM, the container uses 64 MB of memory at idle with CPU use close to 0%. The board has 887 MB of memory available in total; 647 MB remained available while Node-RED was running.

#### Related pages {#core67-application-deployment-partner-applications--related-pages}

- [Containers](#core67-application-deployment-containers): Docker on Core67, storage layout and why the commands use `sudo`.
- [Works with Core67](#core67-application-deployment-works-with): the verification list that includes this test.

### Works with Core67 {#core67-application-deployment-works-with}

This page lists software, modules and peripherals that have been checked on Core67 hardware. Everything in the first table was observed on a Core67-EVM running the default software, and the release board test covers the same release. Items that have not been checked are listed separately at the end.

#### Verified on Core67-EVM {#core67-application-deployment-works-with--verified-on-core67-evm}

| Item | What was verified |
| --- | --- |
| Gigabit Ethernet (J8) | The port comes up as `end0` and receives an address by DHCP. |
| Ethernet switch ports (J9, J10) | The switch comes up as `end1` with the fixed address `192.168.4.100/24`; one switch port is exercised in the release board test. |
| USB cellular modem | A modem dials automatically; the connection comes up as `ppp0` and receives an address. Supported models: EC200M, EC200S, EC200G. |
| Wi-Fi module (RTL8821CS) | The device is present as `wlan0`; the release board test passed a Wi-Fi scan. |
| USB 3.0 storage (USB1) | The release board test passed USB 3.0 storage with an exFAT file system. |
| RTC (JSM8563T) | The RTC reports the time as `/dev/rtc0`; chrony keeps the system clock synchronized. The board has no RTC backup battery. |
| CAN FD (J13) | Six ports enumerate as `can0` to `can5`; the kernel reports the bit-timing limits of each controller. |
| RS-485 (J12) | Eight ports enumerate as serial devices `ttyS0`, `ttyS1` and `ttyS3` to `ttyS8`. |
| GPIO | Four GPIO controllers are present: `gpiochip0` (24 lines), `gpiochip1` (87 lines), `gpiochip2` (73 lines) and `gpiochip3` (6 lines). |
| I2C | Three I2C controllers are present as `i2c-0`, `i2c-1` and `i2c-2`, plus the multiplexer channels `i2c-3` to `i2c-10` and a fourth adapter `i2c-11`. |
| Docker | Docker 26.1.5+dfsg1 and Docker Compose 2.26.1-4 report their versions on the board with `docker --version` and `docker compose version`. |
| Node-RED 5.0.12 in a container | Ran on a Core67-EVM on 2026-12-26: the editor, HTTP flows, flow data kept in the volume after a container rebuild, and the editor login were all checked. See [Partner applications](#core67-application-deployment-partner-applications). |

#### Not verified yet {#core67-application-deployment-works-with--not-verified-yet}

These connectors and functions exist on the hardware but have no verified result on this release:

- Audio output through the headset jack (J7). The codec enumerates as ALSA card 0 (`Core67-EVM`), but audio playback was not part of the V1.0.0 board test.
- LVDS output (J5). The display driver loads with the default software and `LVDS-1` reports `connected`; this only shows that the driver is loaded. No panel was lit, and the LVDS display was not part of the V1.0.0 board test. See [Hardware interfaces](#core67-hardware-development-hardware-interfaces).
- MIPI CSI-2 cameras (JP2 to JP5). The default software does not enable cameras.
- MIPI DSI display (JP1). Not enabled in the default software.
- Second LVDS output (J6). Not enabled in the default software.
- NVMe drive in the M.2 Key M socket. The socket is wired to PCIe Gen3 x1.
- I2C touch panel on the LVDS connectors.
- Bluetooth of the RTL8821CS module. It shares UART0 with the debug console and is not enabled.
- A Wi-Fi connection to an access point; only a scan was tested.
- A microSD card used as added storage; the card socket is used by the OS installer, and card storage is not tested on this release.
- The switch ports other than the one exercised in the release board test; all five switch connections share the `end1` interface.

!!! note "Note"

    The Mini PCIe socket carries USB 2.0 and SIM signals only. PCI Express cards do not work in it. Suspend is not supported.


## Application development {#core67-application-development}

This section covers developing your own applications for Core67: using the peripheral interfaces from Linux, what the camera and display connectors support, and building and debugging code on the board or on your computer.

- [GPIO & peripherals](#core67-application-development-gpio-and-peripherals)
- [Camera & video](#core67-application-development-camera-and-video)
- [Build applications](#core67-application-development-build-applications)

### GPIO & peripherals {#core67-application-development-gpio-and-peripherals}

Applications talk to the outside world through the standard Linux interfaces: serial ports, CAN, GPIO, I2C and SPI. This page gives the device node of each interface and a short example for each one.

#### Find device names {#core67-application-development-gpio-and-peripherals--find-device-names}

Device node names refer to the Core67-EVM carrier. Connector positions are in [Hardware interfaces](#core67-hardware-development-hardware-interfaces).

| Function | Device node | Connector on Core67-EVM |
| --- | --- | --- |
| Debug console | `ttyS2`, 115200 8N1 | J4 |
| RS-485, eight ports | `ttyS0`, `ttyS1`, `ttyS3` to `ttyS8` | J12 |
| CAN FD, six ports | `can0` to `can5` | J13 |
| GPIO | `gpiochip0` to `gpiochip3`; `gpiochip3` is a 6-line I2C GPIO controller | Module connectors J2, J3 |
| I2C | `i2c-0`, `i2c-1`, `i2c-2`, multiplexer channels `i2c-3` to `i2c-10` | Touch and camera I2C on the LVDS and camera connectors |
| Audio | ALSA card `Core67EVM` | J7 headset jack |
| Display | `card0-LVDS-1` | J5 |
| RTC | `rtc0` (JSM8563T), `rtc1` (SoC) | On board |

#### GPIO {#core67-application-development-gpio-and-peripherals--gpio}

Use the `libgpiod` tools. List the GPIO controllers:

**On the board**

```bash
gpiodetect
```

**Output**

```text
gpiochip0 [4201000.gpio] (24 lines)
gpiochip1 [600000.gpio] (87 lines)
gpiochip2 [601000.gpio] (73 lines)
gpiochip3 [1-0048] (6 lines)
```

Read the user button (SW2, marked RECOVERY) as an example. The button pulls the line low, so the command returns `0` while you press it and `1` when you release it:

**On the board**

```bash
gpioget gpiochip1 32
```

`gpioinfo` and `gpioset` from the same package set and drive lines. The Python binding is installed as `python3-libgpiod`.

#### UART and RS-485 {#core67-application-development-gpio-and-peripherals--uart-and-rs-485}

The debug console on connector J4 is the system console; its settings and wiring are in [Hardware interfaces](#core67-hardware-development-hardware-interfaces).

The eight RS-485 ports on J12 are half duplex and not isolated. Pinout, wiring and the fixed termination and bias on the board are in [Hardware interfaces](#core67-hardware-development-hardware-interfaces).

| RS-485 port on J12 | Linux device | Direction control |
| --- | --- | --- |
| P1 | `ttyS3` | Active-low RTS |
| P2 | `ttyS4` | Active-low RTS |
| P3 | `ttyS5` | Automatic |
| P4 | `ttyS6` | Active-low RTS |
| P5 | `ttyS7` | Active-low RTS |
| P6 | `ttyS8` | Automatic |
| P7 | `ttyS1` | Active-low RTS |
| P8 | `ttyS0` | Active-low RTS |

`ttyS5` and `ttyS8` switch the driver direction automatically. For the other ports, your application drives RTS low to transmit and high to listen. Python users can use the installed `python3-serial` package.

The shortest check uses the two automatic ports. Wire a loopback on J12: connect port P3 line A (pin 7) to port P6 line A (pin 12), and line B (pin 9) to line B (pin 14). Set both ports, send on one and receive on the other:

**On the board**

```bash
tx=/dev/$(ls /dev | grep -x ttyS5)
rx=/dev/$(ls /dev | grep -x ttyS8)
stty -F "$tx" 115200 raw -echo
stty -F "$rx" 115200 raw -echo
cat "$rx"
```

Send from a second terminal:

**On the board**

```bash
echo hello > /dev/$(ls /dev | grep -x ttyS5)
```

The text appears in the terminal that runs `cat`. This confirms that the loopback and the automatic direction control work.

#### CAN {#core67-application-development-gpio-and-peripherals--can}

Six CAN FD ports appear as network interfaces. All ports are down until you configure one:

**On the board**

```bash
ip -details link show type can
```

`can0` to `can3` are the on-chip controllers. `can4` and `can5` are SPI controllers (`mcp251xfd`).

Bring up a port and receive frames with the installed `can-utils`. `candump` prints one line per received frame and waits until a device on the bus sends:

**On the board**

```bash
sudo ip link set can2 up type can bitrate 500000
candump can2
```

The bitrate must match the rest of the bus. Each port on J13 has a fixed 120 Ω termination that cannot be switched off, so put the board at an end of the bus.

| CAN port on J13 | Linux device |
| --- | --- |
| P1 | `can2` |
| P2 | `can3` |
| P3 | `can5` |
| P4 | `can0` |
| P5 | `can1` |
| P6 | `can4` |

The `python3-can` package is installed for CAN access from Python.

#### I2C and SPI {#core67-application-development-gpio-and-peripherals--i2c-and-spi}

List the I2C buses with `i2cdetect -l`. On the test board, `i2c-0` to `i2c-2` are the I2C controllers, `i2c-3` to `i2c-10` are the eight channels of an I2C multiplexer behind `i2c-2`, and the listing also shows `i2c-11` as an additional `OMAP I2C adapter`. The full listing is in [Hardware interfaces](#core67-hardware-development-hardware-interfaces).

The RTC (JSM8563T) sits at address `0x51` on the MCU I2C bus. Probe a bus for devices with `i2cdetect -y <bus>`.

SPI0 carries the on-board SPI NOR flash. User SPI devices appear under `/dev` as `spidevB.C`; the `spi-tools` package helps you inspect and configure them.

#### PWM {#core67-application-development-gpio-and-peripherals--pwm}

The backlight brightness signal of the LVDS display on J5 is a PWM output (GPIO1_30, J5 pin 6). The default software drives it for the 1024 x 600 panel on J5. The pin position is in the [LVDS pin table](#core67-hardware-development-hardware-interfaces).

#### Troubleshooting {#core67-application-development-gpio-and-peripherals--troubleshooting}

| What you see | What to do |
| --- | --- |
| `ip link set can2 up` fails with a permission error | Changing network settings needs `sudo`. Run the command with `sudo`. |
| `candump` prints nothing | Check the A/B wiring and the ground between the boards. Make sure the bitrate matches the sender. |
| `gpioget` reports that a line is busy | Another process holds the line, for example a `gpioset` run or the driver of an on-board device. Stop that process first. |
| Nothing arrives on an RS-485 port with active-low RTS | These ports need your application to drive RTS low for transmit. Use `ttyS5` or `ttyS8` to test without direction control. |

#### Permissions {#core67-application-development-gpio-and-peripherals--permissions}

The first user can read logs and use serial ports, GPIO, I2C and SPI devices directly, without `sudo`. Changing network settings, such as bringing a CAN interface up, needs `sudo`. The first user is not added to the `docker` group.

#### Related pages {#core67-application-development-gpio-and-peripherals--related-pages}

- [Hardware interfaces](#core67-hardware-development-hardware-interfaces): connector positions and the complete pin tables.
- [Containers](#core67-application-deployment-containers): passing these devices into a container.

### Camera & video {#core67-application-development-camera-and-video}

The Core67-EVM has connectors for cameras and three display outputs. This page describes what the default software supports and what it does not.

#### Camera connectors {#core67-application-development-camera-and-video--camera-connectors}

The evaluation board has four MIPI CSI-2 camera connectors, JP2 to JP5. Each is a 22-pin FPC connector with 0.5 mm pitch. The module supports four MIPI CSI-2 interfaces with up to 4 lanes and up to 2.5 Gbit/s per lane.

#### Camera support status {#core67-application-development-camera-and-video--camera-support-status}

The default software does not enable the cameras. There is no camera driver and no verified capture or recording result on this release, so there are no steps on this page for connecting, checking or capturing from a camera yet. The image also ships without camera or video software: it contains no V4L2 utilities, GStreamer or FFmpeg.

!!! note "Note"

    If your project needs a camera, contact us with the sensor you plan to use so we can confirm support status.


#### Display {#core67-application-development-camera-and-video--display}

The default software drives a 1024 x 600 LVDS panel on the J5 connector, and the panel reports as connected. Check it on the board:

**On the board**

```bash
grep -Hs . /sys/class/drm/*/status
```

**Output**

```text
/sys/class/drm/card0-LVDS-1/status:connected
```

The second LVDS output (J6) and the MIPI DSI connector (JP1) are not enabled in the default software. Display configuration is covered in [Display & audio](#core67-core-os-display-and-audio).

#### Hardware encoding and decoding {#core67-application-development-camera-and-video--hardware-encoding-and-decoding}

The AM6734 processor has no GPU and no hardware video codec, so this product does not provide hardware video encoding or decoding. Applications that need to process video do it on the four Cortex-A53 cores.

#### Related pages {#core67-application-development-camera-and-video--related-pages}

- [Hardware interfaces](#core67-hardware-development-hardware-interfaces): camera and display connector positions and pin highlights.
- [Display & audio](#core67-core-os-display-and-audio): display configuration on the board.

### Build applications {#core67-application-development-build-applications}

Build Python applications directly on the board. Build C and C++ applications on your computer with the cross-compiler and copy them over.

#### Build on the board {#core67-application-development-build-applications--build-on-the-board}

Python 3.13.5 is installed with `pip` and `venv`. Create a virtual environment for your project:

**On the board**

```bash
python3 -m venv ~/myapp-venv
source ~/myapp-venv/bin/activate
pip install -- "${PACKAGE:?Set PACKAGE first}"
```

Set `PACKAGE` to the name of the package you need before you run the block. The command stops with an error if `PACKAGE` is empty, and the `--` ends pip's option list, so nothing after it is treated as an option.

Your home directory is on the writable layer, so the environment survives a reboot. The system Python also has the `python3-can`, `python3-libgpiod` and `python3-serial` modules, so you can use CAN, GPIO and serial ports from Python without extra packages.

The image does not include a C compiler, so compile C and C++ code on your computer. `gdbserver`, `strace` and common shell tools are on the board.

#### Cross-compile {#core67-application-development-build-applications--cross-compile}

Use the Arm GNU Toolchain 13.3.Rel1 (AArch64) that the Core67 SDK installs on Ubuntu 24.04 LTS (x86_64). Get the SDK as described in [Get the SDK](#core67-low-level-development-get-the-sdk), then install the toolchain from the repository root:

```bash
gcc=$(bash scripts/setup-toolchain.sh "$PWD/out/compiler")
export CROSS_COMPILE="${gcc%gcc}"
"${CROSS_COMPILE}gcc" -dumpmachine
```

**Output**

```text
aarch64-none-linux-gnu
```

The compiler lands in `out/compiler/arm-gnu-toolchain-13.3.rel1-x86_64-aarch64-none-linux-gnu`. In a new terminal, point `CROSS_COMPILE` at it again:

```bash
export CROSS_COMPILE="$PWD/out/compiler/arm-gnu-toolchain-13.3.rel1-x86_64-aarch64-none-linux-gnu/bin/aarch64-none-linux-gnu-"
```

Compile with the prefix, for example:

```bash
${CROSS_COMPILE}gcc -o myapp myapp.c
```

#### Copy to the board {#core67-application-development-build-applications--copy-to-the-board}

Copy files with `rsync` or `scp` over SSH. SSH works after you have set your own password in [First boot](#core67-getting-started-first-boot). Replace `BOARD_IP` with the address of the board. Run this on the board to find it:

**On the board**

```bash
ip -br address
```

Then copy from your computer:

```bash
rsync -av myapp debian@BOARD_IP:~/myapp
```

`rsync` lists the files it has transferred, which confirms the copy worked. For a direct cable from your computer without a router, use the second Ethernet port (J9 or J10). It has the fixed address `192.168.4.100`; give your computer an unused address in the same subnet and copy to `debian@192.168.4.100`.

#### Debug remotely {#core67-application-development-build-applications--debug-remotely}

Start `gdbserver` on the board:

**On the board**

```bash
gdbserver :1234 myapp
```

Connect from the GDB on your computer to the board address, port 1234:

```bash
target remote BOARD_IP:1234
```

#### Run as a service {#core67-application-development-build-applications--run-as-a-service}

systemd manages services. Copy your program to the board, then create a unit file for it in the systemd unit directory:

```text
[Unit]
Description=My application

[Service]
ExecStart=/path/to/your-program
Restart=on-failure

[Install]
WantedBy=multi-user.target
```

Save the file as `myapp.service` and enable and start the service:

**On the board**

```bash
sudo systemctl enable --now myapp.service
```

`ExecStart` is the command to run, and `Restart=on-failure` makes systemd restart the program when it exits. Check that the service is running:

**On the board**

```bash
systemctl status myapp.service --no-pager
```

`systemctl --failed --no-pager` lists any unit that failed at boot.

The root file system is read-only; the writable layer is backed by the `userdata` partition, so the files you add stay across reboots. Keep your own files there and do not overwrite system files; see [Storage & boot](#core67-system-configuration-storage-and-boot).

#### Related pages {#core67-application-development-build-applications--related-pages}

- [Containers](#core67-application-deployment-containers): run your application as a container instead of a service. The first user is not in the `docker` group, so container commands need `sudo`.
- [GPIO & peripherals](#core67-application-development-gpio-and-peripherals): device names your application uses.
- [Get the SDK](#core67-low-level-development-get-the-sdk): clone the SDK repository and install the cross-compiler.

## Real-time cores {#core67-real-time-cores}

Core67 has three Arm Cortex-R5F real-time cores next to the four Cortex-A53 cores that run Linux. Two of the R5F cores are free for your own firmware. Linux loads the firmware through remoteproc, and your firmware talks to Linux over RPMsg.

This section shows how to build R5F firmware with the TI MCU+ SDK for J722S, load it on a core, read its log, and exchange messages with a Linux program.

!!! note "Note"

    To follow the steps you need a computer to build the firmware, and access to the board over SSH or the serial console with sudo rights. No JTAG probe is needed.



- [Overview](#core67-real-time-cores-overview)
- [SDK setup](#core67-real-time-cores-sdk-setup)
- [Build and run firmware](#core67-real-time-cores-build-and-run)
- [Linux communication (RPMsg)](#core67-real-time-cores-rpmsg)

### Overview {#core67-real-time-cores-overview}

The AM6734 combines four Cortex-A53 cores running Linux with three Cortex-R5F cores at 800 MHz. Two of the R5F cores are reserved for your firmware. Linux loads the firmware with remoteproc, and your firmware exchanges messages with Linux over RPMsg.

#### Which cores you can use {#core67-real-time-cores-overview--which-cores-you-can-use}

| Core | Linux node | Firmware file at boot | Free for your firmware |
| --- | --- | --- | --- |
| MCU R5F | `79000000.r5f` | `j722s-mcu-r5f0_0-fw` | Yes |
| MAIN R5F | `78400000.r5f` | `j722s-main-r5f0_0-fw` | Yes |
| Device manager R5F | `78000000.r5f` | Started by the boot firmware | No |

The device manager core runs the TI device manager, which handles resource and power management for the SoC. The boot firmware starts it before Linux, and Linux attaches to it in IPC-only mode. You cannot load firmware on it from Linux, and stopping it stops the SoC services it provides. Leave that core alone.

The `remoteprocN` numbers follow probe order and can differ between boards. Select a core by its name, not by its number; [Build and run firmware](#core67-real-time-cores-build-and-run--find-the-core) shows the numbering observed on a Core67-EVM.

The image ships without firmware for the two application cores. A core stays `offline` if its default file is missing at boot.

#### Memory reserved for the cores {#core67-real-time-cores-overview--memory-reserved-for-the-cores}

The device tree reserves DDR ranges for each core. Linux keeps the first MiB of each application R5F area, at `0xa1000000` and `0xa2000000`, for DMA:

| Range | Use |
| --- | --- |
| `0xa0000000`–`0xa00fffff` (reserved node `memory@a0000000`) | 1 MiB DMA pool of the device manager core. Do not use. |
| `0xa0100000`–`0xa0ffffff` | Reserved for the device manager core. Its ELF places the stacks at `0xa0ffac00`–`0xa0ffffff`. Do not use. |
| `0xa1000000`–`0xa10fffff` | 1 MiB DMA area of the MCU R5F. Keep load segments out. |
| `0xa1100000`–`0xa13effff` and `0xa1400000`–`0xa1ffffff` | MCU R5F firmware load segments |
| `0xa13f0000`–`0xa13fffff` | 64 KiB guard area. Leave untouched. |
| `0xa2000000`–`0xa20fffff` | 1 MiB DMA area of the MAIN R5F. Keep load segments out. |
| `0xa2100000`–`0xa2ffffff` | MAIN R5F firmware load segments |
| `0xa5000000`–`0xa6bfffff` | 28 MiB shared by the MCU and MAIN R5F |

!!! warning "Warning"

    Check each DDR load segment against this table, including its end address. Runtime writes outside the allocated ranges can corrupt other firmware or Linux.


The boot log confirms the reservations on a running board. The complete log, from power-on to the login prompt, is in [Storage & boot](#core67-system-configuration-storage-and-boot--full-boot-log); the line for the guard area is:

**Output**

```text
[    0.000000] OF: reserved mem: 0x00000000a13f0000..0x00000000a13fffff (64 KiB) nomap non-reusable memory@a13f0000
```

#### Build and load your firmware {#core67-real-time-cores-overview--build-and-load-your-firmware}

Build your firmware with the TI MCU+ SDK for J722S and link its load segments to the ranges above. See [SDK setup](#core67-real-time-cores-sdk-setup).

To load and start the firmware from Linux, see [Build and run firmware](#core67-real-time-cores-build-and-run).

To exchange messages between your firmware and Linux, see [Linux communication (RPMsg)](#core67-real-time-cores-rpmsg).

#### Points to keep in mind {#core67-real-time-cores-overview--points-to-keep-in-mind}

- Core67 has no C75 cores.
- Linux uses MCU_UART0 as `ttyS1` (RS-485 port P7). Disable logging on that UART in firmware or examples to avoid concurrent access.

Next: [SDK setup](#core67-real-time-cores-sdk-setup).

### SDK setup {#core67-real-time-cores-sdk-setup}

R5F firmware is built on your computer with the TI MCU+ SDK for J722S. The board only runs the finished firmware file; see [Build and run firmware](#core67-real-time-cores-build-and-run).

#### The two SDKs {#core67-real-time-cores-sdk-setup--the-two-sdks}

| SDK | What it does for you |
| --- | --- |
| Core67 SDK V1.0.0 ([github.com/inhandnet/Core67](https://github.com/inhandnet/Core67)) | Builds the boot firmware, the Linux kernel and the system images of the board. It does not build your R5F application. |
| TI MCU+ SDK for J722S | Builds your R5F firmware. It provides the compiler, SysConfig and the IPC examples. |

The Core67 SDK V1.0.0 is based on TI Processor SDK Linux for J722S 11.02.02.05. That SDK provides the Linux and boot sources of the board; it does not build your R5F application firmware.

#### Before you build {#core67-real-time-cores-sdk-setup--before-you-build}

**1.** Install the TI MCU+ SDK for J722S on your host and follow the TI getting-started guide of that SDK to set up its compiler and SysConfig.
**2.** Check your firmware's memory map against the Core67 layout before you build. Link the load segments to the ranges in [Overview](#core67-real-time-cores-overview) and keep them out of the DMA, guard and device manager ranges.
**3.** If you start from a TI IPC echo example, remove logging on MCU_UART0 first. Linux uses that UART as `ttyS1` (RS-485 port P7).

!!! warning "Warning"

    Runtime writes outside the reserved ranges of your core can corrupt other firmware or Linux, even if the firmware loads. Check each load segment, including its end address.


!!! note "Note"

    The Core67 SDK README documents the firmware file names and the DDR ranges for each core in "Run Firmware on a Real-Time Core" (Section 10.1). Check your linker settings against that section before you build.


#### What you build {#core67-real-time-cores-sdk-setup--what-you-build}

The result is a firmware ELF for the R5F, for example `my-firmware.xer5f`. You copy that file to the board and load it through remoteproc as described in [Build and run firmware](#core67-real-time-cores-build-and-run). On the board, a state of `running` and text in the trace log confirm that your firmware started.

The image ships without firmware for the two application cores, so the first load is done by hand. To start your firmware at every boot, save it in `/lib/firmware` under the file name that Linux expects for that core, listed in [Overview](#core67-real-time-cores-overview--which-cores-you-can-use).

Next: [Build and run firmware](#core67-real-time-cores-build-and-run).

### Build and run firmware {#core67-real-time-cores-build-and-run}

Load firmware on a Cortex-R5F core from Linux, start and stop it, read its log, and set it to start at every boot. No JTAG probe is needed. You build the firmware on your computer with the TI MCU+ SDK for J722S, as described in [SDK setup](#core67-real-time-cores-sdk-setup); this page runs it on the board, over SSH or the serial console.

#### Find the core {#core67-real-time-cores-build-and-run--find-the-core}

List the remote processors:

**On the board**

```bash
grep . /sys/class/remoteproc/remoteproc*/name
```

The number after `remoteproc` can differ between boards. Select a core by its name: `79000000.r5f` is the MCU R5F and `78400000.r5f` is the MAIN R5F. `78000000.r5f` is the device manager core; you cannot load firmware on it from Linux.

On a Core67-EVM running V1.0.0, the boot log shows the numbering:

**Output**

```text
[    7.301300] remoteproc remoteproc0: 79000000.r5f is available
[    7.447439] remoteproc remoteproc2: 78400000.r5f is available
```

The shipped image has no firmware for the two application cores, so remoteproc reports both cores as available without loading firmware. The complete log, from power-on to the login prompt, is in [Full boot log](#core67-system-configuration-storage-and-boot--full-boot-log) on Storage & boot.

The examples below use `remoteproc2`; replace it with the number you found.

#### Start the firmware {#core67-real-time-cores-build-and-run--start-the-firmware}

**1.** Copy the firmware to the board and select it for the core:

**On the board**

```bash
sudo cp my-firmware.xer5f /lib/firmware/
echo my-firmware.xer5f | sudo tee /sys/class/remoteproc/remoteproc2/firmware
```

**2.** Start the core:

**On the board**

```bash
echo start | sudo tee /sys/class/remoteproc/remoteproc2/state
```

**3.** Check that the state is `running`, then read the log of the firmware:

**On the board**

```bash
cat /sys/class/remoteproc/remoteproc2/state
sudo cat /sys/kernel/debug/remoteproc/remoteproc2/trace0
```

**4.** To stop the core:

**On the board**

```bash
echo stop | sudo tee /sys/class/remoteproc/remoteproc2/state
```

#### Start at every boot {#core67-real-time-cores-build-and-run--start-at-every-boot}

Linux loads the firmware of each core from `/lib/firmware` under a fixed file name. The file name of each core is listed in [Which cores you can use](#core67-real-time-cores-overview--which-cores-you-can-use).

Save your firmware in `/lib/firmware` under the name of the core, as a file or a symbolic link to it. The image ships without these files, so the cores start `offline` until you add them. At boot, check the file name, the symlink target and that the file is present.

#### Using a TI IPC echo example {#core67-real-time-cores-build-and-run--using-a-ti-ipc-echo-example}

!!! warning "Warning"

    Before running a J722S IPC echo example, check its memory map and synchronize only with running peers. Repeated synchronization requests to inactive peers can fill a mailbox and stall later restarts.


Before you run the example, read [Points to keep in mind](#core67-real-time-cores-overview--points-to-keep-in-mind) on the Overview page. Linux uses MCU_UART0 as `ttyS1` (RS-485 port P7). Disable logging on that UART in the example to avoid concurrent access with Linux.

#### Troubleshooting {#core67-real-time-cores-build-and-run--troubleshooting}

| What you see | What to do |
| --- | --- |
| `can't stop rproc: -16` | Check that the remote firmware acknowledges the stop request. Save its trace and the kernel log before restarting the board. |
| `Direct firmware load for j722s-mcu-r5f0_0-fw failed` (or `main`) | If you need that core, check the firmware file name and path. A default V1.0.0 boot does not print this line: remoteproc skips a missing optional firmware and the core stays `offline`. You can still trigger the message by powering up a core that has no firmware file. |
| The core stays `offline` at boot | Check the firmware file name, the symlink target and that the file is available at boot. |

To exchange messages between your firmware and Linux, see [Linux communication (RPMsg)](#core67-real-time-cores-rpmsg).

### Linux communication (RPMsg) {#core67-real-time-cores-rpmsg}

RPMsg carries messages between your R5F firmware and Linux. Use it when a Linux program needs to send commands to your firmware and receive results back.

#### What is set up on the board {#core67-real-time-cores-rpmsg--what-is-set-up-on-the-board}

The RPMsg parts are built as kernel modules:

| Module | Kernel configuration | Role |
| --- | --- | --- |
| `ti_k3_r5_remoteproc` | `CONFIG_TI_K3_R5_REMOTEPROC=m` | Loads and starts the R5F firmware |
| OMAP mailbox | `CONFIG_OMAP2PLUS_MBOX=m` | Carries the interrupts between Linux and the R5F |
| `rpmsg_ctrl` | `CONFIG_RPMSG_CTRL=m` | Lets a Linux application create endpoints |
| `rpmsg_char` | `CONFIG_RPMSG_CHAR=m` | Gives the application a device for each endpoint |

The firmware side comes from your build with the TI MCU+ SDK for J722S.

#### Load the RPMsg modules {#core67-real-time-cores-rpmsg--load-the-rpmsg-modules}

Load the modules before you run an application that talks to a core:

**On the board**

```bash
sudo modprobe rpmsg_ctrl rpmsg_char
```

Check that the modules are loaded with `lsmod | grep rpmsg`.

#### Test the path end to end {#core67-real-time-cores-rpmsg--test-the-path-end-to-end}

**1.** Build an IPC echo firmware from the TI MCU+ SDK for J722S. Before you run it, follow the notes in [Using a TI IPC echo example](#core67-real-time-cores-build-and-run--using-a-ti-ipc-echo-example): check the memory map and synchronize only with running peers.
**2.** Load and start it on the core you want to use; see [Build and run firmware](#core67-real-time-cores-build-and-run).
**3.** Run the echo test of the MCU+ SDK from Linux and check that each sent message comes back.

When your firmware starts and announces an RPMsg endpoint, the kernel logs a `virtio_rpmsg_bus ... creating channel` line for it. The boot log excerpt in [Find the core](#core67-real-time-cores-build-and-run--find-the-core) shows the two channels that the device manager core announces at boot. The shipped image starts no firmware on the two application cores, so those are the only RPMsg channels until your firmware runs and adds its own.

This page describes the message path and the steps to verify it. It does not include measured round-trip numbers; measure the latency with your own firmware under your intended load.

## Hardware development {#core67-hardware-development}

This section covers designing with the Core67 system on module and the Core67-EVM carrier board: interfaces and pinouts, power supply and temperature, dimensions, schematics and hardware revisions.

Start with [Overview & specifications](#core67-hardware-development-overview) for the module components and the evaluation kit.

- [Overview & specifications](#core67-hardware-development-overview)
- [Hardware interfaces](#core67-hardware-development-hardware-interfaces)
- [Power & thermal](#core67-hardware-development-power-and-thermal)
- [Mechanical](#core67-hardware-development-mechanical)
- [Schematics](#core67-hardware-development-schematics)
- [Hardware revisions](#core67-hardware-development-hardware-revisions)

### Overview & specifications {#core67-hardware-development-overview}

Core67 is a system on module based on the TI AM6734. The module can drive two single-link LVDS displays or one dual-link LVDS display, and one MIPI DSI display. It also adds a five-port Ethernet switch, five CAN FD channels and two real-time cores for your firmware. It suits industrial HMI, multi-display terminals, industrial control and edge computing gateway designs.

![Core67 module, component side](images/core67-som-a6ab.webp)

#### Main components {#core67-hardware-development-overview--main-components}

| Component | Part or value |
|---|---|
| SoC | TI AM6734, 4 x Arm Cortex-A53 up to 1.4 GHz, 3 x Arm Cortex-R5F up to 800 MHz |
| Memory | 1 GB LPDDR4, 32-bit |
| Storage | 8 GB eMMC 5.1, 8-bit |
| Ethernet | 5 x 10/100 Mbps from the on-module switch, 1 x RGMII for a Gigabit PHY on the carrier board |
| Fieldbus | 5 x CAN FD: 4 from the processor, 1 from a controller on the module |
| Module power input | 3.3 V DC, 4 A |
| Board-to-board connectors | 2 x Amphenol BergStak, 0.8 mm pitch, 160 pins each, 320 pins in total |
| Module size | 80 mm x 60 mm |

The AM6734 has real-time cores but no GPU or video codec. Interfaces share pins, so not all listed interfaces are available at once. See the [Core67 pinout document](#core67-resource-download) for pins, levels and shared functions.

#### Evaluation kit {#core67-hardware-development-overview--evaluation-kit}

The Core67-EVK kit contains a Core67 module mounted on the Core67-EVM evaluation board. The EVM brings the module interfaces out to standard connectors, so you can evaluate the module without designing a carrier board first:

| Kit item | What it gives you |
|---|---|
| Core67 module | The system on module described in this documentation |
| Core67-EVM evaluation board | 12 V DC input, 1 x Gigabit and 5 x 10/100 Mbps Ethernet, debug UART, 8 x RS-485, 6 x CAN FD, 2 x LVDS (J5, J6) and 1 x MIPI DSI (JP1) display connectors, 4 x MIPI CSI-2 camera, headset jack, USB 3.0 host, microSD socket, M.2 socket for an NVMe drive, Wi-Fi and a Mini PCIe socket for 4G |

![Core67-EVM evaluation board](images/core67-evm-2821.webp)

In the V1.0.0 default software, only the 1024 x 600 LVDS panel on connector J5 is enabled. The second LVDS connector J6 and the MIPI DSI connector JP1 are not enabled. The display driver reports `LVDS-1` as `connected`, which only shows that the driver is loaded; this release has not been tested with a connected LVDS panel. See [Display & audio](#core67-core-os-display-and-audio) and [Works with Core67](#core67-application-deployment-works-with).

The connector locations, pin tables and check commands for the EVM are in [Hardware interfaces](#core67-hardware-development-hardware-interfaces).

#### Where to go next {#core67-hardware-development-overview--where-to-go-next}

- [Hardware interfaces](#core67-hardware-development-hardware-interfaces): connector locations, pin tables, levels and check commands.
- [Power & thermal](#core67-hardware-development-power-and-thermal): supply requirements and the temperature sensor.
- [Mechanical](#core67-hardware-development-mechanical): dimensions, mounting holes and connectors.
- [Schematics](#core67-hardware-development-schematics): published schematic files and sheet index.
- [Hardware revisions](#core67-hardware-development-hardware-revisions): document versions and how to identify your board and software.
- [Resource download](#core67-resource-download): datasheet, pinout documents and firmware files.

#### Specifications {#core67-hardware-development-overview--specifications}

| Specification | Value |
| --- | --- |
| Processor | TI AM6734, quad-core Arm Cortex-A53 @ 1.4 GHz |
| Memory | 1 GB LPDDR4 |
| Storage | 8 GB eMMC 5.1 |
| Operating system | Debian 13 |
| Interfaces | 5 x CAN FD, 9 x UART, 1 x PCIe Gen3 x1, 1 x USB 3.1 Gen1, 1 x USB 2.0, 2 x LVDS, 1 x MIPI DSI, 4 x MIPI CSI-2 |
| Dimensions | 80 mm x 60 mm |
| Power supply | 3.3 V DC |
| Operating temperature | -25 to 85°C |
| Applications | Industrial HMI, multi-display terminals, industrial control, edge computing gateway |
| Real-time cores | 3 x Arm Cortex-R5F @ 800 MHz, two for user firmware |
| Connector | 2 x 160-pin Amphenol BergStak board-to-board, 0.8 mm pitch |
| Ethernet | 5 x 10/100 Mbps, 1 x RGMII |
| USB | 1 x USB 3.1 Gen1, 1 x USB 2.0 |
| UART | 9 x UART |
| Camera | 4 x MIPI CSI-2, up to 4 lanes each, up to 2.5 Gbit/s per lane |
| LVDS | Dual-link, up to 3840 x 1080 @ 60 Hz |
| MIPI DSI | 4 lanes, up to 3840 x 1080 @ 60 Hz |
| PCIe | 1 x Gen3 x1 |
| SPI | 2 x SPI, two chip selects each |
| I2C | 3 x I2C |
| SD and SDIO | 2 x MMC, SD 3.0 and SDIO 3.0 |
| Memory options | Up to 8 GB LPDDR4 |
| Storage options | Up to 32 GB eMMC |
| Carrier board connector | 2 x Amphenol 61082-161402PLF, 5 mm mated height |
| Pin multiplexing | Interfaces share pins, so not all are available at once |

#### Software {#core67-hardware-development-overview--software}

| Item | Value |
| --- | --- |
| SDK version | V1.0.0 |
| SDK repository | https://github.com/inhandnet/Core67 |
| Linux kernel | 6.12.57, TI Linux with PREEMPT&#95;RT |
| Bootloader | U-Boot 2025.01 |
| Root file system | Debian 13 (arm64), read-only with a writable layer |
| System update | Signed A/B updates with RAUC |
| Container support | Docker |
| Trusted firmware | TF-A 2.13, OP-TEE 4.7 |
| System integrity | Signed boot images and dm-verity |
| Real-time core firmware | Loaded from Linux through remoteproc, messages through RPMsg |
| Image installation | SD card installer for the eMMC |
| Build host | Ubuntu 24.04 LTS (x86&#95;64) |

#### Evaluation board {#core67-hardware-development-overview--evaluation-board}

| Item | Value |
| --- | --- |
| Board | Core67-EVM |
| Kit | Core67-EVK |
| Kit contents | Core67 module and Core67-EVM evaluation board |
| Power input | 12 V DC, DC jack (J1) |
| Ethernet | 1 x 10/100/1000 Mbps RJ45 (J8), 5 x 10/100 Mbps RJ45 (J9, J10) |
| Wireless | Wi-Fi module, Mini PCIe socket for 4G with a Micro SIM socket |
| USB | 1 x USB 3.0 Type-A host (USB1) |
| Serial ports | 1 x debug UART (J4), 8 x RS-485 (J12) |
| CAN | 6 x CAN FD, terminal block (J13) |
| Display | 2 x LVDS, 40-pin FPC (J5, J6), 1 x MIPI DSI, 22-pin FPC (JP1). The default software drives a 1024 x 600 panel on J5 |
| Camera | 4 x MIPI CSI-2, 22-pin FPC (JP2 to JP5) |
| Audio | 3.5 mm headset jack (J7), TLV320AIC3106 codec |
| Storage | microSD card socket, M.2 Key M socket for an NVMe drive |
| RTC | PCF8563-compatible, no battery |
| Buttons | Reset (SW1), user button (SW2) |

### Hardware interfaces {#core67-hardware-development-hardware-interfaces}

This page shows how to connect and check each interface on the Core67-EVM carrier board and the Core67 module. Find the connector in the map, check the signal level, then wire and run the check command.

![Core67-EVM connector locations](images/core67-evm-references-57fe.webp)

!!! warning "Disconnect power before wiring"

    Disconnect power before you connect or move a wire or flat cable. On the module connectors, most signals are 3.3 V. RGMII1, MDIO (J2) and MMC2 (J1) are 1.8 V. Do not drive a 1.8 V pin with 3.3 V and do not apply 5 V to any signal pin.


!!! note "Note"

    The pin tables and commands on this page were checked on a Core67-EVM running a V1.0 firmware image (Linux 6.12.57). The device names come from the boot log of that board. Interfaces that were not part of the V1.0.0 board test are marked below; run the check command to verify them on your board.


#### Connector map {#core67-hardware-development-hardware-interfaces--connector-map}

| Ref. | Interface | Connector |
|---|---|---|
| J8 | Gigabit Ethernet | RJ45, 10/100/1000 Mbps |
| J9 | Ethernet, four ports | 4 x RJ45, 10/100 Mbps, to the switch on the module |
| J10 | Ethernet, one port | RJ45, 10/100 Mbps, to the switch on the module |
| SW1 | Reset button | Resets the module |
| SW2 | User button, marked RECOVERY | The default software reports it as a key |
| JP5 | MIPI CSI-2 camera 3 | 22-pin FPC, 0.5 mm |
| JP3 | MIPI CSI-2 camera 2 | 22-pin FPC, 0.5 mm |
| JP4 | MIPI CSI-2 camera 1 | 22-pin FPC, 0.5 mm |
| JP2 | MIPI CSI-2 camera 0 | 22-pin FPC, 0.5 mm |
| JP1 | MIPI DSI display | 22-pin FPC, 0.5 mm, vertical |
| J4 | Debug UART, the system console | 1 x 3 header, 2.54 mm, 3.3 V signals |
| CON1 | Wi-Fi antenna | SMA |
| J14 | Modem antenna | SMA position |
| U11 | microSD card | Card slot |
| USB1 | USB 3.0 host | USB Type-A |
| J2, J3 | Core67 module connectors | 2 x 160-pin board-to-board, 0.8 mm |
| U50 | NVMe drive | M.2 Key M socket |
| U51 | Cellular modem, USB 2.0 signals only | Mini PCIe socket |
| U52 | SIM card | Micro SIM, push-push |
| D14 | Status and power LEDs | Two stacked LEDs, green and red, controlled by software |
| J13 | CAN, six ports | 2 x 10 terminal block, 3.5 mm |
| J12 | RS-485, eight ports | 2 x 10 terminal block, 3.5 mm |
| J7 | Headset, CTIA | 3.5 mm jack |
| J1 | Power input, 12 V DC | DC jack, centre contact positive |

#### The Core67 module {#core67-hardware-development-hardware-interfaces--the-core67-module}

The module connects to the carrier through J1 and J2, two Amphenol BergStak board-to-board connectors with 160 pins each. J1 of the module mates with J2 of the EVM, J2 with J3. The [Core67 pinout document](#core67-resource-download) lists every pin with its level, alternate functions and boot mode notes.

Design points for a carrier board:

- Module power enters on VCC_3V3_MAIN, J1 odd pins 1 to 15, at 3.3 V. See [Power & thermal](#core67-hardware-development-power-and-thermal).
- VCC_5V (J1.17) feeds the on-module regulator for the SD card interface. Connect 5 V only if your carrier board uses the MMC1 interface.
- VDD_SD_DV (J1.19) is an output for the MMC1 pull-ups. It changes between 3.3 V and 1.8 V. Do not feed power into it and do not supply the card from it.
- EN_3V3_VIO (J1.23) is a module output that enables the 3.3 V supply of the carrier board.
- I2C0, I2C1 and MCU_I2C0 have 2.2 kΩ pull-ups to 3.3 V on the module. Take this into account before adding pull-ups on the carrier board.
- USB, PCIe, LVDS, MIPI, Ethernet and reference clock pins are differential pairs. Do not use them as general-purpose I/O.
- USB0_VBUS (J1.155) and USB1_VBUS (J1.156) must not receive 5 V VBUS directly. Use a resistor divider, as in the Core67-EVM schematic.
- NC pins J1.25 to J1.28, J2.156 and J2.158: leave open.
- Boot mode pins J1.37 and J1.39 are GPIO0_29 and GPIO0_30. The SoC reads them as BOOTMODE14 and BOOTMODE15 at reset. 10 kΩ resistors on the module pull them low. Circuits on the carrier board must not change their level at reset.

#### Debug console {#core67-hardware-development-hardware-interfaces--debug-console}

J4 is the system console. It is a 1 x 3 header with 3.3 V signals. The console is `ttyS2` at 115200 baud, 8 data bits, no parity, 1 stop bit. Use a 3.3 V USB-UART adapter, not an RS-232 adapter.

| J4 pin | Board mark | Signal | Level |
|---|---|---|---|
| 1 | RX | DBG_UART0_RX_3V3 | 3.3 V |
| 2 | TX | DBG_UART0_TX_3V3 | 3.3 V |
| 3 | GND | GND | — |

Pin 1 is board receive: connect it to the TX pin of the adapter. Pin 2 is board transmit: connect it to the RX pin of the adapter. The wiring diagram, the terminal steps and a first-login example are in [First boot](#core67-getting-started-first-boot).

#### Ethernet {#core67-hardware-development-hardware-interfaces--ethernet}

J8 is a 10/100/1000 Mbps RJ45 port driven by the RGMII interface and a Gigabit PHY on the board. J9 and J10 are five 10/100 Mbps RJ45 ports connected to the Ethernet switch on the module.

On V1.0.0, the boot log brings the gigabit port up as `end0` at 1Gbps through the TI DP83867 PHY, and the switch port as `end1` at 100Mbps in fixed-link mode. Gigabit Ethernet and one 10/100 Mbps switch port passed the V1.0.0 board test; the other switch ports were not tested.

List the interfaces and their addresses on your board:

**On the board**

```bash
ip -br address
```

On the test board, with a cellular modem connected:

**Output**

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

To connect over SSH, replace BOARD_IP with the address that the command shows for `end0`; see [Remote access](#core67-core-os-remote-access). The network setup steps are in [Network](#core67-core-os-network).

#### RS-485 {#core67-hardware-development-hardware-interfaces--rs-485}

J12 is a 2 x 10 terminal block with eight RS-485 ports. Each port has a 120 Ω termination and 750 Ω bias resistors on the board. They cannot be switched off, so put the board at an end of the bus. The ports are not isolated. Odd pins are in the outer row at the board edge, even pins in the inner row.

All eight ports are half duplex. The direction control differs by port:

- `ttyS5` (port 3) and `ttyS8` (port 6) switch the transmit direction automatically.
- The other six ports (`ttyS0`, `ttyS1`, `ttyS3`, `ttyS4`, `ttyS6`, `ttyS7`) need your application to drive RTS low to transmit and high to listen.

The direction control table in [GPIO & peripherals](#core67-application-development-gpio-and-peripherals--uart-and-rs-485) lists the control for each port.

| Pin | Signal | Port | Linux device |
|---|---|---|---|
| 1 / 3 | P1_RS485_A / P1_RS485_B | Port 1, lines A and B | ttyS3 (UART1) |
| 2 / 4 | P2_RS485_A / P2_RS485_B | Port 2, lines A and B | ttyS4 (UART2) |
| 5 / 6 | GND | Ground | — |
| 7 / 9 | P3_RS485_A / P3_RS485_B | Port 3, lines A and B | ttyS5 (UART3) |
| 8 / 10 | P4_RS485_A / P4_RS485_B | Port 4, lines A and B | ttyS6 (UART4) |
| 11 / 13 | P5_RS485_A / P5_RS485_B | Port 5, lines A and B | ttyS7 (UART5) |
| 12 / 14 | P6_RS485_A / P6_RS485_B | Port 6, lines A and B | ttyS8 (UART6) |
| 15 / 16 | GND | Ground | — |
| 17 / 19 | P7_RS485_A / P7_RS485_B | Port 7, lines A and B | ttyS1 (MCU_UART0) |
| 18 / 20 | P8_RS485_A / P8_RS485_B | Port 8, lines A and B | ttyS0 (WKUP_UART0) |

To connect port 1: wire pin 1 to the A (+) terminal of the device, pin 3 to the B (−) terminal and pin 5 to the device ground. The other ports follow the same A/B/Ground pattern.

![RS-485 wiring: J12 pin 1 P1_RS485_A to device A, pin 3 P1_RS485_B to device B, pin 5 GND to device ground](images/rs485-wiring-on-j12-1e49.webp)

RS-485 passed the V1.0.0 board test.

List the serial devices on the system:

**On the board**

```bash
ls /dev | grep -E '^tty[A-Z]'
```

The system creates serial devices `ttyS0` to `ttyS11`. `ttyS2` is the debug console, the RS-485 ports use `ttyS0`, `ttyS1` and `ttyS3` to `ttyS8`, and `ttyS9` to `ttyS11` are not wired to a connector. A cellular modem in U51 adds `ttyUSB` devices:

**Output**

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

J13 is a 2 x 10 terminal block with six CAN FD ports. Each port has a 120 Ω termination on the board. It cannot be switched off, so put the board at an end of the bus. The ports are not isolated; pins 5 and 6 are ground.

| Pin | Signal | Port | Linux device |
|---|---|---|---|
| 1 / 3 | P1_CAN_H / P1_CAN_L | Port 1, CAN high and low | can2 (MCAN0) |
| 2 / 4 | P2_CAN_H / P2_CAN_L | Port 2, CAN high and low | can3 (MCAN1) |
| 5 / 6 | GND | Ground | — |
| 7 / 9 | P3_CAN_H / P3_CAN_L | Port 3, CAN high and low | can5 (module controller) |
| 8 / 10 | P4_CAN_H / P4_CAN_L | Port 4, CAN high and low | can0 (MCU_MCAN0) |
| 11 / 13 | P5_CAN_H / P5_CAN_L | Port 5, CAN high and low | can1 (MCU_MCAN1) |
| 12 / 14 | P6_CAN_H / P6_CAN_L | Port 6, CAN high and low | can4 (EVM controller) |
| 17 to 20 | NC | Not connected | — |

![CAN wiring: J13 pin 1 to device CAN H, pin 3 to CAN L, pin 5 to GND](images/can-wiring-on-j13-37e7.webp)

In the V1.0.0 boot log, the four on-chip `m_can` controllers register as `can0` to `can3`, and the two MCP2518FD controllers on SPI register as `can4` and `can5`. CAN and CAN FD passed the V1.0.0 board test. All ports are down until you configure one with `ip link set`.

List the CAN controllers on your board:

**On the board**

```bash
ip -details link show type can
```

**Output**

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

CAN configuration steps are in [GPIO & peripherals](#core67-application-development-gpio-and-peripherals).

#### USB host {#core67-hardware-development-hardware-interfaces--usb-host}

USB1 is a USB 3.0 Type-A host connector. It carries the USB 3.1 Gen1 interface of the module. USB 3.0 storage passed the V1.0.0 board test.

#### Wi-Fi {#core67-hardware-development-hardware-interfaces--wi-fi}

The Wi-Fi module on the EVM connects through SDIO and appears as `wlan0`. The antenna connector is CON1, an SMA connector. A Wi-Fi scan passed the V1.0.0 board test; a Wi-Fi connection was not part of it. The network setup steps are in [Network](#core67-core-os-network).

#### Storage {#core67-hardware-development-hardware-interfaces--storage}

U11 is the microSD card socket. Use it to install the system or to add storage. Starting the board with an accepted installer card erases the eMMC user area without a prompt; the installation steps and the warnings are in [Install the OS](#core67-getting-started-install-os). The eMMC appears as `mmcblk0`. SD card storage was not part of the V1.0.0 board test.

U50 is an M.2 Key M socket for an NVMe drive on PCIe Gen3 x1. NVMe drives were not part of the V1.0.0 board test; check an installed drive with `lsblk` before you rely on it. The partition layout is in [Storage & boot](#core67-system-configuration-storage-and-boot).

U51 is a Mini PCIe socket for a USB cellular modem. It carries USB 2.0 and SIM signals only; PCI Express lanes are not connected. The SIM card goes into U52, a push-push Micro SIM socket. An LTE modem in this socket passed the V1.0.0 board test.

#### Display {#core67-hardware-development-hardware-interfaces--display}

J5 is a 40-pin FPC connector for LVDS display 1 with I2C touch, on the bottom side of the board. The default software drives a 1024 x 600 panel on J5. Pin highlights:

| J5 pin | Signal | Level | Description |
|---|---|---|---|
| 1 to 3 | VCC5V_LCD | 5 V | Panel supply |
| 5 | CH1_LVDS_BL_EN | 3.3 V, gpiochip0 / 11 | Backlight enable, active high |
| 6 | CH1_LVDS_BL_PWM | 3.3 V, PWM | Backlight brightness |
| 11 | CH1_LVDS_RST_N | 3.3 V, gpiochip1 / 42 | Touch reset, active low |
| 12 | CH1_LVDS_INT_N | 3.3 V, gpiochip1 / 41 | Touch interrupt, active low |
| 20 to 33 | CH1_LVDS_A3 to A0, clock | LVDS | Data pairs and clock |
| 34 / 35 | I2C1_LVDS1_SDA / SCL | 3.3 V | Touch I2C, channel 1 of the I2C multiplexer at 0x70 |
| 37 to 39 | VCC3V3_LCD | 3.3 V | Panel supply |

!!! warning "Check the panel cable before you connect it"

    Pins 1 to 3 of J5 carry 5 V. Check the pin order of your panel cable before you connect it.


J6 is a 40-pin FPC connector for LVDS display 2. JP1 is a 22-pin FPC connector for a MIPI DSI display; its power enable is gpiochip1 / 37, its reset is gpiochip1 / 40, and its touch I2C is channel 0 of the multiplexer at 0x70.

MIPI DSI and LVDS channel 2 are not enabled by the default software. LVDS display, touch panel and MIPI DSI were not part of the V1.0.0 board test. The full pin tables for J5, J6 and JP1 are in the [EVM pinout document](#core67-resource-download).

Check the display status:

**On the board**

```bash
grep -Hs . /sys/class/drm/*/status
```

With the LVDS panel on J5 connected, the test board reports:

**Output**

```text
/sys/class/drm/card0-LVDS-1/status:connected
```

Display configuration steps are in [Display & audio](#core67-core-os-display-and-audio).

#### Cameras {#core67-hardware-development-hardware-interfaces--cameras}

JP2 to JP5 are 22-pin FPC connectors, 0.5 mm pitch, for MIPI CSI-2 cameras 0 to 3. On JP2 and JP4, the camera power-down signals are gpiochip1 / 33 and gpiochip1 / 34; on JP3 and JP5 they are gpiochip1 / 35 and gpiochip1 / 36. The MCLK pins are test points only; no clock is supplied. The camera I2C buses are channels of the I2C multiplexer at 0x70: JP2 uses channel 3, JP4 channel 4, JP3 channel 5 and JP5 channel 6.

The cameras are not enabled by the default software and were not part of the V1.0.0 board test. Camera setup is in [Camera & video](#core67-application-development-camera-and-video).

#### Audio {#core67-hardware-development-hardware-interfaces--audio}

J7 is a 3.5 mm headset jack with CTIA ordering (L, R, GND, MIC). It runs through a TLV320AIC3106 codec. Audio was not part of the V1.0.0 board test.

Check the sound card:

**On the board**

```bash
cat /proc/asound/cards
```

**Output**

```text
 0 [Core67EVM      ]: simple-card - Core67-EVM
                      Core67-EVM
```

#### I2C buses {#core67-hardware-development-hardware-interfaces--i2c-buses}

**On the board**

```bash
i2cdetect -l
```

The system creates I2C buses `i2c-0`, `i2c-1`, `i2c-2` and `i2c-11`, plus eight multiplexed buses `i2c-3` to `i2c-10` behind a PCA9548 switch at address 0x70 on `i2c-2`. The touch and camera connectors hang off these channels. On the test board:

**Output**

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

Confirm the bus numbers on your system instead of assuming them.

#### GPIO {#core67-hardware-development-hardware-interfaces--gpio}

List the GPIO controllers and their line counts:

**On the board**

```bash
gpiodetect
```

For controlling GPIO lines from software, see [GPIO & peripherals](#core67-application-development-gpio-and-peripherals).

### Power & thermal {#core67-hardware-development-power-and-thermal}

This page gives the supply requirements of the Core67 module and the Core67-EVM carrier board, and shows how to read the board temperature.

#### Power supply {#core67-hardware-development-power-and-thermal--power-supply}

##### Core67 module {#core67-hardware-development-power-and-thermal--core67-module}

| Item | Value |
|---|---|
| Main supply | 3.3 V DC, 4 A |
| Input pins | VCC_3V3_MAIN, J1 odd pins 1 to 15 |
| 5 V input | VCC_5V (J1.17), only if the carrier board uses the MMC1 SD card interface |
| SD card I/O supply output | VDD_SD_DV (J1.19), changes between 3.3 V and 1.8 V |
| Signal levels | 3.3 V for most signals; 1.8 V for RGMII, MDIO and SDIO |

The module power enters through the board-to-board connectors. A carrier board must supply a regulated 3.3 V to VCC_3V3_MAIN and must not apply 5 V to any signal pin. VDD_SD_DV is an output for the MMC1 pull-ups: do not feed power into it and do not supply the card from it. See [Hardware interfaces](#core67-hardware-development-hardware-interfaces) for the full design points.

##### Core67-EVM evaluation board {#core67-hardware-development-power-and-thermal--core67-evm-evaluation-board}

| Item | Value |
|---|---|
| Input voltage | 12 V DC |
| Input connector | DC jack J1, centre contact positive |
| Current per the schematic | 12 V, 1.5 A |

J1 pins 1 and 2 are ground, pin 3 is VIN+ at 12 V. Use a 12 V DC supply.

#### Power-up notes {#core67-hardware-development-power-and-thermal--power-up-notes}

**1.** Remove any installer card before you turn on the power. Starting the board with an accepted installer card erases the eMMC user area without a prompt; see [Install the OS](#core67-getting-started-install-os).
**2.** Connect the 12 V supply to J1. Boot messages appear on the debug console on J4.
**3.** SW1 resets the module. SW2 is a user button marked RECOVERY; the default software reports it as a key.

The EVM has a PCF8563-compatible RTC with no battery on the board. The system clock is synchronized over NTP; see [Watchdog & RTC](#core67-system-configuration-watchdog-and-rtc) for the RTC details and the time settings.

#### Read the temperature {#core67-hardware-development-power-and-thermal--read-the-temperature}

The kernel exposes three thermal zones in `/sys/class/thermal`. Read the zone types and their temperatures:

**On the board**

```bash
grep -Hs . /sys/class/thermal/thermal_zone*/type /sys/class/thermal/thermal_zone*/temp
```

On the test board:

**Output**

```text
/sys/class/thermal/thermal_zone0/type:main0-thermal
/sys/class/thermal/thermal_zone1/type:main1-thermal
/sys/class/thermal/thermal_zone2/type:main2-thermal
/sys/class/thermal/thermal_zone0/temp:54781
/sys/class/thermal/thermal_zone1/temp:55650
/sys/class/thermal/thermal_zone2/temp:56517
```

The `temp` values are in millidegrees Celsius. The zones are on-chip sensor readings, not the ambient temperature.

!!! note "Note"

    Power consumption figures and a thermal design guide are not published. Size the carrier supply from the module rating of 3.3 V / 4 A plus your carrier circuits.


### Mechanical {#core67-hardware-development-mechanical}

This page gives the module outline, mounting holes and connector heights for planning a carrier board and enclosure.

A photo of the module is in [Overview & specifications](#core67-hardware-development-overview).

#### Dimensions and mounting {#core67-hardware-development-mechanical--dimensions-and-mounting}

| Item | Value |
|---|---|
| Board outline | 80 mm x 60 mm |
| Board thickness | 1.6 mm |
| Mounting holes | 4 x 2.5 mm diameter, 4.65 mm pads |
| Mounting-hole spacing | 76.94 mm x 51.01 mm, centre to centre |
| Board-to-board connectors | 2 x Amphenol BergStak, 0.8 mm pitch, 2 x 160 pins, 320 pins in total |

!!! warning "Reference dimensions only"

    The datasheet states that all dimensions are approximate, for reference only, and must not be used for production or machining. Dimensions are subject to change without notice. Use the datasheet values for space planning only.


Core67-EVM evaluation board:

| Item | Value |
|---|---|
| Board outline | 150 mm x 158 mm |
| Board thickness | 1.6 mm |
| Mounting holes | 3.5 mm diameter |
| Mounting-hole spacing | 143 mm x 151 mm, centre to centre |

#### Connectors and stacking height {#core67-hardware-development-mechanical--connectors-and-stacking-height}

| Item | Value |
|---|---|
| Module connector | 2 x Amphenol 61083-161402PLF |
| Carrier board connector | 2 x Amphenol 61082-161402PLF |
| Mated height | 5 mm |

J1 of the module mates with J2 of the Core67-EVM, J2 with J3. Allow clearance above and below the module for the 5 mm mated height plus component heights on both boards.

#### Design files {#core67-hardware-development-mechanical--design-files}

See [Resource download](#core67-resource-download):

- Core67 datasheet, with the module dimension drawing. The drawing shows the module outline.
- Core67 mechanical drawing (2D, PDF), with the board thickness, the outline, the mounting-hole diameter and pad diameter, and the mounting-hole spacing.
- Core67-EVM mechanical drawing (2D, PDF), with the carrier board outline, the mounting holes and the board thickness.
- Module DXF, for the exact positions of the connectors and mounting holes. Use it to design a carrier board.
- Core67 pinout documents, for the pin positions and levels on both connectors.

### Schematics {#core67-hardware-development-schematics}

This page lists the published schematic files and shows where to find each circuit in the Core67-EVM schematic.

#### Files {#core67-hardware-development-schematics--files}

| Document | Version | Where to get it |
|---|---|---|
| Core67-EVM schematic | V1.0 | [Resource download](#core67-resource-download) |
| Core67-EVM component placement map | V1.0 | [Resource download](#core67-resource-download) |

A schematic of the Core67 module itself is not published. Use the [Core67 pinout document](#core67-resource-download) for module signals, levels and boot mode pins. For the complete pin multiplexing and electrical limits, the TI AM67x data sheet is the authority.

#### Sheet index {#core67-hardware-development-schematics--sheet-index}

Circuits of the Core67-EVM schematic V1.0 cited by the EVM pinout document. The full sheet list is in the schematic itself.

| Sheet | Circuits |
|---|---|
| 5, 9, 19 | DC power input J1, debug UART J4, buttons SW1 and SW2 |
| 12 | LVDS displays J5 and J6, MIPI DSI display JP1 |
| 15 | MIPI CSI-2 cameras JP2 to JP5 |
| 21 to 25 | RS-485 J12 and CAN J13 |

#### How to use them {#core67-hardware-development-schematics--how-to-use-them}

**1.** Check that the schematic revision matches your board revision. The V1.0 documents apply to Core67-EVM board revision V1.0. See [Hardware revisions](#core67-hardware-development-hardware-revisions).
**2.** Find the connector in the [Hardware interfaces](#core67-hardware-development-hardware-interfaces) connector map, then trace its circuit on the sheet above.
**3.** Use the schematic for circuit design details that the pin tables do not show. For example, the module pinout note on USB VBUS sensing refers to the resistor divider in the USB circuit of the Core67-EVM schematic.
**4.** Do not treat a drawn circuit as a tested function. Test each interface on the target carrier.

### Hardware revisions {#core67-hardware-development-hardware-revisions}

This page lists the published documents and shows how to identify your board and its software.

#### Published documents {#core67-hardware-development-hardware-revisions--published-documents}

| Document | Version | Note |
|---|---|---|
| Core67 datasheet | V1.1, December 2026 | Product overview, dimensions, hardware and software specifications |
| Core67 pinout | V1.0, issued 2026-12-24 | Module J1/J2 pins, levels, alternate functions, boot mode pins |
| Core67-EVM pinout | V1.0, issued 2026-12-24 | EVM connectors and pin tables, board revision V1.0 |
| Core67 SDK | V1.0.0 | Firmware images, update bundle and source; see the [SDK repository](https://github.com/inhandnet/Core67) |

All documents are available from [Resource download](#core67-resource-download).

#### Identify your board {#core67-hardware-development-hardware-revisions--identify-your-board}

- The module model is Core67: TI AM6734, 1 GB LPDDR4, 8 GB eMMC 5.1. Contact us for modules with more memory or storage.
- The EVM pinout document applies to Core67-EVM board revision V1.0. Contact us for the location of the board revision marking and how to read it.
- The installed system reports the carrier in the device tree. On a Core67-EVM, `cat /proc/device-tree/model` returns `InHand Core67 on Core67-EVM`.

#### Identify the software {#core67-hardware-development-hardware-revisions--identify-the-software}

Check the firmware version, build time and partition layout:

**On the board**

```bash
cat /etc/som-release
```

`SOM_VERSION` shows the version of the installed image, `SOM_BUILD_TIME` its build time and `SOM_LAYOUT` the A/B partition layout. Your board reports the firmware installed on that board; compare your `SOM_VERSION` with the image file names in [Resource download](#core67-resource-download).

Check the operating system:

**On the board**

```bash
grep PRETTY_NAME /etc/os-release
```

The V1.0.0 image runs Debian 13; the system reports `Debian GNU/Linux 13 (trixie)`.

The U-Boot version appears in the first lines of the serial console at boot. On a V1.0.0 board it reads:

**Output**

```text
U-Boot 2025.01-core67-1.0.0 (Dec 25 2026 - 07:04:24 +0000)
```

Check the kernel release:

**On the board**

```bash
uname -r
```

The V1.0.0 image runs kernel `6.12.57-core67`.

Match the firmware version to the notes for each published image in the [GitHub releases](https://github.com/inhandnet/Core67/releases) of the SDK repository. The release notes list the checksums and the board test results of each published image.

## Compliance {#core67-compliance}

This section lists the compliance information for the Core67 system on module: certifications, declarations and test reports, and notes for building the module into a final product. For the power, handling and electrical safety rules for the module and the Core67-EVM evaluation board, see [Regulatory & safety information](#core67-compliance-regulatory-and-safety).

- [Certifications](#core67-compliance-certifications)
- [Declarations & test reports](#core67-compliance-declarations)
- [Integration notes](#core67-compliance-integration-notes)
- [Regulatory & safety information](#core67-compliance-regulatory-and-safety)

### Certifications {#core67-compliance-certifications}

Coming soon.

### Declarations & test reports {#core67-compliance-declarations}

Coming soon.

### Integration notes {#core67-compliance-integration-notes}

This page is for customers who build the Core67 module into their own product. It explains what the module is in a certification sense, which design points affect EMC and safety, and what to prepare before you certify the finished device.

!!! warning "Warning"

    As of 2026-12-26, no certification certificates or test reports are published for the Core67 module. Nothing on this page states or implies that the module or a design based on it has passed any standard.


#### What the module is and is not {#core67-compliance-integration-notes--what-the-module-is-and-is-not}

The Core67 is a core module, not a finished product. You certify your product as the device manufacturer, on the complete device with its carrier board, enclosure, power supply and cables.

The module itself has no radio. The Wi-Fi module (RTL8821CS) and the 4G modem are on the Core67-EVM evaluation board. The module therefore has no radio certification identifier of its own and no antenna requirements.

!!! warning "The evaluation board is not a reference"

    The Core67-EVM is for evaluation. Do not treat results obtained on it as a conclusion for a final product or a certification sample.


#### Plan the certification of your product {#core67-compliance-integration-notes--plan-the-certification-of-your-product}

Certification of the final product is carried out by the device manufacturer on the complete device. Plan the module-related questions into your own certification schedule.

When you need module documentation to support the certification of your product, [contact us](https://developer.inhand.com/contact/).

#### Design points that affect EMC and safety {#core67-compliance-integration-notes--design-points-that-affect-emc-and-safety}

These design points come from the module documentation:

- The main supply is 3.3 V DC, 4 A, on VCC_3V3_MAIN (J1 odd pins 1 to 15). See [Power & thermal](#core67-hardware-development-power-and-thermal).
- VCC_5V is connected only if your carrier board uses the SD card interface (MMC1). See [Hardware interfaces](#core67-hardware-development-hardware-interfaces).
- The operating temperature range is −25 to 85 °C.
- The board-to-board connectors are two Amphenol connectors with 320 pins in total and a mated height of 5 mm. See [Mechanical](#core67-hardware-development-mechanical).
- RGMII, MDIO and SDIO signals are 1.8 V; most other signals are 3.3 V.

The following are design suggestions, not requirements:

- Connect all ground pins of the board-to-board connectors to a solid ground plane on the carrier board.
- Route high-speed differential pairs with controlled impedance.
- Place ESD and surge protection close to the connectors of interfaces that leave the enclosure.
- Test with the final enclosure, the final power supply, the longest cables and the maximum load.
- Run the final software version with all clocks and peripherals active.
- Leave thermal headroom so the module stays within its temperature range.

#### If your product has a radio {#core67-compliance-integration-notes--if-your-product-has-a-radio}

If you add a wireless module to your carrier board:

**1.** Use the certification documents of the wireless module vendor.
**2.** Follow the vendor's integration instructions for antenna selection, placement and board layout.
**3.** Apply the vendor's labeling instructions to your product.

#### Labels and documents {#core67-compliance-integration-notes--labels-and-documents}

Product marking and the declaration of conformity are issued by the device manufacturer for the complete device. When you need module documentation for your labeling or filings, [contact us](https://developer.inhand.com/contact/).

#### Before you send samples to a test lab {#core67-compliance-integration-notes--before-you-send-samples-to-a-test-lab}

- Module model and hardware version
- Firmware version, shown by `cat /etc/som-release`
- Carrier board schematics
- Power adapter model
- List of all cables and peripherals
- Enclosure and cooling method
- Certification documents of any wireless module
- A test program that exercises all interfaces at the same time

#### Related pages {#core67-compliance-integration-notes--related-pages}

- [Power & thermal](#core67-hardware-development-power-and-thermal): supply requirements and temperature readings.
- [Mechanical](#core67-hardware-development-mechanical): dimensions, mounting holes and connector heights.
- [Hardware interfaces](#core67-hardware-development-hardware-interfaces): connectors, pin tables and signal levels.
- [Compliance](#core67-compliance): the compliance section overview.

### Regulatory & safety information {#core67-compliance-regulatory-and-safety}

This page lists the power, handling and electrical safety information for the Core67 module and the Core67-EVM evaluation board.

#### Power supply {#core67-compliance-regulatory-and-safety--power-supply}

The module takes 3.3 V DC, 4 A on `VCC_3V3_MAIN` (J1 odd pins 1 to 15).

If your carrier board uses the SD card interface, it also connects 5 V DC on `VCC_5V` (J1.17). This input feeds the regulator on the module that makes the supply for the SD card interface.

The Core67-EVM takes 12 V DC through the J1 DC jack. The center contact is positive.

The full supply table and the power-up steps are in [Power & thermal](#core67-hardware-development-power-and-thermal).

The module is rated for an operating temperature of −25 to 85 °C.

#### Signal levels {#core67-compliance-regulatory-and-safety--signal-levels}

Most signals on the module connectors are 3.3 V. The RGMII, MDIO and MMC2 (SDIO) signals are 1.8 V. The debug UART on the evaluation board (J4) uses 3.3 V signals.

Follow the wiring and signal level cautions in [Hardware interfaces](#core67-hardware-development-hardware-interfaces).

#### Carrier board design rules {#core67-compliance-regulatory-and-safety--carrier-board-design-rules}

The design rules for the carrier board, such as the `VCC_5V` and `VDD_SD_DV` supply pins, the pins that must stay open, the boot mode pins J1.37 and J1.39 and the resistor divider for the USB VBUS sense pins J1.155 and J1.156, are in [Hardware interfaces](#core67-hardware-development-hardware-interfaces--the-core67-module).

#### Connecting equipment {#core67-compliance-regulatory-and-safety--connecting-equipment}

Disconnect the power before you connect or move a wire or flat cable, and follow the cautions in [Hardware interfaces](#core67-hardware-development-hardware-interfaces).

#### Installer cards {#core67-compliance-regulatory-and-safety--installer-cards}

An accepted SDFLASH installer card erases the eMMC user area, without a prompt, whenever the board starts with the card inserted. Remove installer cards before normal power-on and store them safely. See [Install the OS](#core67-getting-started-install-os).

## Low-level development {#core67-low-level-development}

This section covers the SDK-based low-level work on the Core67: how to get the SDK and set up the build host, how to build and customize the firmware, how to connect the serial console, how signing keys and secure boot work, and how to check a board.

Start with [Get the SDK](#core67-low-level-development-get-the-sdk) if you want to build firmware, or with [Serial console](#core67-low-level-development-serial-console) if you only need to watch and control the board.

- [Get the SDK](#core67-low-level-development-get-the-sdk)
- [Build from source](#core67-low-level-development-build-from-source)
- [Customize the SDK](#core67-low-level-development-customize)
- [Serial console](#core67-low-level-development-serial-console)
- [Secure boot & signing keys](#core67-low-level-development-secure-boot)
- [Board checks](#core67-low-level-development-board-checks)

### Get the SDK {#core67-low-level-development-get-the-sdk}

The Core67 SDK is the board support package for the Core67 system on module and the Core67-EVM carrier. It builds the boot firmware, the Linux kernel and the Debian 13 root file system, and produces the images you install on the board. This page gets you a working build environment on your computer.

#### What is in the SDK {#core67-low-level-development-get-the-sdk--what-is-in-the-sdk}

| Directory | Contents |
| --- | --- |
| `board-support/` | TF-A, OP-TEE, U-Boot and kernel sources, TI firmware |
| `configs/` | Kernel fragments and `security.toml` |
| `filesystem/` | Base package list, system overlay, initramfs, SD installer |
| `layout/` | A/B partition layout |
| `rootfs/` | Account setup |
| `scripts/` | Build, image, signing and check entry points |
| `tests/` | Host tests |
| `.github/workflows/` | CI and release checks |

The build entry points are in `scripts/`. The SDK has no top-level Makefile.

#### Host requirements {#core67-low-level-development-get-the-sdk--host-requirements}

| Item | Requirement |
| --- | --- |
| OS | Ubuntu 24.04 LTS (x86_64) |
| Filesystem | Case-sensitive, with symbolic link support |
| Paths | No whitespace in the source, tool or output paths |
| Privileges | Build as a normal user. Package installation and root file system assembly use sudo. |

Use Bash and the system Python. Exit any active Python virtual environment before you build.

#### Clone the repository {#core67-low-level-development-get-the-sdk--clone-the-repository}

Changelog generation needs the full Git history, so do not use a shallow clone:

```bash
git clone https://github.com/inhandnet/Core67.git
cd Core67
git checkout --detach V1.0.0
git config --local core.hooksPath .githooks
git config --local commit.template .github/commit-template.txt
```

The checkout puts the repository in a detached HEAD state at the official V1.0.0 release tag.

Run all later commands from the repository root unless stated otherwise.

#### Install the host packages and the toolchain {#core67-low-level-development-get-the-sdk--install-the-host-packages-and-the-toolchain}

Review the package script before you run it. The second script builds the RAUC 1.13 host tool that is used for update bundles:

```bash
cat scripts/ci-prepare-host.sh
bash scripts/ci-prepare-host.sh
export RAUC=$(bash scripts/setup-rauc.sh "$PWD/out/rauc")
```

To reuse RAUC in a new terminal, run:

```bash
export RAUC="$PWD/out/rauc/bin/rauc"
```

The toolchain installer downloads Arm GNU Toolchain 13.3.Rel1 for AArch64 and for the Cortex-R5F, and verifies the SHA-256 of both. You do not need to install the TI SDK toolchain:

```bash
export PATH="/usr/bin:/bin:/usr/sbin:/sbin:$PATH"
gcc=$(bash scripts/setup-toolchain.sh "$PWD/out/compiler")
export CROSS_COMPILE="${gcc%gcc}"
"${CROSS_COMPILE}gcc" -dumpmachine
"${CROSS_COMPILE}gcc" -dumpfullversion
```

Expect `aarch64-none-linux-gnu` and a 13.3.x version. The build finds the Cortex-R5F compiler next to this one. Set `CROSS_COMPILE_R5` only if you keep it elsewhere. To reuse the installed compiler in a new terminal, run:

```bash
export PATH="/usr/bin:/bin:/usr/sbin:/sbin:$PATH"
export CROSS_COMPILE="$PWD/out/compiler/arm-gnu-toolchain-13.3.rel1-x86_64-aarch64-none-linux-gnu/bin/aarch64-none-linux-gnu-"
```

!!! note "Note"

    For an offline install, pass the two original Arm archives to `setup-toolchain.sh` after the directory. For an offline boot build, set `SOM_FIXTURE_CACHE` to a directory with the public inputs listed in `scripts/prepare-dev-inputs.sh`. Both are checked against pinned digests.


#### Download the base root file system {#core67-low-level-development-get-the-sdk--download-the-base-root-file-system}

The Debian 13 arm64 base archive `filesystem/debian/debian13-arm64-base.tar.zst` is stored with Git LFS. Download it after cloning:

```bash
git lfs install --skip-repo
git lfs pull
```

#### Check the setup {#core67-low-level-development-get-the-sdk--check-the-setup}

Run the two compiler checks from the section above. They must print `aarch64-none-linux-gnu` and a 13.3.x version. Then confirm that RAUC and the base archive are in place:

```bash
"$RAUC" --version
ls -l filesystem/debian/debian13-arm64-base.tar.zst
```

If `git lfs pull` leaves a small text file instead of the archive, run it again inside the repository root.

When the setup works, continue with [Build from source](#core67-low-level-development-build-from-source).

### Build from source {#core67-low-level-development-build-from-source}

This page shows how to build the full firmware from the Core67 SDK and write your own build to the board. You need the setup from [Get the SDK](#core67-low-level-development-get-the-sdk), with `RAUC` and `CROSS_COMPILE` set in your terminal.

#### Build everything {#core67-low-level-development-build-from-source--build-everything}

The SDK signs with the public TI `custMpk` development key by default. Without `KEYS`, the build uses it for the boot chain, the FIT images and RAUC. OP-TEE trusted applications use a separate key. The profile is stored in `${XDG_CACHE_HOME:-$HOME/.cache}/core67/ti-dev`. The TI development key is for evaluation and development only; before you ship a product, switch to your own keys as described in [Secure boot & signing keys](#core67-low-level-development-secure-boot).

Keep the toolchain settings, and use a new `OUT` for every full build:

```bash
export PATH="/usr/bin:/bin:/usr/sbin:/sbin:$PATH"
export RAUC="$PWD/out/rauc/bin/rauc"
unset BASE KEYS BUILD_DIR FACTORY_RECORD POLICY SDFLASH_LEGACY_PREFIX LOADER_VERSION
export OUT="$HOME/som-build-01"
export VER=V1.0.0 JOBS=4
bash scripts/build-ab.sh
(cd "$OUT/build/package/images" && sha256sum -c SHA256SUMS)
```

The build verifies the partition table, U-Boot environment, boot certificates, FIT signatures, dm-verity and RAUC contents. A file named `PENDING-VALIDATION.txt` next to the images means the build has not been tested on a board.

To rebuild only the images after a policy or root file system change, keep `OUT`, `BASE`, `VER` and any `KEYS` setting, and use a new `BUILD_DIR`:

```bash
export BUILD_DIR="$HOME/som-images-02"
export POLICY="$PWD/configs/security.toml"
bash scripts/build-ab.sh images
(cd "$BUILD_DIR/package/images" && sha256sum -c SHA256SUMS)
```

#### Build the boot firmware {#core67-low-level-development-build-from-source--build-the-boot-firmware}

Use this section to check boot firmware changes on their own. The full build above already includes these steps. Set the toolchain prefix and choose a new output directory:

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

This builds a loader without the A/B boot flow, to check the components. The A/B loader for installation uses `scripts/build-ab-uboot.sh` and is packaged by the full firmware build.

!!! note "Note"

    The first boot stage configures the memory before Linux starts. Its LPDDR4 register table is specific to the 1 GiB module. Changing the Linux memory node alone cannot support another memory size.


#### Build the kernel {#core67-low-level-development-build-from-source--build-the-kernel}

Continue in the same terminal:

```bash
bash scripts/build-linux.sh
dtb="$OUT/linux/arch/arm64/boot/dts/ti/k3-j722s-evm.dtb"
/usr/bin/python3 -I scripts/check-linux.py "$dtb" AM6734
cat "$OUT/linux/include/config/kernel.release"
grep -Fx CONFIG_PREEMPT_RT=y "$OUT/linux/.config"
```

The last two commands print the kernel release, for example `6.12.57-core67`, and confirm that real-time preemption is enabled. To build only the device trees in a separate directory, which cannot be used to assemble an image:

```bash
(
  set -e
  export OUT="$PWD/out/dtb-only"
  bash scripts/build-linux.sh dtb
  /usr/bin/python3 -I scripts/check-linux.py \
    "$OUT/linux/arch/arm64/boot/dts/ti/k3-j722s-evm.dtb" AM6734
)
```

Verify the components after any build:

```bash
bash scripts/check-components.sh "$OUT"
(cd "$OUT" && sha256sum --check --quiet components.sha256)
```

`--quiet` prints nothing on success. Check that the exit status is 0.

#### Build output {#core67-low-level-development-build-from-source--build-output}

##### Images from the full build {#core67-low-level-development-build-from-source--images-from-the-full-build}

| File | Purpose |
| --- | --- |
| `Core67-SDFLASH-*.img.xz` | SD card installer. Verifies the board, target and payload, then writes the eMMC. |
| `Core67-BURN-*.img` | Initial eMMC user area image. The same image is embedded in SDFLASH. |
| `Core67-*.raucb` | Signed update for a system that already uses this A/B layout |
| `SHA256SUMS` | Checksums for detecting transfer errors |

The images are in `$OUT/build/package/images`.

##### Boot firmware output {#core67-low-level-development-build-from-source--boot-firmware-output}

| File under `$OUT/boot` | Description |
| --- | --- |
| `tiboot3.bin` | Cortex-R5F SPL, TI system firmware, board configuration and certificate |
| `tispl.bin` | BL31, BL32, TI device manager, SPL and its device tree, each with a certificate |
| `u-boot.img` | U-Boot, its device tree and FIT hashes |

##### Kernel output {#core67-low-level-development-build-from-source--kernel-output}

| File under `$OUT/linux` | Description |
| --- | --- |
| `arch/arm64/boot/Image` | Kernel image |
| `arch/arm64/boot/dts/ti/k3-j722s-{evm,core67}.dtb` | Core67 device trees |
| `modules.order`, `**/*.ko` | Module list and kernel modules |

#### Write your build to the board {#core67-low-level-development-build-from-source--write-your-build-to-the-board}

To install your build, write the `Core67-SDFLASH-*.img.xz` installer to a microSD card and start the board with it; writing the card erases the whole card and the installer erases the eMMC, and the full steps are in [Install the OS](#core67-getting-started-install-os). To update a board that already runs this A/B system, install the `Core67-*.raucb` bundle instead, as described in [System updates](#core67-system-configuration-system-updates).

#### Troubleshooting {#core67-low-level-development-build-from-source--troubleshooting}

| What you see | What to do |
| --- | --- |
| Output or compiler directory already exists | Reuse the compiler. Choose a new `OUT` or `BUILD_DIR` for the build. |
| Wrong compiler target | Check the full `CROSS_COMPILE` path, including the final hyphen. |
| Cortex-R5F compiler is missing | Install both compilers with `setup-toolchain.sh`, or set `CROSS_COMPILE_R5`. |
| Development input is missing or rejected | Check network access or compare the cached files with the pinned digests. |
| Kernel option is missing | Check the fragment and the option's dependencies in the generated `linux/.config`. |
| Device tree, memory or module mismatch | Run a full build with a new `OUT`. |
| Base archive is rejected | Compare its digest with `filesystem/debian/base.sha256`. |
| Enabled unit list differs | Review the service change, then update `filesystem/debian/enabled-units.list`. |
| SDFLASH card is ignored | Check the loader version and boot medium on the serial console, then see [Install the OS](#core67-getting-started-install-os). |
| `can't stop rproc: -16` | Check that the remote firmware acknowledges the stop request. Save its trace and the kernel log before restarting the board. |

### Customize the SDK {#core67-low-level-development-customize}

This page lists the common changes to the Core67 SDK, the file to edit, the build command to run and how to confirm the change. The build rules are strict: device tree, kernel, DDR, TF-A, OP-TEE, U-Boot, loader version, key, provisioning or partition layout changes need a full build with a new `OUT`; changes to the system overlay, services or `security.toml` policy only need the image step.

#### Change the device tree {#core67-low-level-development-customize--change-the-device-tree}

The device trees are in `board-support/ti-linux-kernel-6.12.57+git-ti/arch/arm64/boot/dts/ti/`:

| File | Description |
| --- | --- |
| `k3-j722s-core67.dtsi` | SOM hardware shared by both device trees |
| `k3-j722s-evm.dts` | Complete Core67-EVM device tree |
| `k3-j722s-core67.dts` | SOM-only device tree used by the SD installer |

**1.** Edit the file that matches your change. SOM pins belong in `k3-j722s-core67.dtsi`; carrier hardware belongs in `k3-j722s-evm.dts`.
**2.** Check the device trees alone first with `bash scripts/build-linux.sh dtb` and `scripts/check-linux.py`; the commands are in [Build from source — Build the kernel](#core67-low-level-development-build-from-source--build-the-kernel). This check builds only the device trees in a separate directory and cannot be used to assemble an image.
**3.** Run a full build with a new `OUT` for installable firmware, as shown in [Build from source](#core67-low-level-development-build-from-source).
**4.** After installing, read the running device tree model on the board:

**On the board**

```bash
cat /proc/device-tree/model
```

#### Change the kernel configuration {#core67-low-level-development-customize--change-the-kernel-configuration}

The build applies the fragments in this order: `defconfig`, `ti_arm64_prune.config`, `ti_rt.config`, `configs/hardware.config`, `configs/runtime.config`. Put permanent configuration changes in `hardware.config` or `runtime.config`.

**1.** Add your option to `configs/hardware.config` (hardware-related settings) or `configs/runtime.config` (runtime settings).
**2.** Run a full build with a new `OUT`.
**3.** Confirm in the build output:

```bash
grep -Fx CONFIG_PREEMPT_RT=y "$OUT/linux/.config"
cat "$OUT/linux/include/config/kernel.release"
```

If an option is missing, check the option's dependencies in the generated `linux/.config`.

#### Add packages {#core67-low-level-development-customize--add-packages}

The Debian 13 base archive is built from the package list `filesystem/debian/packages.list`. Debian packages change over time, so a new archive has a different digest.

**1.** Edit `filesystem/debian/packages.list`.
**2.** Build a new base archive on an isolated host with network access, `mmdebstrap` and AArch64 QEMU binfmt:

```bash
sudo bash filesystem/debian/build.sh "$HOME/som-inputs/new-base.tar.zst"
```

**3.** Review the archive's accounts, permissions, firmware and licenses, then update `filesystem/debian/base.sha256`. Do not change the digest only to pass the check.
**4.** Set `BASE` to the new archive and run a full build:

```bash
export BASE="$HOME/som-inputs/new-base.tar.zst"
bash scripts/build-ab.sh
```

The build rejects the archive if its digest does not match `base.sha256`. After installing, check that the package is present on the board:

**On the board**

```bash
dpkg -l
```

#### Add your own files or services {#core67-low-level-development-customize--add-your-own-files-or-services}

Your files and service units belong in the system overlay under `filesystem/`. To list extra services that start at boot, update `filesystem/debian/enabled-units.list`; if the enabled unit list differs from it, the build check reports the difference.

**1.** Copy your files and service units into the overlay and update `enabled-units.list`.
**2.** Rebuild only the images. Keep the existing `OUT` and use a new `BUILD_DIR`:

```bash
export BUILD_DIR="$HOME/som-images-02"
bash scripts/build-ab.sh images
(cd "$BUILD_DIR/package/images" && sha256sum -c SHA256SUMS)
```

**3.** After installing, check that your service is active on the board:

**On the board**

```bash
systemctl status your-service
```

#### Change the security settings {#core67-low-level-development-customize--change-the-security-settings}

The security policy is `configs/security.toml`, or a local copy that you pass with `POLICY`. It is signed as part of the system initramfs, so changing it requires new images:

| Section | Controls |
| --- | --- |
| `[ota]` | Downgrade policy: `current`, `minimum` or `none` |
| `[audit]` | Access event logging |
| `[ssh]` | SSH password login. Test public key and serial login before disabling it. |
| `[account]` | Password length, character classes and login lockout |
| `[provision]` | Factory provisioning, not available yet |

**1.** Edit `configs/security.toml` or a copy of it.
**2.** Rebuild the images with your policy copy:

```bash
export BUILD_DIR="$HOME/som-images-03"
export POLICY="$HOME/security.toml"
bash scripts/build-ab.sh images
```

**3.** After installing, read the applied policy on the board:

**On the board**

```bash
sudo somctl security
```

Audit events are written to the journal and to `/audit/som.log`. The log rotates at 1 MiB and keeps 16 files; sudo command arguments are omitted. Password rules: minimum length 12, at least 3 character classes, 5 allowed failures before a 600 second lockout (the default values in `security.toml`).

#### Set the version {#core67-low-level-development-customize--set-the-version}

| Item | Variable | Effect |
| --- | --- | --- |
| Firmware version | `VER` | Shown in the image file name, in `/etc/som-release` and in `sudo somctl status` |
| Loader version | `LOADER_VERSION` | Sets the U-Boot suffix, for example `2025.01-core67-1.0.0`. Defaults to `1.0.0`. |

Local test builds can add a `-devN` suffix, for example `VER=V1.0.0-dev1`. Without `KEYS`, the build accepts only plain `VX.Y.Z` and `VX.Y.Z-devN` versions; a custom version suffix needs your own signing keys. Confirm the version after installing:

**On the board**

```bash
cat /etc/som-release
uname -r
```

The U-Boot version appears in the first lines on the serial console.

#### Adapt to your own carrier board {#core67-low-level-development-customize--adapt-to-your-own-carrier-board}

The Core67 module connects through two 160-pin Amphenol BergStak board-to-board connectors with 0.8 mm pitch. On your carrier board:

**1.** Start from `k3-j722s-core67.dtsi` for the SOM hardware and build your carrier device tree on top of it, as `k3-j722s-evm.dts` does for the EVM.
**2.** Keep the boot mode straps: J1.37 (GPIO0_29) and J1.39 (GPIO0_30) also select BOOTMODE14 and BOOTMODE15. Your carrier must preserve their strap levels during reset.
**3.** Mind the pin multiplexing: interfaces share pins, so not all module interfaces are available at once.
**4.** Run a full build with a new `OUT` and install with the SDFLASH installer.
**5.** Confirm the running model and test each interface you use on your carrier. A driver or a running service does not prove that an interface works.

Suspend is not supported. The module dimensions and the connector details are on [Overview & specifications](#core67-hardware-development-overview).

### Serial console {#core67-low-level-development-serial-console}

The debug UART is the serial system console of the Core67. Use it to watch the boot, read startup messages and log in when the network is not set up yet. On the Core67-EVM, the debug UART is the 3-pin header J4.

#### Connect the adapter {#core67-low-level-development-serial-console--connect-the-adapter}

The debug UART is UART0 and appears in Linux as `ttyS2`. The header has 3.3 V signals with 2.54 mm pitch and is marked RX, TX and GND. The data wires cross:

| J4 on the board | USB to serial adapter |
| --- | --- |
| RX (pin 1) | TX |
| TX (pin 2) | RX |
| GND (pin 3) | GND |

You need any USB to serial adapter with 3.3 V level signals and two or three jumper wires. Do not use an RS-232 adapter with higher voltage levels. The wiring diagram with the adapter is in [First boot](#core67-getting-started-first-boot).

#### Open a terminal {#core67-low-level-development-serial-console--open-a-terminal}

The settings are 115200 baud, 8 data bits, no parity, 1 stop bit (8N1) and no flow control.

##### On Linux {#core67-low-level-development-serial-console--on-linux}

Replace `/dev/ttyUSB0` with the device name of your adapter, which you can find in the output of `dmesg` after plugging it in:

```bash
picocom -b 115200 /dev/ttyUSB0
```

Leave picocom with `Ctrl-A Ctrl-X`.

##### On Windows {#core67-low-level-development-serial-console--on-windows}

**1.** Connect the adapter and find its COM port number in the Device Manager under **Ports (COM & LPT)**.
**2.** Open PuTTY, select **Serial**, and enter the COM port and `115200`.
**3.** Under **Connection &gt; Serial**, confirm 8 data bits, 1 stop bit, no parity and flow control set to **None**.
**4.** Click **Open** and connect the 12 V power supply.

#### Read the boot messages {#core67-low-level-development-serial-console--read-the-boot-messages}

Connect the terminal before you apply power. During a normal start from the eMMC, you see these key stages in order:

| Stage | What you see |
| --- | --- |
| First boot stage (Cortex-R5F SPL) | `U-Boot SPL 2025.01-core67-1.0.0`, `PMIC watchdog: on hold`, `Trying to boot from MMC1` |
| TF-A (BL31) | `NOTICE:  BL31: v2.13.0(release):11.02.02.05` |
| U-Boot | `U-Boot 2025.01-core67-1.0.0`, `startup: boot medium eMMC (mmc0)`, `startup: mmc0 slot A` |
| Kernel FIT verification | `Verifying Hash Integrity ... sha512,rsa4096:custMpk+ OK` |
| Linux | `Linux version 6.12.57-core67` |
| Login prompt | `core67 login:` |

The full boot log, with every stage explained, is on [Storage & boot](#core67-system-configuration-storage-and-boot). If you insert an SDFLASH installer card, U-Boot prints `startup: SDFLASH card; starting the flasher` after the boot medium line.

Some messages in a normal boot need a second look:

| Message | Meaning and action |
| --- | --- |
| `RTC lost power, using firmware build time until synchronized` | Wait for network time after power loss. Check the RTC supply if the clock repeatedly loses time after synchronization and writeback. |
| `Use random MAC address` | Check the module identity record and run `ip link` to identify the address assigned to each interface. |
| `Direct firmware load for j722s-mcu-r5f0_0-fw failed` (or `main`) | Only relevant if you run firmware on that real-time core. Check the firmware file name and path, as described in [Real-time cores](#core67-real-time-cores-overview). |
| `of_irq_parse_pci: failed with rc=-22` | Check the PCIe endpoint and its interrupt mode. Verify the drive with `lsblk` before relying on NVMe storage. |

#### Troubleshooting {#core67-low-level-development-serial-console--troubleshooting}

| What you see | What to do |
| --- | --- |
| No text at all | Check the 12 V supply, the crossed RX and TX wires, the GND wire, and the 115200 8N1 settings. |
| Text appears but you cannot type | Swap the adapter TX and RX wires, and turn off flow control. |
| Repeating garbage characters | The baud rate does not match. Set 115200 8N1 without flow control. |
| Kernel messages cover the login prompt | Press Enter; the prompt returns on a new line. |
| The console stays silent although an SDFLASH card is inserted | The loader in the eMMC may have stopped before it checked the card. Do not erase anything; see [Install the OS](#core67-getting-started-install-os). |
| You can see output but login fails | Log in as `debian`; the initial password and the forced change are described in [First boot](#core67-getting-started-first-boot). |

### Secure boot & signing keys {#core67-low-level-development-secure-boot}

Every Core67 boot image is signed, and each stage is checked before the next one starts. This page explains the boot chain, the keys, how to build with your own keys and what locking the device means. Support for signed boot images does not mean that a device is locked; these are two separate states, and this page covers both.

The released V1.0.0 images are signed with the public TI `custMpk` development key. They are for development and evaluation only; build with your own production keys before you ship.

#### How the boot chain is verified {#core67-low-level-development-secure-boot--how-the-boot-chain-is-verified}

The boot firmware consists of TF-A 2.13, OP-TEE 4.7 and U-Boot 2025.01. Each stage verifies the signature of the next stage before it starts it. You can watch the checks on the serial console:

```text
   Verifying Hash Integrity ... sha512,rsa4096:custMpk+ OK
```

| Level | Contents | Verified by | Key |
| --- | --- | --- | --- |
| `tiboot3.bin` | Cortex-R5F SPL, TI system firmware, board configuration and certificate, see [Build from source](#core67-low-level-development-build-from-source--boot-firmware-output) | The boot ROM starts it and checks the certificate in the image | TI `custMpk`, or your boot key |
| `tispl.bin` | BL31 (TF-A), BL32 (OP-TEE), TI device manager, SPL and its device tree, each with a certificate | The SPL in `tiboot3.bin` | TI `custMpk`, or your boot key |
| `u-boot.img` | U-Boot, its device tree and FIT hashes | The SPL, before it starts U-Boot | FIT key: `custMpk` by default, `som` with your own keys |
| Kernel FIT | Linux kernel, initramfs and device tree | U-Boot, before it starts the kernel. The console shows `Verifying Hash Integrity ... sha512,rsa4096:custMpk+ OK` | FIT key: `custMpk` by default, `som` with your own keys |
| Root file system | Read-only EROFS with dm-verity data | The initramfs verifies the dm-verity hash tree of the active slot at every boot: `som-init: slot A rootfs verified` | dm-verity root hash in the signed FIT |
| Update bundle (`Core67-*.raucb`) | Signed A/B update | RAUC checks the signature, product and version before it writes the inactive slot | Your RAUC signer certificate and keyring |
| OP-TEE trusted applications | Optional TAs | OP-TEE | Your OP-TEE TA public key |

The stage-by-stage boot output is on [Storage & boot](#core67-system-configuration-storage-and-boot). The root file system stays read-only; your writes go to a writable layer on top, also described there.

The measured board reports its security state in the U-Boot header as `SoC: J722S SR1.0 HS-FS`. `HS-FS` means the device is not locked. The released images contain the TI firmware for unlocked (HS-FS) devices; they do not start on a locked device.

#### Development keys {#core67-low-level-development-secure-boot--development-keys}

Without a `KEYS` setting, the build uses the public TI `custMpk` development key for the boot chain, the FIT images and RAUC. OP-TEE trusted applications use a separate key. The build stores this profile in `${XDG_CACHE_HOME:-$HOME/.cache}/core67/ti-dev`.

!!! warning "Warning"

    The TI development private key is public and cannot prove who built the firmware. Use the default images for evaluation and development. Never use the TI key for production or eFuse programming. Before you ship a product, build with your own keys.


To create a separate TI development profile explicitly, run:

```bash
python3 -IB scripts/sdk-security.py init-dev --keys "${KEYS:?Set KEYS first}"
```

Set `KEYS` to a quoted path to a new directory outside the repository that does not exist yet, and keep that directory for this profile only. The command stops with an error if `KEYS` is empty. The command stages the pinned upstream test fixtures and is marked for test use only. TI development credentials cannot enable provisioning.

#### Create your own keys {#core67-low-level-development-secure-boot--create-your-own-keys}

The build reads all keys from one directory that you pass with `KEYS`. Keep it outside the repository, set the directory mode to 0700 and the private key modes to 0600 or 0400, and never upload private keys, factory records or a full output directory.

| Path under `KEYS` | Purpose | Requirements |
| --- | --- | --- |
| `boot/custMpk.key`, `boot/custMpk.crt` | Boot chain and SPL | RSA-4096, exponent 65537 |
| `fit/som.key`, `fit/som.crt` | System and installer FIT | A separate RSA-4096 pair, exponent 65537 |
| `optee/ta-public.pem` | OP-TEE trusted application public key | RSA-3072 or 4096, exponent 65537 |
| `ota/signer.key`, `ota/signer.crt`, `ota/keyring.pem` | RAUC signing key, certificate and trusted certificates | The keyring must verify the signer certificate and must not contain the public TI key |

Use different keys for each purpose. You create them with your own certificate tooling. For trying the flow, the SDK can generate independent 30-day test credentials:

```bash
export KEYS="$HOME/som-keys-test"
python3 -IB scripts/sdk-security.py init-test --keys "$KEYS"
```

A `TEST-ONLY` marker file in the directory marks these credentials; they cannot enable provisioning. Check any key directory before you build:

```bash
python3 -IB scripts/sdk-security.py check --keys "$KEYS"
```

The check verifies that the private keys are external and correctly protected, that certificates match the keys and are currently valid, that the key types and exponents are correct, that each purpose uses a distinct key, and that the OTA keyring verifies the signer certificate. On success it prints `PASS external boot, FIT, OP-TEE, OTA credentials and OTA keyring`; otherwise it prints a `FAIL` message with the reason.

#### Build with your own keys {#core67-low-level-development-secure-boot--build-with-your-own-keys}

Set `KEYS` to your key directory, check it, and run a full build with a new `OUT`:

```bash
export KEYS="$HOME/som-keys"
export OUT="$HOME/som-build-01"
export VER=V1.0.0 JOBS=4
python3 -IB scripts/sdk-security.py check --keys "$KEYS"
bash scripts/build-ab.sh
(cd "$OUT/build/package/images" && sha256sum -c SHA256SUMS)
```

With `KEYS` set, the build signs the boot chain with your boot key, the FIT images with `fit/som.*`, and the update bundle with your RAUC key. An explicitly supplied `KEYS` directory never falls back to the TI development profile. Without `KEYS`, the build requires a plain `VX.Y.Z` or `VX.Y.Z-devN` version and no factory record; a custom version suffix needs your own `KEYS`. Rebuild only the images after a policy change with `bash scripts/build-ab.sh images`, keeping `OUT`, `BASE`, `VER` and `KEYS`, as described in [Build from source](#core67-low-level-development-build-from-source).

A board that runs the factory firmware rejects your installer card and your update bundle: the loader on the board was built with the default keys. U-Boot prints `SDFLASH card not used` and continues from eMMC. Install your build with the SDFLASH card on a blank or recovered board, as described in [Install the OS](#core67-getting-started-install-os).

#### Lock the device with eFuses {#core67-low-level-development-secure-boot--lock-the-device-with-efuses}

!!! danger "Danger"

    Locking a device is irreversible and cannot be undone. Validate every step on dedicated sample boards before you go near a production board.


In SDK V1.0.0, factory provisioning is **not available** for the AM6734 yet. This has these consequences:

- The build refuses to enable provisioning in this release. The `[provision] enabled` setting in `security.toml` stays `false`.
- In a standard build, the fuse-related U-Boot options (`CONFIG_SOM_PROVISION`, `CONFIG_CMD_FUSE`, `CONFIG_K3_FUSE`) are not enabled; the build exits with an error if provisioning code appears in a standard build.
- No fuse programming commands ship with this release, and the flow has not been validated on a board.
- Do not program eFuses with other tools to use these images. The released images do not start on a locked device.

For the flow to work once provisioning is enabled, the build requires all of the following, as enforced by the build script and the `sdk-security.py` check:

**1.** An external `KEYS` directory with private credentials; TI development credentials cannot provision.
**2.** No `TEST-ONLY` marker in the key directory; test profiles cannot enable provisioning.
**3.** `[provision] enabled = true` in the policy file passed with `POLICY`.
**4.** A factory record file passed with `FACTORY_RECORD`, at most 12 KiB, outside the repository. The build embeds its SHA-256 in the images as `FACTORY_SHA256`.

Contact support before planning production provisioning on locked devices.

#### Update keys on systems in the field {#core67-low-level-development-secure-boot--update-keys-on-systems-in-the-field}

- **RAUC:** First ship an update signed by the old key that trusts both certificates. Verify the new signature and the rollback behavior before removing the old certificate from the keyring.
- **FIT:** Both slots share one loader, so a normal update rejects a different FIT public key.
- **Boot root:** A locked device always requires the key already fused into the chip.

#### Check the state on the board {#core67-low-level-development-secure-boot--check-the-state-on-the-board}

The U-Boot header on the serial console shows the device type. An unlocked board reports `HS-FS`:

```text
SoC:   J722S SR1.0 HS-FS
```

These commands only read the system state:

**On the board**

```bash
sudo somctl status
sudo somctl security
sudo somctl audit
sudo rauc status
```

`sudo somctl security` shows the applied security policy. `sudo somctl audit` shows access events, which are also written to the journal and to `/audit/som.log`. `sudo rauc status` shows the active A/B slot; its output is explained in [System updates](#core67-system-configuration-system-updates).

### Board checks {#core67-low-level-development-board-checks}

This page shows how to check a Core67-EVK quickly after you receive it. All commands here only read the system; you can run them over SSH or on the serial console as user `debian`.

#### Read-only checks {#core67-low-level-development-board-checks--read-only-checks}

##### Versions {#core67-low-level-development-board-checks--versions}

**On the board**

```bash
cat /etc/os-release
cat /etc/som-release
uname -r
cat /proc/device-tree/model
```

`/etc/os-release` shows the Debian version; on a fresh system it reports `Debian GNU/Linux 13 (trixie)`. `/etc/som-release` shows the firmware version in `SOM_VERSION`, the build time in `SOM_BUILD_TIME` and the layout in `SOM_LAYOUT`. `uname -r` shows the kernel release, for example `6.12.57-core67`. The model line names the carrier board:

**Output**

```text
InHand Core67 on Core67-EVM
```

##### Check the update slots {#core67-low-level-development-board-checks--check-the-update-slots}

**On the board**

```bash
sudo rauc status
```

**Output**

```text
Booted from: rootfs.0 (A)
```

On a new installation the board runs slot A and slot B is empty. How to read the slot states, and what `boot status: bad` means there, is in [System updates](#core67-system-configuration-system-updates--check-the-active-version).

##### Memory and storage {#core67-low-level-development-board-checks--memory-and-storage}

**On the board**

```bash
free -h
```

**Output**

```text
               total        used        free      shared  buff/cache   available
Mem:           884Mi       148Mi       554Mi       1.5Mi       198Mi       736Mi
Swap:             0B          0B          0B
```

Check that the eMMC is present and the A/B partitions are complete:

**On the board**

```bash
lsblk -o NAME,SIZE,TYPE,FSTYPE,MOUNTPOINT
```

The eMMC is `mmcblk0` with eight partitions, `mmcblk0p1` to `mmcblk0p8`. The root file system of the active slot is mounted read-only through dm-verity as `/run/som/lower`; it always shows 100% used, which is expected. The writable layer is the `overlay` on `/`, backed by `mmcblk0p8`, which is also mounted at `/userdata`. The full partition table is on [Storage & boot](#core67-system-configuration-storage-and-boot).

##### Ethernet and network {#core67-low-level-development-board-checks--ethernet-and-network}

**On the board**

```bash
ip -br address
```

The command shows the current address of every interface; the values depend on your network. Use the address that it shows for `end0` as BOARD_IP when you connect over SSH; see [Remote access](#core67-core-os-remote-access). On the default system, `end0` is the gigabit RJ45 port J8 and gets its address over DHCP, and `end1` is the five-port switch on J9 and J10 with the fixed address `192.168.4.100`. `can0` to `can5` and `wlan0` are present but down until configured. To see the connection state of each device:

**On the board**

```bash
nmcli device status
```

##### Temperature {#core67-low-level-development-board-checks--temperature}

The three on-chip zones are `main0-thermal`, `main1-thermal` and `main2-thermal`; the operating range of the module is -25 to 85 °C. The command and how to read the values are in [Power & thermal](#core67-hardware-development-power-and-thermal--read-the-temperature).

##### Failed services {#core67-low-level-development-board-checks--failed-services}

**On the board**

```bash
systemctl --failed --no-pager
```

**Output**

```text
  UNIT LOAD ACTIVE SUB DESCRIPTION

0 loaded units listed.
```

Zero loaded units means all services are fine. Any unit listed here failed to start; check a single unit with `systemctl status UNIT`.

#### Interface checks {#core67-low-level-development-board-checks--interface-checks}

The checks below confirm that the drivers found the hardware. After wiring up a peripheral, also run the self-test of that interface. The connectors and their locations are on [Hardware interfaces](#core67-hardware-development-hardware-interfaces).

| Check | Command | What to expect |
| --- | --- | --- |
| Serial ports | `ls /dev \| grep -E '^tty[A-Z]'` | `ttyS0` to `ttyS11`; the console is `ttyS2`, the RS-485 ports are `ttyS0`, `ttyS1` and `ttyS3` to `ttyS8`. A cellular modem adds `ttyUSB0` to `ttyUSB5`. |
| CAN | `ip -details link show type can` | `can0` to `can3` from the on-chip controllers, `can4` and `can5` on SPI; all show `can state STOPPED` until configured |
| I2C | `i2cdetect -l` | Four OMAP I2C adapters, `i2c-0` to `i2c-2` and `i2c-11`, plus eight multiplexer channels, `i2c-3` to `i2c-10` |
| GPIO | `gpiodetect` | `gpiochip0` to `gpiochip3` with their line counts |
| Audio | `cat /proc/asound/cards` | `0 [Core67EVM]: simple-card - Core67-EVM` |
| Display | `grep -Hs . /sys/class/drm/*/status` | `card0-LVDS-1/status:connected` when the LVDS panel on J5 is plugged in |
| NVMe drive | `lsblk` | The M.2 drive appears as a separate disk; verify it here before relying on it |

A driver or a running service does not prove that an interface works. Test each interface you need with real hardware on your carrier board.

#### What to include in a support request {#core67-low-level-development-board-checks--what-to-include-in-a-support-request}

Send us this information, and we can reproduce your case faster:

**1.** The output of `/etc/som-release` and `uname -r`, and the model line from `cat /proc/device-tree/model`; it shows, for example, `InHand Core67 on Core67-EVM`.
**2.** The serial console boot log from power-on, recorded at 115200 8N1 as described in [Serial console](#core67-low-level-development-serial-console).
**3.** The output of `systemctl --failed --no-pager` and the thermal zone readings from [Power & thermal](#core67-hardware-development-power-and-thermal).
**4.** What you connected to which connector, and what you expected to happen.

Remove passwords and other credentials from the files before you send them.

## Accessories {#core67-accessories}

The Core67-EVK evaluation kit gives you a running Core67 system out of the box. This page lists what is in the kit, which accessories work with the evaluation board, and what you need to build your own carrier board.

### What is in the kit {#core67-accessories--what-is-in-the-kit}

The Core67-EVK kit contains the Core67 module and the Core67-EVM evaluation board. The EVM carries the connectors of the module: Ethernet, CAN, RS-485, USB, display, camera, audio, storage and wireless sockets, plus the debug UART and the 12 V power input (DC jack J1, center contact positive). A photo of the board with its connectors is on [Overview & specifications](#core67-hardware-development-overview).

To bring up the kit you also need a 12 V DC supply for J1, a USB to serial adapter with 3.3 V signals for the debug UART, and an Ethernet cable with a DHCP router. See [Preparation](#core67-getting-started-preparation) and [Install the OS](#core67-getting-started-install-os).

### Accessories you can use {#core67-accessories--accessories-you-can-use}

Each entry says what the checks on the reference board confirmed. "Detected" means the system recognized the hardware; the function itself was not exercised in these checks.

#### Display {#core67-accessories--display}

| Connector | Interface | Checked |
| --- | --- | --- |
| J5 | LVDS, 40-pin FPC | Detected. The default software drives a 1024 x 600 LVDS panel here, and the DRM connector `card0-LVDS-1` reports `connected`. |
| J6 | LVDS, 40-pin FPC | Not enabled by the current software |
| JP1 | MIPI DSI, 22-pin FPC | Not enabled by the current software |

An optional I2C touch panel is supported.

#### Cameras {#core67-accessories--cameras}

The board has four MIPI CSI-2 camera connectors, JP2 to JP5 (22-pin FPC, 0.5 mm pitch). The current software does not enable the cameras; test a camera with your own build before you rely on it.

#### Wi-Fi and cellular {#core67-accessories--wi-fi-and-cellular}

| Accessory | Connector | Checked |
| --- | --- | --- |
| Wi-Fi | On-board RTL8821CS SDIO module, SMA antenna connector CON1 | Detected. The driver loads the firmware and creates `wlan0`; it stays down until you configure it. The Bluetooth part of the module is not enabled. |
| 4G modem, EC200M / EC200S / EC200G | Mini PCIe socket U51 | Detected. A USB modem registered as `ttyUSB0` to `ttyUSB5`, and the measured system showed a dialed `ppp0` connection. The socket does not support PCI Express cards. |
| Micro SIM card | Push-push socket U52 | Socket for the cellular modem |

How the cellular connection dials and how to set the APN are described in [Network — Cellular](#core67-core-os-network--cellular).

#### Storage and USB {#core67-accessories--storage-and-usb}

| Accessory | Connector | Notes |
| --- | --- | --- |
| NVMe drive | M.2 Key M socket U50 | PCIe Gen3 x1. Verify the drive with `lsblk` before relying on it. |
| microSD card | Socket U11 | For the system installer or extra storage |
| USB storage or hub | USB 3.0 Type-A host USB1 | SD cards and USB sticks can use FAT32, exFAT or ext4 |

#### Audio, buttons and RTC {#core67-accessories--audio-buttons-and-rtc}

The 3.5 mm headset jack J7 connects to the TLV320AIC3106 codec for headphone and microphone; the system lists the `Core67-EVM` sound card. The board has a reset button (SW1) and a user button (SW2, marked RECOVERY). The real-time clock (PCF8563-compatible) has no backup battery, so the board loses the time when power is removed; keep the board online so it can synchronize after each power loss.

### Build your own carrier board {#core67-accessories--build-your-own-carrier-board}

The Core67 module is a 80 mm x 60 mm SOM with a 3.3 V supply. It connects to the carrier through two 160-pin Amphenol BergStak board-to-board connectors with 0.8 mm pitch; the EVM uses the Amphenol 61082-161402PLF connectors with a 5 mm mated height.

**1.** Use the pin definition of the module connectors as the base for your design; the specifications are on [Overview & specifications](#core67-hardware-development-overview).
**2.** Keep the boot mode straps on J1.37 and J1.39 and mind the pin multiplexing, as described in [Customize the SDK — Adapt to your own carrier board](#core67-low-level-development-customize--adapt-to-your-own-carrier-board).
**3.** Build and install your own firmware with the SDK, as described in [Customize the SDK](#core67-low-level-development-customize).
**4.** Test each interface you use on your carrier. A driver or a running service does not prove that an interface works.

## FAQ {#core67-faq}

Short answers to common questions. Each answer links to the page with the full procedure.

### Is there a default password? {#core67-faq--is-there-a-default-password}

Yes. The initial account is `debian` with the password shown in [First boot](https://developer.inhand.com/docs/core67/getting-started/first-boot/#set-the-first-password). Log in on the serial console or over SSH; the system then asks you to set a new password of at least 12 characters from three of these classes: lowercase, uppercase, digits and symbols. The initial password is public, so complete the first login on a direct connection or a trusted network, or set your own password in `sysconfig.txt` before installation. See [First boot](#core67-getting-started-first-boot) and [Users & security settings](#core67-core-os-users-and-security).

### How do I install or restore the system? {#core67-faq--how-do-i-install-or-restore-the-system}

Write the `Core67-SDFLASH` installer image to a microSD card and start the board with the card inserted. The board starts the installer when the eMMC is empty (the boot ROM starts the card in its backup boot mode), when the A/B loader in the eMMC checks and verifies the `flasher.itb` on the card, or when you force the SD boot as described in the hardware instructions for your board revision. The installer verifies the board, target and payload, then writes the eMMC.

!!! warning "Warning"

    Starting the board with an accepted SDFLASH card erases the eMMC user area without a prompt. Back up your data first, and store installer cards safely.


See [Install the OS](#core67-getting-started-install-os).

### Can I run the system from the SD card? {#core67-faq--can-i-run-the-system-from-the-sd-card}

No. Core67 has no image that runs Debian from the SD card; the system always runs from the eMMC with A/B slots. The card holds the SDFLASH installer and your data. The board starts the installer from the card when the eMMC is empty, when the eMMC loader accepts the flasher, or when you force the SD boot; the details are in [Install the OS](#core67-getting-started-install-os) and [Storage & boot](#core67-system-configuration-storage-and-boot).

### Can I use all module interfaces at the same time? {#core67-faq--can-i-use-all-module-interfaces-at-the-same-time}

No. The interfaces share pins on the module, so not all of them are available at once. Check the pin multiplexing table before you design your carrier board. See [Hardware interfaces](#core67-hardware-development-hardware-interfaces).

### Which processor cores does the Core67 have? {#core67-faq--which-processor-cores-does-the-core67-have}

The module runs on the TI AM6734 with four Arm Cortex-A53 application cores at 1.4 GHz. It also has three Arm Cortex-R5F real-time cores at 800 MHz; two of them run your own firmware, loaded through remoteproc with messages over RPMsg. See [Overview & specifications](#core67-hardware-development-overview) and [Real-time cores](#core67-real-time-cores).

### Are the DSI display and the cameras supported? {#core67-faq--are-the-dsi-display-and-the-cameras-supported}

The module has one MIPI DSI port and four MIPI CSI-2 ports, but the default software does not enable the DSI display, the cameras or the second LVDS output. The default LVDS output drives a 1024 x 600 panel. See [Camera & video](#core67-application-development-camera-and-video) and [Display & audio](#core67-core-os-display-and-audio).

### Can I run Docker without sudo? {#core67-faq--can-i-run-docker-without-sudo}

Docker is included and starts on first use, or after boot if containers already exist. The first user is not added to the `docker` group, so Docker commands that talk to the daemon need sudo. You can read logs and use serial port, GPIO, I2C and SPI devices without sudo. See [Containers](#core67-application-deployment-containers).

### Why does slot B show "boot status: bad"? {#core67-faq--why-does-slot-b-show-boot-status-bad}

This is normal on a new installation. Slot A is the confirmed system, and slot B stays empty until the first update. Check the slots with `sudo rauc status`. See [System updates](#core67-system-configuration-system-updates).

### Can I install an older firmware version? {#core67-faq--can-i-install-an-older-firmware-version}

The default update policy rejects firmware older than the running version. The SDFLASH installer does not apply this limit, but it erases the eMMC. See [System updates](#core67-system-configuration-system-updates).

### Which cellular modems are supported? {#core67-faq--which-cellular-modems-are-supported}

The system supports the EC200M, EC200S and EC200G USB modems in the Mini PCIe socket of the Core67-EVM. With a supported modem and a SIM card, the connection dials automatically. See [Network](#core67-core-os-network--cellular) for the SIM setup, the APN and how Ethernet and cellular are prioritized.

### Why does the board print "RTC lost power, using firmware build time until synchronized"? {#core67-faq--why-does-the-board-print-rtc-lost-power-using-firmware-build-time-until-synchronized}

The RTC on the Core67-EVM has no backup battery and loses the time when power is removed. Once the board is online, chrony synchronizes the clock and the kernel writes it back to the RTC while synchronized. Check synchronization with `chronyc tracking`. See [Watchdog & RTC](#core67-system-configuration-watchdog-and-rtc).

### Why does the board print "Use random MAC address"? {#core67-faq--why-does-the-board-print-use-random-mac-address}

The module has no valid identity record, so an interface gets its address at each boot. The board still starts normally. Check the module identity record and run `ip link` to identify the address assigned to each interface. See [Network](#core67-core-os-network).

### Does the board support suspend? {#core67-faq--does-the-board-support-suspend}

No. Suspend is not supported. See [System settings](#core67-system-configuration-system-settings).

## Resource download {#core67-resource-download}

### Hardware files {#core67-resource-download--hardware-files}

| Document | File |
| --- | --- |
| Datasheet | [Core67_datasheet_V1.1-20261225.pdf](https://developer.inhand.com/docs/downloads/hardware/core67/Core67_datasheet_V1.1-20261225.pdf) |
| User manual (PDF) | [Core67_user_manual_V1.0.0-20261228.pdf](https://developer.inhand.com/docs/downloads/hardware/core67/Core67_user_manual_V1.0.0-20261228.pdf) |
| Pinout | [Core67_pinout_V1.0-20261224.pdf](https://developer.inhand.com/docs/downloads/hardware/core67/Core67_pinout_V1.0-20261224.pdf) |
| Mechanical drawing (2D) | [Core67_mechanical_drawing_V1.0-20261225.pdf](https://developer.inhand.com/docs/downloads/hardware/core67/Core67_mechanical_drawing_V1.0-20261225.pdf) |
| Mechanical drawing (DXF) | [Core67_2d_dxf_V1.0-20261224.dxf](https://developer.inhand.com/docs/downloads/hardware/core67/Core67_2d_dxf_V1.0-20261224.dxf) |
| Evaluation board schematics | [Core67_evm_schematic_V1.0-20261224.pdf](https://developer.inhand.com/docs/downloads/hardware/core67/Core67_evm_schematic_V1.0-20261224.pdf) |
| Evaluation board pinout | [Core67_evm_pinout_V1.0-20261224.pdf](https://developer.inhand.com/docs/downloads/hardware/core67/Core67_evm_pinout_V1.0-20261224.pdf) |
| Evaluation board mechanical drawing (2D) | [Core67_evm_mechanical_drawing_V1.0-20261225.pdf](https://developer.inhand.com/docs/downloads/hardware/core67/Core67_evm_mechanical_drawing_V1.0-20261225.pdf) |
| Evaluation board mechanical drawing (DXF) | [Core67_evm_2d_dxf_V1.0-20261224.zip](https://developer.inhand.com/docs/downloads/hardware/core67/Core67_evm_2d_dxf_V1.0-20261224.zip) |
| Evaluation board 3D model (STEP) | [Core67_evm_3d_model_V1.0-20261225.stp](https://developer.inhand.com/docs/downloads/hardware/core67/Core67_evm_3d_model_V1.0-20261225.stp) |
| Evaluation board component placement | [Core67_evm_component_placement_V1.0-20261224.pdf](https://developer.inhand.com/docs/downloads/hardware/core67/Core67_evm_component_placement_V1.0-20261224.pdf) |

Every file’s SHA-256 is in [SHA256SUMS.txt](https://developer.inhand.com/docs/downloads/hardware/core67/SHA256SUMS.txt). Check downloads with `sha256sum -c SHA256SUMS.txt --ignore-missing`. Withdrawn versions are not listed.

### Software and source {#core67-resource-download--software-and-source}

**SD-to-eMMC installer (SDFLASH)** · [V1.0.0](https://developer.inhand.com/software/#os-images)

!!! warning "Warning"

    Booting from this card automatically erases the eMMC user area. Back up your data first. For evaluation and development only. Use production keys before shipment.


- [Core67-SDFLASH-V1.0.0-20261225.img.xz](https://github.com/inhandnet/Core67/releases/download/V1.0.0/Core67-SDFLASH-V1.0.0-20261225.img.xz)
- [SHA256SUMS](https://github.com/inhandnet/Core67/releases/download/V1.0.0/SHA256SUMS)
- [Release notes and all assets](https://github.com/inhandnet/Core67/releases/tag/V1.0.0)
- [Source code (SDK, BSP)](https://github.com/inhandnet/Core67)
- [Certifications · Status and documents](https://developer.inhand.com/hardware/#certifications)

### Release notes {#core67-resource-download-release-notes}

- [All Core67 releases on GitHub](https://github.com/inhandnet/Core67/releases)
- [Latest release included in this website version](https://github.com/inhandnet/Core67/releases/tag/V1.0.0)

### Version map {#core67-resource-download-version-map}

This page lists the component versions in the Core67 SDK V1.0.0 release and shows how to read the running versions on the board.

#### Versions in this release {#core67-resource-download-version-map--versions-in-this-release}

| Component | Version |
| --- | --- |
| SDK release | V1.0.0 (Git tag `V1.0.0`) |
| Linux kernel | 6.12.57, TI Linux with PREEMPT_RT (`6.12.57-core67`) |
| Bootloader | U-Boot 2025.01 (`2025.01-core67-1.0.0`) |
| Trusted firmware | TF-A 2.13, OP-TEE 4.7 |
| Root file system | Debian 13 (trixie), arm64, read-only with a writable layer |
| Containers | Docker 26.1.5+dfsg1, Docker Compose 2.26.1-4 |
| Update framework | RAUC |
| Build toolchain | Arm GNU Toolchain 13.3.Rel1 for AArch64 and for the Cortex-R5F |
| Build host | Ubuntu 24.04 LTS (x86_64) |
| TI baseline | TI Processor SDK Linux for J722S 11.02.02.05 |

The firmware version follows the release file name and `/etc/som-release`. Check it on the board with `cat /etc/som-release` or `sudo somctl status`. The U-Boot version suffix follows the `LOADER_VERSION` setting and defaults to `1.0.0`. The release downloads on [Software and images](https://developer.inhand.com/software/) carry the same version, for example `Core67-SDFLASH-V1.0.0-20261225.img.xz`.

The boot firmware and the kernel in this release were built at `2026-12-25T07:04:24Z`. The U-Boot banner and the kernel banner on the serial console show the same time.

#### Check the versions on the board {#core67-resource-download-version-map--check-the-versions-on-the-board}

Run these commands on the board to read the running versions:

**On the board**

```bash
head -n 30 /etc/*-release
uname -srmo
docker --version
docker compose version
```

`head -n 30 /etc/*-release` prints `SOM_VERSION` from `/etc/som-release` next to the Debian release. On a board running V1.0.0, `uname -srmo` reports a `6.12.57-core67` kernel, and the login banner on the serial console shows the same version with the build time:

**Output**

```text
Linux core67 6.12.57-core67 #1 SMP PREEMPT_RT Fri Dec 25 07:04:24 UTC 2026 aarch64
```

The container tools report:

**Output**

```text
Docker version 26.1.5+dfsg1, build a72d7cd
Docker Compose version 2.26.1-4
```

!!! note "Note"

    The commands print the versions of the firmware installed on your board. Compare `SOM_VERSION` with the table above to identify your release.


#### Check the bootloader and the active slot {#core67-resource-download-version-map--check-the-bootloader-and-the-active-slot}

The first lines on the serial console show the trusted firmware and U-Boot versions. On a board running V1.0.0 the key lines are:

**Output**

```text
NOTICE:  BL31: v2.13.0(release):11.02.02.05

U-Boot 2025.01-core67-1.0.0 (Dec 25 2026 - 07:04:24 +0000)
```

The complete boot log, from power-on to the login prompt, is in [Storage & boot](#core67-system-configuration-storage-and-boot--full-boot-log). See [Serial console](#core67-low-level-development-serial-console) for the connection settings.

To see the active A/B slot and its status, run:

**On the board**

```bash
sudo rauc status
```

On a new installation the board runs slot A, and slot B stays empty until the first update. The complete output, including all slots, and the update procedure are in [System updates](#core67-system-configuration-system-updates).
