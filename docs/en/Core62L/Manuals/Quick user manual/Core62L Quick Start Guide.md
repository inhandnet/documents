# Core62L Quick Start Guide {#core62l-document}

Core62L · Core62L-EVM · Firmware V1.0.1 · Document revision V1.0

[Core62L User Manual](../User%20manual/Core62L_User%20manual_V1.0.md)

## Getting started {#core62l-getting-started}

This section takes you from an unopened Core62L-EVK to a running system: prepare the hardware, install Debian 13 on the eMMC, set the first password and log in. Follow the pages in order.

- [Preparation](#core62l-getting-started-preparation)
- [Install the OS](#core62l-getting-started-install-os)
- [First boot](#core62l-getting-started-first-boot)
- [Next steps](#core62l-getting-started-next-steps)

## Preparation {#core62l-getting-started-preparation}

This page lists what you need before you set up the Core62L-EVK. The kit contains the Core62L module mounted on the Core62L-EVM evaluation board.

### Required items {#core62l-getting-started-preparation--required-items}

| Item | Notes |
| --- | --- |
| Core62L-EVK | Core62L module on the Core62L-EVM evaluation board |
| 12 V DC power supply | With a plug that fits the DC jack J5 on the EVM |
| USB to serial adapter | With 3.3 V signals. Do not use an RS-232 adapter or 5 V signals. |
| Three jumper wires | For the serial console connection |
| Ethernet cable | And a router that assigns addresses with DHCP |
| Computer | With a serial terminal and an SSH client |
| microSD card | Only needed to install or restore the operating system. See [Choosing a card](#core62l-getting-started-preparation--choosing-a-card). |

### Connections and access {#core62l-getting-started-preparation--connections-and-access}

The board sets itself up on the first boot, without a serial console and without a restart. The initial account is `debian` with the password shown in [First boot](https://developer.inhand.com/docs/core62l/getting-started/first-boot/#set-the-first-password). At the first login the system makes you set a new password. See [First boot](#core62l-getting-started-first-boot).

| Method | When | Notes |
| --- | --- | --- |
| Serial console | Recommended. Shows the installer and boot messages. Not needed if you log in over SSH. | USB to serial adapter on the 3-pin header J3. 115200 baud, 8 data bits, no parity, 1 stop bit (8N1), no flow control. For wiring, see [First boot](#core62l-getting-started-first-boot). |
| SSH | Available from the first login (log in with the initial password and change it when prompted) | `debian` is the user name. The first Ethernet port gets an address with DHCP. The second port has the fixed address `192.168.4.100` for a direct cable to your computer. |

### Optional accessories {#core62l-getting-started-preparation--optional-accessories}

Prepare these only if you need their functions.

| Accessory | Notes |
| --- | --- |
| RTC battery | CR1220 for the battery holder. Keeps the real-time clock running while the board is powered off. |
| Display | LVDS panel with a 40-pin FPC connection on J11. The EVM supports 1024 x 600 with I2C touch. |
| Headset | 3.5 mm headset jack J12, TLV320AIC3106 audio codec |
| USB device | USB 2.0 Type-A host port J16 |
| Wi-Fi antenna | For the Wi-Fi and Bluetooth module. Connect it to the RF connector J21 on the EVM with the cable to CON1. Without an antenna the module may find no network. See [Network](https://developer.inhand.com/docs/core62l/core-os/network/). |
| Cellular antenna and SIM | For a 4G modem in the Mini PCIe socket. The antenna connects to the RF connector J22; the SIM card goes into the micro SIM slot U35. See [Network](https://developer.inhand.com/docs/core62l/core-os/network/). |

### Choosing a card {#core62l-getting-started-preparation--choosing-a-card}

You need a microSD card only to install or restore the operating system, following [Install the OS](#core62l-getting-started-install-os).

Any card with 1 GB or more of capacity is large enough. The installer image decompresses to 228 MiB.

Writing the installer image erases the whole card, including files you stored on it before. Back up anything you need first. You do not need to format the card; the writing step replaces everything on it.

## Install the OS {#core62l-getting-started-install-os}

The Core62L stores its system on the 8 GB eMMC. To install or restore the system, you write the SDFLASH installer to a microSD card and start the board with that card. The installer writes the Debian 13 image to the eMMC.

!!! warning "Warning"

    Writing the image erases the whole microSD card. An SDFLASH card also erases the eMMC user area, without a prompt, whenever the board starts with the card inserted. Back up your data before you continue, and store finished installer cards safely.


### Download the image {#core62l-getting-started-install-os--download-the-image}

Download `Core62L-SDFLASH-V1.0.1-20261225.img.xz` from the [resource download page](https://developer.inhand.com/docs/core62l/resource-download/). The checksums are in the `SHA256SUMS` file on the same page. Which firmware, SDK and image versions belong together is on the [Version map page](https://developer.inhand.com/docs/core62l/resource-download/version-map/). V1.0.1 (2026-12-25) adds exFAT support and fixes an access audit issue.

The download page lists the SDFLASH image and the `SHA256SUMS` file directly. The SD card installation needs only the SDFLASH image. If you need the separate eMMC image `Core62L-BURN-V1.0.1-20261225.img.xz` for other flashing methods, click **Release notes and all assets** on the download page and download it from the Assets of the GitHub V1.0.1 Release. You do not need it for the SD card installation.

The released images are signed with the public development key from the chip maker. Use them for evaluation and development. Before you ship a product, build images with your own signing keys, as described in [Secure boot & signing keys](https://developer.inhand.com/docs/core62l/low-level-development/secure-boot/).

### Check the download {#core62l-getting-started-install-os--check-the-download}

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

### Write the image with Armbian Imager {#core62l-getting-started-install-os--write-the-image-with-armbian-imager}

This is the recommended method. Download Armbian Imager from [imager.armbian.com](https://imager.armbian.com/) and install it. You also need a microSD card reader on your computer.

**1.** Open Armbian Imager and click **Use Custom Image** at the lower left. Select the image file that you downloaded, then click **Open**.

![Armbian Imager: select Use Custom Image and pick the image file](images/armbian-imager-1-select-the-image-c651.webp)

**2.** In the list of storage devices, select your microSD card. Check its name and size, so that you do not erase another drive.

![Armbian Imager: select the microSD card](images/armbian-imager-2-select-the-card-c2f1.webp)

**3.** Check the summary under **Confirm Selection**, then click **Erase & Flash**. Keep the card connected while the image is written and verified. When **Flash complete!** appears, click **Done**.

![Armbian Imager: write the image and wait for completion](images/armbian-imager-3-write-the-card-7f72.webp)

**4.** Remove the card from the reader.

### Write the image from the Linux command line {#core62l-getting-started-install-os--write-the-image-from-the-linux-command-line}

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

### Optional: change the settings on the card {#core62l-getting-started-install-os--optional-change-the-settings-on-the-card}

The card already contains a `sysconfig.txt` file in its top folder. After writing, insert the card again, open the `SDFLASH` drive on your computer, and edit the existing `sysconfig.txt` with a text editor. Keep the file name and safely eject the card.

Entries you can set: `user_name`, `user_password`, `user_ssh_key` (one OpenSSH public key), `hostname` and `timezone`. The file contains an example for each entry.

The installer copies the file to the new system, and the system deletes it after the first boot. The card keeps its own copy, so delete the password from the card before you store it or pass it on.

If the file contains a mistake, the whole file is ignored and the default settings apply. The message about the mistake appears only on the serial console.

### Install on the board {#core62l-getting-started-install-os--install-on-the-board}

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

#### Force a boot from the SD card {#core62l-getting-started-install-os--force-a-boot-from-the-sd-card}

Use this method only when the eMMC runs other firmware whose loader does not check the SD card, or after you have replaced the signing keys. An empty eMMC starts from the installer card on its own and does not need the jumper.

**1.** Disconnect the 12 V power supply.
**2.** On the 2 x 20 header J10, place a jumper on the pair marked B9, the 15th pair (pins 29 and 30). Leave the other jumpers in place.
**3.** Insert the SDFLASH card and reconnect the power. The serial console shows `Trying to boot from MMC2`, then `startup: boot medium SD card (mmc1)` and `startup: SDFLASH card; starting the flasher`.
**4.** Wait for the `done:` line as described above, then disconnect the power **before** you remove the card and the jumper.
**5.** Reconnect the power. The board starts from the eMMC with the new system.

### Check the result {#core62l-getting-started-install-os--check-the-result}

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

On a new installation you should see `Booted from: rootfs.0 (A)` with slot A `good`. What the full output means, including why slot B shows `bad`, is explained in [System updates](https://developer.inhand.com/docs/core62l/system-configuration/system-updates/).

### If the installation fails {#core62l-getting-started-install-os--if-the-installation-fails}

| What you see | What to do |
| --- | --- |
| The board boots the old system and never mentions the flasher | If the board already runs this A/B system, check that the card is fully inserted and holds the SDFLASH image. Look for `startup: SDFLASH card; starting the flasher` in the serial output. If the eMMC runs other firmware whose loader does not check the SD card, follow [Force a boot from the SD card](#core62l-getting-started-install-os--force-a-boot-from-the-sd-card). |
| `SDFLASH card not used` in the serial output | The installer signature was rejected and the board continued from eMMC. Write the card again with the downloaded image. |
| The install stops with a line containing `FAILED:` | Read the text after `FAILED:`; it says what to do next. If the failure happened before the erase started, the eMMC is unchanged and you can try again. If it happened after the erase, the eMMC is already wiped; write the image to another good card and start again. |
| The install stops before `done:` without a `FAILED:` line | Keep the power on. If the board lost power, start again from [Install on the board](#core62l-getting-started-install-os--install-on-the-board). |
| No output on the serial console | Check the 12 V supply, the crossed RX and TX wires, the GND wire, and 115200 8N1 settings. |
| The new system does not start after the restart | Leave the SDFLASH card out of the socket and power cycle the board. An installer card left in erases the eMMC at the next start. |

## First boot {#core62l-getting-started-first-boot}

This page takes you through the first boot of the Core62L-EVK: connect the board, log in for the first time and set your own password. You need the items listed in [Preparation](#core62l-getting-started-preparation): the kit, a 12 V power supply, a USB to serial adapter with jumper wires, an Ethernet cable and a computer. If the board has no system installed, follow [Install the OS](#core62l-getting-started-install-os) first.

### Connect the board {#core62l-getting-started-first-boot--connect-the-board}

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

### Power on {#core62l-getting-started-first-boot--power-on}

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

### Set the first password {#core62l-getting-started-first-boot--set-the-first-password}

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


### Log in {#core62l-getting-started-first-boot--log-in}

#### On the serial console {#core62l-getting-started-first-boot--on-the-serial-console}

At the `core62l login:` prompt, enter `debian` and your password. You get a shell as `debian@core62l`. The first time, the password change above happens before you get the shell.

#### With SSH {#core62l-getting-started-first-boot--with-ssh}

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

#### Without a router {#core62l-getting-started-first-boot--without-a-router}

The second Ethernet port has the fixed address `192.168.4.100/24`. Connect it directly to your computer, set the computer to `192.168.4.10` with netmask `255.255.255.0`, then run:

```bash
ssh debian@192.168.4.100
```

### Check your setup {#core62l-getting-started-first-boot--check-your-setup}

Check the firmware version:

**On the board**

```bash
cat /etc/som-release
```

On V1.0.0 it reports `SOM_VERSION=V1.0.0`. The full output is in [Using Core OS](https://developer.inhand.com/docs/core62l/core-os/using-core-os/#identify-the-software).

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

On a new installation this shows `Booted from: rootfs.0 (A)` with slot A `good`. What the output means, including why slot B shows `bad` on a new board, is explained in [System updates](https://developer.inhand.com/docs/core62l/system-configuration/system-updates/).

For more status commands and the full outputs, see [Board checks](https://developer.inhand.com/docs/core62l/low-level-development/board-checks/).

### If something goes wrong {#core62l-getting-started-first-boot--if-something-goes-wrong}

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

### Next steps {#core62l-getting-started-first-boot--next-steps}

- Try the board connectors with the [hardware interfaces guide](https://developer.inhand.com/docs/core62l/hardware-development/hardware-interfaces/).
- Configure the network in [Network](https://developer.inhand.com/docs/core62l/core-os/network/).
- Build your own image with the [Core62L SDK](https://github.com/inhandnet/Core62L).

## Next steps {#core62l-getting-started-next-steps}

Your Core62L-EVK now boots Debian 13 and you can log in. Pick the task that matches your project next.

### Choose your next task {#core62l-getting-started-next-steps--choose-your-next-task}

| I want to… | Start here |
| --- | --- |
| Configure Ethernet, Wi-Fi or cellular | [Network](https://developer.inhand.com/docs/core62l/core-os/network/) — the first Ethernet port uses DHCP by default, the second port has the fixed address 192.168.4.100/24. |
| Try the board connectors | [Hardware interfaces](https://developer.inhand.com/docs/core62l/hardware-development/hardware-interfaces/) — check connector locations, pinouts and signal voltages before wiring. |
| Read the full module specification | [Overview & specifications](https://developer.inhand.com/docs/core62l/hardware-development/overview/) — processor, memory, interfaces and connector details of the Core62L module. |
| Run the application in a container | [Containers](https://developer.inhand.com/docs/core62l/application-deployment/containers/) — the system ships with Docker support. |
| Install the SDK on your computer | [Get the SDK](https://developer.inhand.com/docs/core62l/low-level-development/get-the-sdk/) — repository, host requirements and downloads for the build environment. |
| Compile the firmware from source | [Build from source](https://developer.inhand.com/docs/core62l/low-level-development/build-from-source/) — build boot firmware, the Linux kernel and the system images. |
| Design a carrier board for the module | [Hardware development](https://developer.inhand.com/docs/core62l/hardware-development/) — start with the overview, then the interface and mechanical pages. |

### Check the version you run {#core62l-getting-started-next-steps--check-the-version-you-run}

Before you plan updates or builds, check what the board runs. `cat /etc/som-release` shows the firmware version, and `uname -r` shows the kernel. Compare with the [Version map](https://developer.inhand.com/docs/core62l/resource-download/version-map/) to see which firmware, SDK and image versions belong together.

### Get help {#core62l-getting-started-next-steps--get-help}

- For common questions, see the [FAQ](https://developer.inhand.com/docs/core62l/faq/).
- For which firmware, SDK and image versions belong to a release, see the [Version map](https://developer.inhand.com/docs/core62l/resource-download/version-map/).
- When you contact support, include the firmware version, what you did, the expected result and the relevant part of the serial console output. Remove passwords and private network details from anything you share.
