# Core67 Quick Start Guide {#core67-document}

Core67 · Core67-EVM · Firmware V1.0.0 · Document revision V1.0

[Core67 User Manual](../User%20manual/Core67_User%20manual_V1.0.md)

## Getting started {#core67-getting-started}

This section takes you from an unopened Core67-EVK to a logged-in system: prepare the hardware, install Debian 13 on the eMMC with an SD card, then connect the board, set your own password and log in over the serial console or SSH. The pages below follow that order.

- [Preparation](#core67-getting-started-preparation)
- [Install the OS](#core67-getting-started-install-os)
- [First boot](#core67-getting-started-first-boot)
- [Next steps](#core67-getting-started-next-steps)

## Preparation {#core67-getting-started-preparation}

This page lists what you need before you set up the Core67-EVK. The kit contains the Core67 module mounted on the Core67-EVM evaluation board.

### Required items {#core67-getting-started-preparation--required-items}

| Item | Notes |
| --- | --- |
| Core67-EVK | Core67 module on the Core67-EVM evaluation board |
| 12 V DC power supply | For the DC jack J1. The center contact is positive. The schematic specifies 12 V, 1.5 A. |
| USB to serial adapter | With 3.3 V signals, for the debug UART J4 |
| Three jumper wires | For the serial console connection |
| Ethernet cable | And a network that assigns addresses with DHCP |
| Computer | With a serial terminal and an SSH client |
| microSD card | Only needed to install or restore the operating system. 1 GB or larger. See [Choosing a card](#core67-getting-started-preparation--choosing-a-card). |

### Connections and access {#core67-getting-started-preparation--connections-and-access}

The system sets itself up on the first boot, without a serial console and without a restart. The initial account is `debian` with the password shown in [First boot](https://developer.inhand.com/docs/core67/getting-started/first-boot/#set-the-first-password). At the first login the system makes you set a new password. See [First boot](#core67-getting-started-first-boot).

| Method | When | Notes |
| --- | --- | --- |
| Serial console | Recommended. Shows the installer and boot messages. Not needed if you log in over SSH. | USB to serial adapter on the 3-pin header J4. 115200 baud, 8 data bits, no parity, 1 stop bit (8N1), no flow control. For wiring, see [First boot](#core67-getting-started-first-boot). |
| SSH | Available from the first login (log in with the initial password and change it when prompted) | `debian` is the user name. The first Ethernet port (J8) gets an address with DHCP; find the address with `ip -br address` on the serial console, as shown in [First boot](#core67-getting-started-first-boot). The module's second Ethernet port is a switch with five RJ45 sockets (J9, J10) and has the fixed address `192.168.4.100` for a direct cable to your computer. |

### Optional accessories {#core67-getting-started-preparation--optional-accessories}

Prepare these only if you need their functions.

| Accessory | Notes |
| --- | --- |
| Display | LVDS panel on the 40-pin FPC connector J5 or J6, or a MIPI DSI panel on JP1. The default software drives a 1024 x 600 panel on J5. See [Display & audio](https://developer.inhand.com/docs/core67/core-os/display-and-audio/). |
| Camera | MIPI CSI-2 camera on a 22-pin FPC connector JP2 to JP5 |
| Headset | 3.5 mm headset jack J7 |
| USB device | USB 3.0 Type-A host connector USB1 |
| Wi-Fi antenna | Connect it to the SMA connector CON1 on the EVM |
| Cellular modem and SIM | 4G modem in the Mini PCIe socket U51. The socket carries USB 2.0 and SIM signals only; PCI Express cards do not work. The SIM card goes into the Micro SIM socket U52. See [Network](https://developer.inhand.com/docs/core67/core-os/network/). |
| NVMe drive | M.2 Key M socket U50 |

!!! note "Note"

    The real-time clock on the EVM has no backup battery. After a power loss the board starts with the firmware build time, and once it is online it synchronizes the clock with network time.


### Choosing a card {#core67-getting-started-preparation--choosing-a-card}

You need a microSD card only to install or restore the operating system, following [Install the OS](#core67-getting-started-install-os). The card goes into the microSD socket U11 on the EVM. The installer image needs a card of at least 1 GB.

Writing the installer image erases the whole card, including files you stored on it before. Back up anything you need first. You do not need to format the card; the writing step replaces everything on it.

## Install the OS {#core67-getting-started-install-os}

The Core67 stores its system on the 8 GB eMMC. To install or restore the system, you write the SDFLASH installer to a microSD card and start the board with that card. The installer verifies the board, target and payload, then writes the Debian 13 image to the eMMC and erases the eMMC user area on its own.

!!! warning "Warning"

    Writing the image erases the whole microSD card. An SDFLASH card also erases the eMMC user area, without a prompt, whenever the board starts with the card inserted. Back up your data before you continue, and store finished installer cards safely.


### Download the image {#core67-getting-started-install-os--download-the-image}

Download `Core67-SDFLASH-V1.0.0-20261225.img.xz` from the [resource download page](https://developer.inhand.com/docs/core67/resource-download/). The SD card installation needs only this file. The checksums are in the `SHA256SUMS` file on the same page, and the release notes on [GitHub](https://github.com/inhandnet/Core67/releases) list them as well. Which firmware, SDK and image versions belong together is on the [Version map page](https://developer.inhand.com/docs/core67/resource-download/version-map/). If you also need the plain eMMC image `Core67-BURN-V1.0.0-20261225.img.xz`, click **Release notes and all assets** on the resource download page and download it from the Assets section of the GitHub V1.0.0 release.

The released images are signed with the public TI `custMpk` development key. Use them for evaluation and development. Before you ship a product, build images with your own signing keys, as described in [Secure boot & signing keys](https://developer.inhand.com/docs/core67/low-level-development/secure-boot/).

### Check the download {#core67-getting-started-install-os--check-the-download}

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

### Write the image with Armbian Imager {#core67-getting-started-install-os--write-the-image-with-armbian-imager}

This is the recommended method. Download Armbian Imager from [imager.armbian.com](https://imager.armbian.com/) and install it. You also need a microSD card reader on your computer.

**1.** Open Armbian Imager and click **Use Custom Image** at the lower left. Select the image file that you downloaded, then click **Open**.

![Armbian Imager: select Use Custom Image and pick the image file](images/armbian-imager-1-select-the-image-3a95.webp)

**2.** In the list of storage devices, select your microSD card. Check its name and size, so that you do not erase another drive.

![Armbian Imager: select the microSD card](images/armbian-imager-2-select-the-card-d43a.webp)

**3.** Check the summary under **Confirm Selection**, then click **Erase & Flash**. Keep the card connected while the image is written and verified. When **Flash complete!** appears, click **Done**.

![Armbian Imager: write the image and wait for completion](images/armbian-imager-3-write-the-card-94fb.webp)

**4.** Remove the card from the reader.

### Write the image from the Linux command line {#core67-getting-started-install-os--write-the-image-from-the-linux-command-line}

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

### Optional: change the settings on the card {#core67-getting-started-install-os--optional-change-the-settings-on-the-card}

After writing, insert the card again and open the `SDFLASH` drive on your computer. Edit the existing `sysconfig.txt` with a text editor. It holds the user name, password, SSH public key, host name and time zone. Keep the file name and safely eject the card.

The installer copies the file to the new system, and the system deletes it after the first boot. The card keeps its own copy, so delete the password from the card before you store it or pass it on.

If the file contains a mistake, the default settings apply, and the message about the mistake appears only on the serial console.

### Install on the board {#core67-getting-started-install-os--install-on-the-board}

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

### Check the result {#core67-getting-started-install-os--check-the-result}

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

On a new installation you see `Booted from: rootfs.0 (A)` with slot A at `boot status: good`; slot B stays empty until the first update. The full output and what it means are in [System updates](https://developer.inhand.com/docs/core67/system-configuration/system-updates/#check-the-active-version).

### If the installation fails {#core67-getting-started-install-os--if-the-installation-fails}

| What you see | What to do |
| --- | --- |
| The board boots the old system and never mentions the flasher | The board already runs this A/B system, so check that the card is fully inserted and holds the SDFLASH image written from the downloaded file. Look for `startup: SDFLASH card; starting the flasher` in the serial output. If the eMMC runs other firmware whose loader does not check the SD card, force the SD boot as described in [Install on the board](#core67-getting-started-install-os--install-on-the-board). |
| `SDFLASH card not used` in the serial output | The installer signature was rejected and the board continued from eMMC. Write the card again with the downloaded image. |
| The board restarts on its own during the install | When the board started from the SD card and the flasher failed to boot, U-Boot waits 30 seconds and restarts the board. Check that the card holds the image written from the downloaded file, and start again from [Install on the board](#core67-getting-started-install-os--install-on-the-board). |
| The install stops before the `done:` line | Keep the power on and leave the card in while `SDFLASH ...` messages are running. If the board lost power, start again from [Install on the board](#core67-getting-started-install-os--install-on-the-board). |
| No output on the serial console | Check the 12 V supply, the crossed RX and TX wires, the GND wire, and the 115200 8N1 settings. If the loader in the eMMC stops before it checks the SD card, the console may stay silent even with the card inserted; see the note in [Install on the board](#core67-getting-started-install-os--install-on-the-board) and contact support for the SD recovery procedure. |
| The new system does not start after the restart | Leave the SDFLASH card out of the socket and power cycle the board. An installer card left in erases the eMMC at the next start. |

## First boot {#core67-getting-started-first-boot}

This page takes you through the first boot of the Core67-EVK: connect the board, log in for the first time and set your own password. You need the items listed in [Preparation](#core67-getting-started-preparation): the kit, a 12 V power supply, a USB to serial adapter with jumper wires, an Ethernet cable and a computer. If the board has no system installed, follow [Install the OS](#core67-getting-started-install-os) first.

### Connect the board {#core67-getting-started-first-boot--connect-the-board}

Keep the power disconnected. Connect the adapter to the 3-pin header J4 on the EVM. The header is marked RX, TX and GND. The data wires cross:

| J4 on the board | Adapter |
| --- | --- |
| RX (pin 1) | TX |
| TX (pin 2) | RX |
| GND (pin 3) | GND |

![Wiring the 3.3 V USB-UART adapter to the debug UART J4 on the Core67-EVM](images/core67-j4-crossed-d0af.webp)


Open a serial terminal on the adapter at 115200 baud, 8N1, no flow control. The system console is `ttyS2`. How to install and use a terminal program is in [Serial console](https://developer.inhand.com/docs/core67/low-level-development/serial-console/#open-a-terminal).

Connect your Ethernet cable to the gigabit RJ45 port J8. Linux names this port `end0` and it gets an address with DHCP. The module's second Ethernet port is a switch with five RJ45 sockets (J9, J10); it has the fixed address `192.168.4.100` for a direct cable to your computer.

### Power on {#core67-getting-started-first-boot--power-on}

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

### Set the first password {#core67-getting-started-first-boot--set-the-first-password}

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


### Log in {#core67-getting-started-first-boot--log-in}

#### On the serial console {#core67-getting-started-first-boot--on-the-serial-console}

At the `core67 login:` prompt, enter `debian` and your password. You get a shell as `debian@core67`. The first time, the password change above happens before you get the shell.

#### With SSH {#core67-getting-started-first-boot--with-ssh}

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

#### Without a router {#core67-getting-started-first-boot--without-a-router}

Connect the second Ethernet port (J9 or J10) directly to your computer, set the computer to an unused address in the same network as `192.168.4.100`, then run:

```bash
ssh debian@192.168.4.100
```

### Check your setup {#core67-getting-started-first-boot--check-your-setup}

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

### If something goes wrong {#core67-getting-started-first-boot--if-something-goes-wrong}

| What you see | What to do |
| --- | --- |
| No text in the serial terminal | Check the 12 V supply, the crossed RX and TX wires, the GND wire, and the 115200 8N1 settings. |
| Text appears but you cannot type | Connect adapter TX to board RX, and turn off flow control. |
| The system asks for the current password again | Enter the initial password shown in [First boot](https://developer.inhand.com/docs/core67/getting-started/first-boot/#set-the-first-password) the second time, then set your new password. |
| The new password is rejected | Use at least 12 characters from three of these classes: lowercase letters, uppercase letters, digits and symbols. |
| SSH closes right after the password change | This is expected. Connect again and log in with the new password. |
| SSH cannot connect at all | Check the IP address of `end0`, or use the fixed address `192.168.4.100` on the second Ethernet port. |
| `RTC lost power, using firmware build time until synchronized` in the boot messages | Wait for network time after power loss. The EVM real-time clock has no backup battery. |

## Next steps {#core67-getting-started-next-steps}

Your Core67-EVK now boots Debian 13 and you can log in. Pick the task that matches your project next.

### Choose your next task {#core67-getting-started-next-steps--choose-your-next-task}

| I want to… | Start here |
| --- | --- |
| Configure Ethernet, Wi-Fi or cellular | [Network](https://developer.inhand.com/docs/core67/core-os/network/) — the first Ethernet port uses DHCP by default, the second port (the switch on J9 and J10) has the fixed address 192.168.4.100/24. |
| Use a display, camera or headset | [Display & audio](https://developer.inhand.com/docs/core67/core-os/display-and-audio/) — the default software drives a 1024 x 600 panel on the LVDS connector J5. |
| Run the application in a container | [Containers](https://developer.inhand.com/docs/core67/application-deployment/containers/) — the system ships with Docker. |
| Use the CAN, RS-485, GPIO and other connectors | [GPIO & peripherals](https://developer.inhand.com/docs/core67/application-development/gpio-and-peripherals/) — check connector locations and pinouts before wiring. |
| Read the full module specification | [Overview & specifications](https://developer.inhand.com/docs/core67/hardware-development/overview/) — processor, memory, interfaces and connector details of the Core67 module. |
| Build firmware from the SDK | [Build from source](https://developer.inhand.com/docs/core67/low-level-development/build-from-source/) — build boot firmware, the Linux kernel and the system images. |
| Run firmware on the real-time cores | [Real-time cores](https://developer.inhand.com/docs/core67/real-time-cores/overview/) — the AM6734 has three Cortex-R5F cores, two of them for user firmware. |
| Design a carrier board for the module | [Hardware development](https://developer.inhand.com/docs/core67/hardware-development/) — start with the overview, then the interface and mechanical pages. |

### Check the version you run {#core67-getting-started-next-steps--check-the-version-you-run}

Before you plan updates or builds, check what the board runs. `cat /etc/som-release` shows the firmware version and layout. Compare with the [Version map](https://developer.inhand.com/docs/core67/resource-download/version-map/) to see which firmware, SDK and image versions belong together.

### Get help {#core67-getting-started-next-steps--get-help}

- For common questions, see the [FAQ](https://developer.inhand.com/docs/core67/faq/).
- For which firmware, SDK and image versions belong to a release, see the [Version map](https://developer.inhand.com/docs/core67/resource-download/version-map/).
- When you contact support, include the firmware version, what you did, the expected result and the relevant part of the serial console output. Remove passwords and private network details from anything you share.
