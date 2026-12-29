# Mo 62A User Manual {#mo-62a}

Everything for the Mo 62A, from first boot to production. Accessory guides, ecosystem partners and security reports are in the [documentation home](https://developer.inhand.com/).

- [Getting started](#getting-started) — 5 items
- [Mo OS](#mo-os) — 5 items
- [System configuration](#system-configuration) — 4 items
- [Application deployment](#application-deployment) — 3 items
- [Application development](#application-development) — 4 items
- [Real-time cores (R5F)](#real-time-cores) — 6 items
- [Hardware development](#hardware-development) — 6 items
- [Compliance](#compliance) — 4 items
- [Low-level development](#low-level-development) — 5 items
- [Other systems](#other-systems) — 2 items
- [Accessories](#accessories) — 2 items
- [FAQ](#faq) — 1 item
- [Resource download](#resource-download) — 2 items

## Getting started with the Mo 62A {#getting-started}

Prepare the Mo 62A, install Mo OS, log in and run the first AI demo.

- [Preparation](#getting-started-preparation) — Mo 62A: Power, SD card, cables and optional accessories.
- [Install the OS](#getting-started-install-os) — Mo 62A: Write the Debian image to a microSD card.
- [First boot](#getting-started-first-boot) — Mo 62A: Connect the board, power on, log in and check your setup.
- [Run your first NPU demo](#getting-started-first-npu-demo) — Run IMX219 or sample-video object detection on Mo62A, choose a model and backend, and understand the HDMI results.
- [Next steps](#getting-started-next-steps) — Choose your next Mo62A task: explore AI models, develop an application, configure networking or connect hardware.

### Preparation {#getting-started-preparation}

#### Required items {#getting-started-preparation--required-items}

To set up your Mo62A, prepare the following four items.

| Item | Notes |
| --- | --- |
| USB-C power supply | 5 V / 5 A recommended. Any brand meeting the board's power requirements can be used. |
| Computer | Windows, macOS or Linux, to write the SD card |
| microSD card | 32 GB or larger recommended; 16 GB minimum for Mo62A OS images, unless the selected release specifies a higher requirement. Choose a UHS-I card rated Class 10 / U1 or higher. |
| microSD card reader | A built-in slot or USB reader compatible with your card, for writing the OS image |

#### Connection and access {#getting-started-preparation--connection-and-access}

Choose an access method and prepare the equipment for it. You do not need all three setups: Ethernet provides network access, debug UART provides a serial console, and a monitor with a keyboard and mouse provides local desktop access.

| Method | Notes |
| --- | --- |
| Ethernet | An Ethernet cable and a network connection between your computer and Mo62A, for remote access such as SSH once networking is configured |
| Debug UART | A compatible USB-to-UART adapter cable for the board's debug connector, plus a serial terminal on your computer. For wiring and settings, see “[Serial console](#low-level-development-serial-console)”. |
| Local desktop | A micro HDMI-to-HDMI cable, an HDMI monitor or TV, and a USB keyboard and mouse |

#### Optional accessories {#getting-started-preparation--optional-accessories}

Prepare these accessories only if you need their functions.

| Item | Notes |
| --- | --- |
| Cooling fan | A compatible 4-pin, 5 V PWM fan for additional cooling |
| RTC backup battery | A compatible battery for retaining the real-time clock while the board is powered off |
| Headphones / headset | The 3.5 mm audio jack supports audio output and microphone input. Use a compatible headset with a microphone for both. |
| CSI camera | A compatible MIPI CSI-2 camera, such as IMX219, with a suitable ribbon cable for camera and AI examples |
| Wi-Fi antenna | A compatible antenna with a U.FL connector, for Wi-Fi use |

#### Choosing a microSD card {#getting-started-preparation--choosing-a-microsd-card}

Use a **32 GB or larger** microSD card to leave room for system updates, applications, AI models and your own files. No particular brand is required.

A **16 GB** card is the minimum capacity for Mo62A OS images unless the selected release specifies a higher requirement. Image sizes can change between releases, so check the requirements for the version you download. The card must hold the entire uncompressed image, not just the downloaded `.xz` or `.zip` file. Card capacities use decimal GB; image sizes may use binary GiB.

For general use, we recommend a **UHS-I** card rated **Class 10 / U1 or higher**. UHS-I identifies the bus interface; Class 10 and U1 identify speed classes, not card capacity. These are selection recommendations, not a guarantee of a particular transfer speed on Mo62A. See the [SD Association's speed-class guide](https://www.sdcard.org/developers/sd-standard-overview/speed-class/) for the markings used on cards.

An **A1-rated** card is a useful choice for an OS and applications because its rating includes random-access performance. A2 is not required; its additional performance depends on host support, so an A2 label alone does not guarantee better performance on Mo62A. See [Application Performance Class](https://www.sdcard.org/developers/sd-standard-overview/application-performance-class/).

Prepare a compatible microSD card reader for your computer. Back up any files you need from the card: writing the OS image replaces its partition table and erases existing data. You do not need to format the card manually before writing the complete image. Follow [Install the OS](#getting-started-install-os) for the installation steps.

### Install the OS {#getting-started-install-os}

Mo boards boot from a microSD card. You write the OS image to the card on your computer, then put the card in the board.

!!! warning "warning"
    Writing the image erases everything on the card.

#### 1. Download the image {#getting-started-install-os--1-download-the-image}

Download the [selected Mo62A OS image](https://github.com/inhandnet/Mo62A/releases/download/V1.1.3/mo62a-trixie-xfce-V1.1.3.img.xz) (or [view all releases](https://github.com/inhandnet/Mo62A/releases)).

!!! note "note"
    Please also download the corresponding [SHA256SUMS](https://github.com/inhandnet/Mo62A/releases/download/V1.1.3/SHA256SUMS) file to verify the image.

**Check the signature (V1.1.3 and later).** Each release also contains `IMAGE.sha256`, a one-line SHA-256 of the image, and its OpenPGP signature `IMAGE.sha256.sig`, made with the **InHand Mo62A Firmware Release Signing Key** (Ed25519, fingerprint `C8DF F666 B62E D518 696B CCE6 E8C8 421A 061C 3C72`, valid until 2029-11-29). The signature shows that the image was published by InHand and has not been changed since. On a Linux computer with `gpgv` and `sha256sum`:

1. Download [`verify-image`](https://github.com/inhandnet/Mo62A/blob/HEAD/scripts/security/verify-image) and the public key [`mo62a-release-signing-key.gpg`](https://github.com/inhandnet/Mo62A/blob/HEAD/scripts/security/mo62a-release-signing-key.gpg) from the Mo62A repository. Check that the key's fingerprint matches the one above, for example with `gpg --show-keys --with-fingerprint mo62a-release-signing-key.gpg`.

2. Put the image, its `.sha256` and `.sha256.sig` files from the [release page](https://github.com/inhandnet/Mo62A/releases) in one directory and run:

    ```bash
    chmod +x verify-image
    ./verify-image mo62a-release-signing-key.gpg mo62a-trixie-xfce-V1.1.3.img.xz
    ```

    Write the image only if the output contains `Good signature from "InHand Mo62A Firmware Release Signing Key"` and ends with the image name followed by `OK`.

#### 2. Write the image with Armbian Imager {#getting-started-install-os--2-write-the-image-with-armbian-imager}

The steps below use Armbian Imager. Other image writers, such as [balenaEtcher](https://etcher.balena.io/), also work.

1. Download and install [Armbian Imager](https://imager.armbian.com/) (choose the version for your operating system: Windows, macOS or Linux).

    [![Downloading and installing Armbian Imager on Windows](images/mo62a-manual-1e036888a2c2ef71.gif)](images/mo62a-manual-aeeb12a93904a279.png)

2. Click **Use Custom Image**, select the downloaded OS image, then click **Open**.

    [![Armbian Imager: click Use Custom Image, select the Mo62A OS image, and click Open](images/mo62a-manual-9661cf5c48fb7567.gif)](images/mo62a-manual-af32bb451f3ab2bf.png)

3. Insert the microSD card into a card reader and connect the reader to your computer. In **Storage**, select your microSD card. Check the device name and capacity to make sure you choose the correct card.

    [![Armbian Imager: select the microSD card and review Confirm Selection](images/mo62a-manual-70563c6fc88b27bf.gif)](images/mo62a-manual-b29ce975e07b35c7.png)

4. Click **Erase & Flash**. Keep the card reader connected while the image is decompressed, written and verified. When **Flash complete!** appears, click **Done**.

    [![Armbian Imager: write and verify the microSD card, then click Done](images/mo62a-manual-d4dd13cee1c699e3.gif)](images/mo62a-manual-8f0d1a546499ae01.png)

5. Remove the card safely.

#### 3. Pre-configure the board {#getting-started-install-os--3-pre-configure-the-board}

From V1.1.3 the image has no default password. Set the password for your login account in `sysconfig.txt` before the first boot. You can set the host name, Wi-Fi and other options in the same file.

!!! warning "Set a password or use the serial console"
    If `user_password` is not set, the first boot stops before the network starts and asks for a password on the [debug serial console](#low-level-development-serial-console) (115200 baud, 8N1). SSH and the HDMI display cannot be used for this step, so without a USB-to-UART adapter the board cannot finish its first boot.

1. Open the microSD card's **BOOT** drive on your computer after writing the image. If you have already ejected the card reader, reconnect it. Do not power on the board yet.

    ![Windows File Explorer showing sysconfig.txt selected on the BOOT drive](images/mo62a-manual-2629867c51319014.png)

2. Open the existing `sysconfig.txt` file in a plain-text editor. In the file supplied with V1.1.3, the login section reads:

    **`BOOT/sysconfig.txt — login section as supplied`**

    ```ini
    # ---- Login user (created with sudo access) --------------------------------
    # Set a strong password here before powering on, or set it on the serial
    # console (115200 8N1). Networking starts after enrollment and reboot.
    user_name=debian
    #user_password=
    #user_realname=MO-62A User
    ```

    Change the values you need and remove the leading `#` to enable a commented-out setting. Use `key=value` without quotation marks. Edit existing entries rather than adding duplicates; leave settings you do not need commented out.

    **Login and hostname**

    Set your username, password and hostname:

    **`BOOT/sysconfig.txt — login and hostname`**

    ```ini
    user_name=alice
    user_password=REPLACE_WITH_YOUR_VALUE
    hostname=mo62a-lab
    ```

    The password needs at least 12 characters from at least three of these classes: lowercase letters, uppercase letters, digits and other characters. It may not contain more than three identical characters in a row, and common dictionary words are rejected. If the password in the file is rejected, the first boot asks for a new one on the serial console.

    **Wi-Fi (optional)**

    To connect to Wi-Fi on the first boot, also enable these settings. Replace the network name and password with your Wi-Fi credentials, and set `wifi_country` to the two-letter code for the country where you will use the board:

    **`BOOT/sysconfig.txt — Wi-Fi`**

    ```ini
    wifi_ssid=YourNetworkName
    wifi_password=REPLACE_WITH_YOUR_VALUE
    wifi_country=US
    ```

    If you use Ethernet with DHCP, no network settings need to be changed in this file. To log in with an SSH key, put one complete OpenSSH public key line in `user_ssh_key`; URLs are not accepted. For a static Ethernet IP address, timezone and other options, see the [sysconfig.txt reference](#system-configuration-sysconfig-reference).

3. Save the file as UTF-8 plain text without a BOM, keeping the name `sysconfig.txt` (not `sysconfig.txt.txt`). Safely eject the microSD card, then insert it into Mo62A and follow [First boot](#getting-started-first-boot) to connect and power on the board.

On the first boot the board sets the password, removes it from `sysconfig.txt`, creates its own SSH host keys and restarts. The network starts only after this restart; the board then applies the remaining settings and deletes `sysconfig.txt`. The file is not read on later boots. After logging in, check that your settings have taken effect; the file being deleted does not confirm that every setting was applied successfully.

To create an image from source, see [Build from source](#low-level-development-build-from-source).

### First boot {#getting-started-first-boot}

Before you begin, follow [Install the OS](#getting-started-install-os) to write the image to a microSD card. From V1.1.3 there is no default password: set yours in `sysconfig.txt` before powering on, as described in [Pre-configure the board](#getting-started-install-os--3-pre-configure-the-board), or connect the serial console to set it during the first boot.

#### 1. Connect the board {#getting-started-first-boot--1-connect-the-board}

Keep the USB-C power supply disconnected while inserting the card and connecting accessories.

1. Insert the microSD card containing the OS image into Mo62A.
2. Prepare one of the access methods below. You do not need all three.

| Access method | What to connect |
| --- | --- |
| Ethernet / SSH | Connect Mo62A to a router or switch on the same network as your computer. For the simplest setup, use a network with DHCP. If you already configured Wi-Fi in `sysconfig.txt`, you can use that network instead; attach a compatible Wi-Fi antenna before powering on. |
| Local desktop | Connect a micro HDMI-to-HDMI cable and an HDMI monitor or TV, plus a USB keyboard and mouse. Select the corresponding HDMI input on the display. |
| Serial console | Connect a compatible USB-to-UART adapter to the board's debug UART and your computer. See [Serial console](#low-level-development-serial-console) for connection details. |

The animation shows the connections for all three access methods. Use the accessories for your chosen method, and connect USB-C power last.

[![Mo62A connection sequence: microSD card, Micro HDMI, debug UART, Ethernet, USB keyboard, USB mouse, then USB-C power](images/mo62a-manual-5d3db84e244846ee.gif)](images/mo62a-manual-827c7c9487263b1c.png)

A camera and other optional peripherals are not required for the first boot. See [Preparation](#getting-started-preparation) for power and accessory requirements.

#### 2. Power on and wait {#getting-started-first-boot--2-power-on-and-wait}

Connect the USB-C power supply last to start the board.

The first boot starts with account setup, before the network is started:

- If `sysconfig.txt` contains `user_password`, the board sets that password, creates its SSH host keys and restarts by itself.
- Otherwise the serial console shows `Set password for USERNAME (12+ characters and 3 character classes).` followed by `New password:` and `Confirm password:`. Type the password twice; nothing is displayed while you type. The prompt repeats until a password is accepted, then the board restarts. SSH and the HDMI display cannot be used for this step.

During account setup the serial console also prints the fingerprint of the board's new ED25519 SSH host key. Each board creates its own host keys, so the fingerprint differs from board to board.

After the restart, the firmware runs initial setup: it installs bundled software packages, expands the root filesystem to use the available space on the microSD card, and processes `sysconfig.txt` if present. This can take longer than subsequent boots.

Wait until the board's status LED changes from solid red to blinking green. This indicates that the system has reached its normal running state, after the first-boot setup sequence has finished. The green LED's blink rate varies with CPU activity.

!!! note "note"
    Keep the power supply connected, leave the microSD card in place, and do not restart the board while initial setup is running. A display or login prompt may appear before the status LED starts blinking green.

Once the LED is blinking green, continue with your chosen login method below.

#### 3. Log in {#getting-started-first-boot--3-log-in}

Use the username from `sysconfig.txt` (`debian` if you did not change it) and the password you set during the first boot. The username `alice` in the previous page is an example, not a required account name.

Choose one of the three methods below. They all give you access to the same system; you do not need to log in through all three. Select a screenshot to open it at full size.

!!! note "Failed logins"
    Five wrong passwords within 15 minutes lock password login for that account for 10 minutes; login with an SSH key keeps working. See [Users & security settings](#mo-os-users-and-security--password-rules-and-lockout) for the password rules and how an administrator can unlock an account.

##### SSH {#getting-started-first-boot--ssh}

If SSH is not available yet, allow more time for the network connection to become ready and check that the board and your computer are connected to the same network.

The OS image includes mDNS discovery, which lets computers on the same local network find the board as `BOARD_HOSTNAME.local`. Use the hostname you set in `sysconfig.txt` in place of `BOARD_HOSTNAME`.

Open a terminal on your computer, such as PowerShell on Windows or Terminal on macOS or Linux, and connect with your configured username:

```bash
ssh YOUR_USERNAME@BOARD_HOSTNAME.local
```

Your computer and network must support mDNS for this name to resolve. Using a hostname without `.local` depends on your network's name resolution settings.

If the name does not resolve, use the board's IP address. Find it in your router's DHCP client list, or run `hostname` and `ip -br address` from a local desktop terminal or serial console to check the board's current name and addresses. If you configured a static address in `sysconfig.txt`, use that address instead:

```bash
ssh YOUR_USERNAME@BOARD_IP_ADDRESS
```

Replace `YOUR_USERNAME` and `BOARD_IP_ADDRESS` with your actual login name and board address. Enter your account password when prompted; password characters are not displayed. If you configured an SSH public key, use the matching private key on your computer.

On the first connection, SSH asks you to confirm the host key. Verify that the address and fingerprint belong to your board before accepting; if a serial console was connected during the first boot, compare the ED25519 fingerprint it showed.

After authentication, a shell prompt appears. Commands entered here run on Mo62A. To confirm the terminal and identify the running software, try:

```bash
tty
uname -r
cat /etc/os-release
```

The terminal output below shows an SSH login. The shell prompt is shortened to `$` to hide account and network details. Your software version may differ.

[![Authenticated SSH terminal on Mo62A showing a pseudo-terminal, kernel version and Debian OS release](images/mo62a-manual-f002c2ea1b838401.png)](images/mo62a-manual-f002c2ea1b838401.png)

If the connection fails, use the message to choose the next check:

| Message | What to check |
| --- | --- |
| Could not resolve hostname | Try the board's IP address and verify its current hostname from the desktop or serial console. |
| Connection timed out or No route to host | Check the Ethernet link, address and network connection between your computer and the board. |
| Connection refused | Confirm the address belongs to your board, then check `systemctl status ssh` from the desktop or serial console. |
| Permission denied | Check the username and password you set, or the SSH key used by your computer. After five wrong passwords, password login stays locked for 10 minutes. |

When you have finished, type `exit` to return to your computer's terminal. This closes the SSH session without shutting down Mo62A.

For direct Ethernet connections and more about hostname discovery, see [Network](#mo-os-network).

##### Local desktop {#getting-started-first-boot--local-desktop}

With the monitor, keyboard and mouse connected, select the monitor's HDMI input and wait for the graphical login screen. If your image logs in automatically, continue from the desktop.

Enter your configured username in the first field, enter your password in the password field, and select **Log In**. Check the keyboard layout and Caps Lock if authentication fails.

[![Mo62A HDMI login screen with empty username and password fields and a Log In button](images/mo62a-manual-0b9e19c6b283fe37.png)](images/mo62a-manual-0b9e19c6b283fe37.png)

After login, the XFCE desktop appears. Open **Applications → Terminal Emulator**, or use the terminal icon in the bottom panel. You can run `tty`, `uname -r` and `cat /etc/os-release` here, just as in an SSH session.

[![Mo62A XFCE desktop on HDMI with a local terminal showing the running kernel and Debian OS release](images/mo62a-manual-8dcb6eb25ff79a74.png)](images/mo62a-manual-8dcb6eb25ff79a74.png)

If the display stays blank, check the selected HDMI input and cable connection.

##### Serial console {#getting-started-first-boot--serial-console}

Connect the debug UART adapter to your computer. This method does not require an Ethernet connection or an HDMI display. For wiring and adapter requirements, see [Serial console](#low-level-development-serial-console).

Find the port assigned to the adapter: on Linux, check `/dev/serial/by-id/` or `/dev/ttyUSB*`; on Windows, check **Device Manager → Ports (COM & LPT)**. Open that port in your serial terminal with **115200 baud, 8 data bits, no parity, 1 stop bit, and no flow control**. Disable both hardware (RTS/CTS) and software (XON/XOFF) flow control.

For example, on a Linux computer with `minicom` installed:

```bash
minicom -D /dev/ttyUSB0 -b 115200 -8
```

Replace `/dev/ttyUSB0` with your adapter's actual device path. In minicom, press **Ctrl+A**, then **O**, open **Serial port setup**, and verify that **Hardware Flow Control** and **Software Flow Control** are both **No** before returning to the terminal.

On the first boot without `user_password` in `sysconfig.txt`, the password prompt described in [Power on and wait](#getting-started-first-boot--2-power-on-and-wait) appears here instead of `login:`. Press **Enter** if the board has already booted and the terminal is blank. At `login:`, enter your configured username; at `Password:`, enter your password. Password characters are not displayed. After the shell prompt appears, run `tty` to confirm the board-side console; this image uses `/dev/ttyS2`.

[![Live Debug UART session using ttyUSB0 at 115200 baud, 8N1 and no flow control, with the board reporting ttyS2](images/mo62a-manual-2e98bca57b8eb44c.png)](images/mo62a-manual-2e98bca57b8eb44c.png)

Unreadable characters usually indicate incorrect serial settings. If there is no response, check the selected port, flow control and wiring. Close other applications using the same serial port. On Linux, a permission error means your account needs access to the adapter device, commonly through the `dialout` group.

When finished, type `exit` to log out of the board. In minicom, press **Ctrl+A**, then **X**, and confirm to close the terminal and release the port.

#### 4. Check your setup {#getting-started-first-boot--4-check-your-setup}

Run these commands on Mo62A, using SSH, the desktop terminal or the serial console:

```bash
whoami
hostname
ip -br address
df -h /
```

Use the results to check each part of your setup:

| Command | What to verify |
| --- | --- |
| `whoami` | The login account matches the username you intended to configure. |
| `hostname` | The current hostname matches your `sysconfig.txt` setting. |
| `ip -br address` | The interface you are using has an address suitable for your network. A `169.254.x.x` address is link-local; it is not a router-assigned address. |
| `df -h /` | The root filesystem has free space and its capacity reflects the root partition after first-boot expansion. |

To compare the root filesystem with the card's partition layout, also run:

```bash
lsblk -o NAME,SIZE,TYPE,MOUNTPOINTS
```

[![Mo62A storage check showing a 29.7G microSD card, BOOT and swap partitions, and an expanded root filesystem](images/mo62a-manual-32e16aefad352e58.png)](images/mo62a-manual-32e16aefad352e58.png)

This example uses a nominal 32 GB microSD card. The card appears as about `29.7G`, while `df -h /` reports about `25G` for the root filesystem. BOOT, swap and filesystem overhead account for the difference. Your values depend on the card and image layout; compare the root filesystem with its partition, not with the compressed download size or the card's full advertised capacity.

The firmware deletes `sysconfig.txt` from the BOOT partition after processing it. Neither the file disappearing nor the green LED blinking confirms that every setup step succeeded; check the results above. If setup does not complete or a setting has not taken effect, inspect `/var/log/mo-62a-firstboot-install.log` and `/var/log/mo-62a-auto-config.log` on the board.

For Ethernet settings, Wi-Fi setup or Bluetooth / BLE, continue to [Network](#mo-os-network). That page covers the shared CON1 antenna connection, command-line and desktop configuration, and connection checks.

Next: [Run your first NPU demo](#getting-started-first-npu-demo).

### Run your first NPU demo {#getting-started-first-npu-demo}

Run live object detection with the pre-installed `edgeai-demo` launcher. An IMX219 camera supplies the video, a compiled YOLOX model detects common objects, and HDMI shows the annotated image and performance graphs. You do not need to train a model or install an AI development environment for this demo.

You can also [run the supplied sample videos](#getting-started-first-npu-demo--run-the-sample-video-no-camera-required) without a camera. Both paths run inference **on Mo62A**. The result screenshots and recording on this page use the video-file path; the camera connection and menu instructions are shown separately.

Mo62A's AI accelerator is the **C7x DSP with a Matrix Multiply Accelerator (MMA)**, TI's deep-learning accelerator. TIDL runs supported model operations on this hardware. Python and C/C++ are two application backends; choosing Python does not mean inference runs only on the CPU.

This page covers connecting the camera and running the first AI demonstration. For Bayer/NV12 formats, media topology, ISP tuning files and camera-to-JPEG development without inference, use [Camera & video](#application-development-camera-and-video). For the software stack and model development, continue to [AI development](#application-development-ai).

| Your starting point | Follow this path |
| --- | --- |
| IMX219 connected, ready to show a live scene | Start with [camera connection](#getting-started-first-npu-demo--1-connect-the-imx219-camera), then initialize and choose the model. |
| No camera, or a repeatable demonstration | Go directly to [sample-video setup](#getting-started-first-npu-demo--run-the-sample-video-no-camera-required). |
| Want to inspect the results first | Open the [scene recordings](#getting-started-first-npu-demo--actual-video-file-demonstration), then compare C/C++ and Python below them. |

#### Before you start {#getting-started-first-npu-demo--before-you-start}

Complete [First boot](#getting-started-first-boot), then have the following ready:

- A Mo62A installation that includes `edgeai-demo`, the compatible TIDL runtime and `/opt/model_zoo/`. This walkthrough used a V1.1.0 development installation; a version label alone does not establish the same software or video-decoder fixes.
- For live capture: a supported IMX219 CSI camera and a ribbon cable compatible with both connectors. These are not needed for the sample-video path.
- An HDMI monitor connected to the board and powered on. The launcher uses a 1920 × 1080 output canvas.
- An SSH or debug UART session to control the demo independently of HDMI.
- For live capture: a well-lit scene containing recognizable objects, such as a cup, bottle, keyboard or mouse. Remove any lens cover and keep the lens clear.

The current test board reports TI ONNX Runtime 1.23.0, GStreamer 1.26.2 and TI GStreamer plugins 0.7.0. See the [measured AI stack version map](#resource-download-version-map) for firmware/library hashes and the distinction between this development installation and a pristine release image. Do not install the x86 compiler environment on the board to run this demo.

!!! note "Save your desktop work"
    The demo uses HDMI directly and stops LightDM to release the display. This ends the current graphical desktop session. Save open work before starting, and run the commands below from SSH or debug UART. When the demo finishes, LightDM restarts and you may need to log into the desktop again.

#### 1. Connect the IMX219 camera {#getting-started-first-npu-demo--1-connect-the-imx219-camera}

If the board is running, shut it down with `sudo poweroff`, wait for shutdown to finish and disconnect USB-C power. Do not connect or remove the CSI ribbon while the board is powered.

1. Find the **CSI** connector beside the audio jack and Ethernet port. Gently lift its locking bar; do not pull the connector body off the board.
2. Insert the ribbon squarely into the connector, with the exposed contacts facing the board, as required by the connector shown here. Check the orientation at each end of your particular cable; its backing color alone does not identify the contact side.
3. Close the locking bar evenly. The ribbon should remain straight at the socket and should not pull free. Check the camera-end connector too.
4. Position the camera so its lens faces your test objects. Route the ribbon without a sharp crease or strain, then reconnect HDMI and power.

The animation isolates the camera connection and omits other cables. The ribbon is straightened for visibility; allow clearance above nearby connectors when routing the actual cable.

[![Fixed Mo62A board showing the CSI latch opening, the IMX219 ribbon being inserted and the latch closing](images/mo62a-manual-3141305f7743aaed.gif)](images/mo62a-manual-a3e53ba5194a5b31.png)

#### 2. Initialize and check the camera {#getting-started-first-npu-demo--2-initialize-and-check-the-camera}

After the board boots, log in through SSH or debug UART and run:

```bash
sudo init-imx219
```

This configures the IMX219 media pipeline, creates stable camera device links and writes the active camera configuration used by the launcher. Run it after boot before your first CSI demo; connecting the cable alone does not perform this initialization.

[![Actual IMX219 initialization detecting the sensor, configuring 1920 by 1080 RGGB capture and creating stable device links](images/mo62a-manual-136f5a374d999427.png)](images/mo62a-manual-136f5a374d999427.png)

Check what the launcher will use:

```bash
edgeai-demo status
```

For this camera, look for `CAMERA_ID=imx219`, `VIDEO=/dev/video-imx219-cam0` and `SUBDEV=/dev/v4l-imx219-subdev0`. The numbered nodes behind those links may differ between images. The status command reports configuration and discovered devices; the live image in step 4 confirms that useful camera frames reach the display.

[![edgeai-demo status showing the initialized IMX219 CSI configuration and no attached USB camera](images/mo62a-manual-2116c17582258da5.png)](images/mo62a-manual-2116c17582258da5.png)

The camera display name can vary between image revisions. Check `CAMERA_ID=imx219`, the device aliases and capture format rather than relying on the descriptive name alone.

#### 3. Choose a camera, model and backend {#getting-started-first-npu-demo--3-choose-a-camera-model-and-backend}

Start the interactive launcher:

```bash
edgeai-demo
```

**Choose the camera.** Enter `1` for **CSI (IMX219)**, or press Enter to accept that default. If it says the CSI camera is not initialized, cancel with Ctrl+C and complete step 2.

[![edgeai-demo camera menu offering CSI IMX219 and USB, with CSI as the default](images/mo62a-manual-f87ada89d7974cb5.png)](images/mo62a-manual-f87ada89d7974cb5.png)

**Choose the model.** For a first demonstration, select `ONR-OD-8220-yolox-s-lite-mmdet-coco-640x640`, the COCO general-object detector used in this walkthrough. Choose the `coco` variant, not the similarly named `widerface` model. It is number `3` in the image shown below. Check the displayed name before entering a number: indexes can change when the installed model set changes. Pressing Enter without a model selection cancels the launcher.

[![Actual installed models grouped by detection, segmentation, classification and pose, with YOLOX-S-Lite (8220) at index 3](images/mo62a-manual-6aca1291fa0af8dc.png)](images/mo62a-manual-6aca1291fa0af8dc.png)

**Choose the backend.** Enter `2` for **C/C++** to follow the main demonstration, or enter `1` / press Enter for **Python**. Both use the model's TIDL artifacts for acceleration. The application pipeline and post-processing implementation differ, so their overall frame rates need not be identical.

[![edgeai-demo backend selection after choosing YOLOX-S-Lite (8220), offering Python and C/C++](images/mo62a-manual-dd1e470a7b9c440a.png)](images/mo62a-manual-dd1e470a7b9c440a.png)

Authenticate if `sudo` requests your board login password. The launcher prints the selected camera, model and backend, stops the desktop, resets C7x and reinitializes the CSI camera before starting inference. Allow a few seconds for this transition; do not start a second demo at the same time.

##### Run the same selection directly {#getting-started-first-npu-demo--run-the-same-selection-directly}

After initialization, this command selects the same model without the menu:

```bash
edgeai-demo run ONR-OD-8220-yolox-s-lite-mmdet-coco-640x640 \
  --camera csi --backend cpp
```

Replace `cpp` with `python` to use the Python backend. Use the full model name in repeatable instructions instead of relying on a model index.

To inspect the installed choices without starting inference:

```bash
edgeai-demo list
```

#### Run the sample video (no camera required) {#getting-started-first-npu-demo--run-the-sample-video-no-camera-required}

Use this path if a camera is unavailable or you want a repeatable scene. Skip steps 1–3: neither a CSI connection nor `init-imx219` is needed. Keep HDMI connected and control the board through SSH or UART.

The current `edgeai-demo` menu accepts CSI and USB cameras. For a file input, the helper below launches the **same installed EdgeAI Python or C/C++ application** with a video configuration. It uses **hardware H.264 decoding** (`v4l2h264dec`) and **TIDL acceleration** for YOLOX-S-Lite (8220). Decoding runs on the VPU; inference runs on the C7x DSP and MMA. The file configuration sets `drop: False`, so a faster decoder waits for the inference pipeline instead of decoding and discarding unnecessary frames.

!!! note "Video-demo image requirements"
    The hardware-decoded example was verified on a test device with the AM62A VPU polling and GStreamer V4L2 format fixes from the Mo62A source tree. These changes have not yet been validated in a newly released image. An older image can contain the demo and models but still lack these fixes; use a build containing them for this video path. The CSI instructions above do not require H.264 decoding.

**1. On Mo62A**, create a working directory:

```bash
mkdir -p /tmp/mo-npu-video
```

**2. On your computer**, download these three files into one directory:

- [traffic-sample.mp4](https://developer.inhand.com/docs/downloads/npu-demo/traffic-sample.mp4) — a 20-second, 1280 × 720 H.264 road video (about 11 MB).
- [video-demo.yaml](https://developer.inhand.com/docs/downloads/npu-demo/video-demo.yaml) — YOLOX-S-Lite (8220), a detection threshold of 0.4, looping video input and HDMI output.
- [run-video-demo.sh](https://developer.inhand.com/docs/downloads/npu-demo/run-video-demo.sh) — checks the input, stops the desktop, runs inference and restores the desktop service when stopped.

From that download directory, copy the files to the board. Replace the username and address with your own:

```bash
scp traffic-sample.mp4 video-demo.yaml run-video-demo.sh \
  YOUR_USERNAME@BOARD_IP_ADDRESS:/tmp/mo-npu-video/
```

**3. In the board's SSH or UART session**, start the C/C++ backend:

```bash
sudo bash /tmp/mo-npu-video/run-video-demo.sh cpp
```

The road scene repeats on the board's HDMI monitor. Look for vehicle boxes and labels as cars enter and leave the scene. Press **Ctrl+C in this same terminal** and wait for the completion message before trying Python:

```bash
sudo bash /tmp/mo-npu-video/run-video-demo.sh python
```

Both backends were tested on Mo62A with this video and YOLOX-S-Lite (8220). `/tmp` is temporary storage; copy the files again if they are removed after a reboot. To return to the camera demo, stop this run and follow steps 2–3.

The input is an excerpt of [Queen Victoria Street (Fremantle Traffic Bridge) south](https://commons.wikimedia.org/wiki/File:Queen_Victoria_Street_%28Fremantle_Traffic_Bridge%29_south.ogv) by **Evad37**, released under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). The supplied excerpt uses seconds 5–25, converted to H.264 at 30 fps without audio. Detection boxes are produced by the model on the board.

#### 4. Watch and understand the results {#getting-started-first-npu-demo--4-watch-and-understand-the-results}

Look at the monitor attached to **the board's HDMI port**. The SSH terminal controls the process; it does not receive the video stream.

For the YOLOX object-detection example, move a recognizable object into view. The live image should update, with boxes and category labels appearing when the model detects an object. This model recognizes COCO categories, not arbitrary products or every object in a scene. A missing box alone does not indicate an accelerator failure: check lighting, distance, framing and the model's supported classes.

##### Actual video-file demonstration {#getting-started-first-npu-demo--actual-video-file-demonstration}

Choose a scene or backend below. Every clip is a recording of **actual Mo62A HDMI output**, including the model's boxes and performance overlay. The additional scenes exercise people, overlapping objects and an animal in a different pose; this is object detection, not person identification, tracking or counting.

The recordings are about 12 seconds long, silent and sampled at approximately 8 fps. Frames are buffered on the board and transferred afterward. Sampling still adds CPU work: the video frame rate and overlay readings during recording are **not** the controlled comparison below. Playbacks from separate runs need not show the same input frame at the same playback time.

- **Road / C++** · [Download the C++ road recording](https://developer.inhand.com/docs/img/getting-started/mo62a-npu-video-result.mp4)
- **Road / Python** · [Download the Python road recording](https://developer.inhand.com/docs/img/getting-started/mo62a-npu-road-python.mp4)
- **People / C++** · [Download the pedestrian recording](https://developer.inhand.com/docs/img/getting-started/mo62a-npu-people-cpp.mp4)
- **Pet / C++** · [Download the pet recording](https://developer.inhand.com/docs/img/getting-started/mo62a-npu-pet-cpp.mp4)

[![Road traffic detection on Mo62A using the C++ backend](images/mo62a-manual-769d4f8b1cdbb0e6.png)](https://developer.inhand.com/docs/img/getting-started/mo62a-npu-video-result.mp4)

##### Try the other scenes on your board {#getting-started-first-npu-demo--try-the-other-scenes-on-your-board}

All three inputs use YOLOX-S-Lite COCO 8220, threshold 0.4, hardware H.264 decoding, `drop: False` and the same HDMI layout. Download a video and its matching configuration to your computer:

| Scene | Input video | Configuration | What to observe |
| --- | --- | --- | --- |
| Road traffic | [20-second MP4](https://developer.inhand.com/docs/downloads/npu-demo/traffic-sample.mp4) | [video-demo.yaml](https://developer.inhand.com/docs/downloads/npu-demo/video-demo.yaml) | Vehicles at different distances and overlaps. |
| Pedestrians | [12-second MP4](https://developer.inhand.com/docs/downloads/npu-demo/people-sample.mp4) | [people-demo.yaml](https://developer.inhand.com/docs/downloads/npu-demo/people-demo.yaml) | People walking past one another, with partial occlusion. |
| Pet | [20-second MP4](https://developer.inhand.com/docs/downloads/npu-demo/pet-sample.mp4) | [pet-demo.yaml](https://developer.inhand.com/docs/downloads/npu-demo/pet-demo.yaml) | A cat moving and changing pose indoors. |

Copy the selected pair into the board's working directory, alongside the helper from the previous section. For example, on your computer:

```bash
scp people-sample.mp4 people-demo.yaml \
  YOUR_USERNAME@BOARD_IP_ADDRESS:/tmp/mo-npu-video/
```

Then run it from the board's SSH or UART session:

```bash
sudo bash /tmp/mo-npu-video/run-video-demo.sh cpp /tmp/mo-npu-video/people-demo.yaml
```

For the pet scene, copy `pet-sample.mp4` and `pet-demo.yaml` instead, then pass `/tmp/mo-npu-video/pet-demo.yaml`. Stop the current run with Ctrl+C and wait for cleanup before starting another. The helper also accepts `python`; the extra-scene recordings above show C/C++.

**Video credits.** The pedestrian excerpt is from [Sabana Grande Caracas](https://commons.wikimedia.org/wiki/File:Sabana_Grande_Caracas._People_walking_on_the_Boulevard_of_Sabana_Grande,_famous_in_Caracas,_Venezuela.webm) by **Vicente Quintero (QuinteroP)**, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/), using its first 12 seconds. The pet excerpt is from [Cat playing in Taiwan](https://commons.wikimedia.org/wiki/File:Cat_playing_in_Taiwan.webm) by **MiNe**, [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/), using seconds 25–45. Both inputs are converted to 1280 × 720, 30 fps H.264 without audio; the result recordings add the board's actual detections and overlay. Attribution and change details are also in [SOURCE.txt](https://developer.inhand.com/docs/downloads/npu-demo/SOURCE.txt).

##### C/C++ and Python: same model, same video {#getting-started-first-npu-demo--cc-and-python-same-model-same-video}

Both backends invoke TIDL on the C7x DSP and MMA. C/C++ can reduce application and pipeline overhead, but changing the application language does not increase the accelerator's physical compute capacity. The measured benefit in this example is **higher end-to-end throughput**.

For the same 20-second road video and 8220 model, three runs per backend produced:

| Metric | C/C++ | Python |
| --- | --- | --- |
| Completed pipeline frames per second, mean | **21.7 FPS** | **17.9 FPS** |
| FPS range across three runs | 21.67–21.73 | 17.82–17.90 |
| Whole-system CPU busy, mean across four cores | 31.4% | 31.2% |
| Application-side `dl-inference` call time, mean | 41.5 ms | 41.5 ms |

C/C++ processed about **21.5% more frames per second** at a similar CPU load. The inference-call times were almost identical. This is consistent with differences in scheduling, data handling and post-processing around inference; this test does not isolate Python's interpreter as the sole cause. The call timer includes runtime invocation overhead and is not an NPU-only kernel timer.

**Measurement conditions and how to compare**

- One Mo62A test device with the hardware-decoding fixes described above; identical video bytes and compiled model artifacts for both backends.
- 1280 × 720 input at 30 fps; 640 × 640 model input; threshold 0.4; `drop: False`; 1920 × 1080 HDMI output with the same performance overlay.
- Each run discards 600 completed-frame reports for warm-up, then measures the next 600. There are three runs per backend, in the order C++, Python, Python, C++, C++, Python.
- FPS and CPU use the same remote monotonic measurement interval. CPU busy comes from `/proc/stat`, normalized over all four cores. CPU frequency was 1.4 GHz at measurement boundaries; recorded SoC sensor values ranged approximately 76–85 °C. These are observed conditions, not a guarantee of constant thermal behavior.
- Both installed applications enable their existing `-n -v` frame and inference reports. There is no screen recording or input-file transfer during measurement. SSH report collection adds some overhead; the results are rounded and are not a model-only benchmark.
- To compare your own setup, run the **same configuration** once with `cpp` and once with `python`, stop between runs, allow warm-up and repeat in alternating order. Keep the decoder, model, scene, resolution and threshold unchanged. Compare throughput and CPU load separately from model-call timing.

The [six-run measurement data](https://developer.inhand.com/docs/downloads/npu-demo/backend-comparison.json) contains the input checksum, configuration, individual results, temperatures and timing method. These measurements apply to this board, model and scene; other workloads can give different results.

##### Inspect the full-resolution results {#getting-started-first-npu-demo--inspect-the-full-resolution-results}

The full-resolution C/C++ screenshot shows the selected 8220 model, real vehicle detections and accelerator activity. Before recording, this run showed approximately **22 FPS**, **30% MPU** and **86% C7x**. These are readings from one test, not guaranteed performance figures.

[![Actual Mo62A C/C++ HDMI output running YOLOX-S-Lite 8220 with hardware-decoded road video, vehicle boxes and performance graphs](images/mo62a-manual-769d4f8b1cdbb0e6.png)](images/mo62a-manual-769d4f8b1cdbb0e6.png)

The Python backend also runs the same model and video on the accelerator. Its application scheduling and post-processing differ, so overall throughput and utilization can differ. This screenshot is from a separate run and moment; it is not a frame-by-frame accuracy comparison. Category labels are predictions and can be incorrect.

[![Actual Mo62A Python HDMI output detecting vehicles with YOLOX-S-Lite 8220 and hardware H.264 decoding](images/mo62a-manual-c2226cc4fd26db18.png)](images/mo62a-manual-c2226cc4fd26db18.png)

For a live CSI camera, the scene changes to what the lens sees. These video-file results demonstrate the inference and display path; they do not validate camera exposure or image quality.

| On-screen item | What it means |
| --- | --- |
| Model name | The compiled model selected for this run. |
| Bounding box and label | The detector's predicted object location and category. Predictions can be wrong. |
| FPS | Output pipeline throughput measured by the overlay; it is not the model-only inference rate or a guaranteed camera frame rate. |
| TEMP | The SoC temperature reported by the performance overlay. |
| `mpu` | CPU processing load. Application logic, buffer copies and post-processing still use the CPU; software video decoding adds more work. |
| `c7x_1` | Activity on the accelerator running TIDL inference. |
| `VISS`, `MSC0`, `MSC1` | Image-processing and scaling activity in the VPAC pipeline. VISS is used with the raw CSI camera and is absent from the video-file screenshots. |
| `DDR R`, `DDR W`, `DDR T` | Memory read, write and total bandwidth. |

##### Confirm hardware acceleration {#getting-started-first-npu-demo--confirm-hardware-acceleration}

At startup, ONNX models print the number of operations assigned to TIDL. In the tested YOLOX-S-Lite (8220) run, both backends reported:

```text
Final number of subgraphs created are : 1, - Offloaded Nodes - 329, Total Nodes - 329
```

This means all 329 model nodes were assigned to the TIDL execution provider in that run. It does not mean the entire camera-to-display application runs on C7x. Combine the startup report with the updating video and `c7x_1` activity when checking the result. Different models can have different offload counts.

##### Why file input and CSI input can have different CPU loads {#getting-started-first-npu-demo--why-file-input-and-csi-input-can-have-different-cpu-loads}

An IMX219 supplies raw Bayer frames to the CSI receiver; the TI ISP and scaler handle much of the image preparation. An H.264 file first needs decoding. With `avdec_h264`, the CPU performs that decoding; with `v4l2h264dec`, the VPU performs it. Both paths still use the CPU for application work, and this hardware-decoded file path includes a copy into TI-compatible image buffers.

A high `mpu` reading therefore does not by itself mean inference fell back to the CPU. Check the decoder, the TIDL offload report and `c7x_1` activity. For a repeatable file demo, `drop: False` avoids processing excess decoded frames; a live camera can instead drop old frames to keep latency low. Compare the same model and backend, and measure without screen recording or large file transfers. A smaller model can finish quickly and show lower C7x activity even while it is accelerated.

FPS depends on the camera, model, backend, image processing, display and thermal conditions. A single demo screenshot is not a benchmark or a performance guarantee.

#### 5. Stop or try another model {#getting-started-first-npu-demo--5-stop-or-try-another-model}

Press **Ctrl+C in the SSH or UART terminal that launched the demo**. Wait for cleanup and the shell prompt before starting another run. The launcher resets C7x and restarts LightDM; the HDMI display returns to the login screen or desktop.

Run `edgeai-demo` again to choose another installed model. Each task displays a different result:

| Task | What to expect |
| --- | --- |
| Object detection | Boxes and labels around supported objects. |
| Classification | Class predictions for the image, rather than object locations. |
| Semantic segmentation | Regions of the image colored by predicted class. |
| Pose estimation | Detected body keypoints or skeletons when a person is in view. |

The camera walkthrough uses YOLOX-S-Lite (8220) with IMX219; the recorded detection results use the supplied video file. Availability and behavior of other models depend on the image and model artifacts; consult [Pre-compiled models](#application-development-ai-model-hub) and [Known issues](#application-development-ai-known-issues).

##### Use a USB camera instead {#getting-started-first-npu-demo--use-a-usb-camera-instead}

A compatible UVC camera can be used in place of IMX219. It does not require `init-imx219`. Attach it, check `edgeai-demo status`, then choose **USB** in the camera menu or use `--camera usb` in the direct command. The launcher selects a capture node and prefers MJPEG, with YUYV as a fallback. Camera format and resolution support vary; the screenshots and instructions above use IMX219.

#### Troubleshooting {#getting-started-first-npu-demo--troubleshooting}

| Symptom | What to check |
| --- | --- |
| `edgeai-demo` is not found | Verify that you booted the Mo62A image with the demo and model zoo installed. |
| `No IMX219 found` | Power off before checking both ribbon ends and locking bars. Verify that the image enables the IMX219 device-tree overlay. |
| CSI camera is not initialized | Run `sudo init-imx219`, then `edgeai-demo status` before starting inference. |
| Video is black or too dark | Remove the lens cover and check lighting. Use the tested [JPEG capture](#application-development-camera-and-video--capture-jpeg-frames) to separate camera issues from model issues before changing inference settings. |
| No image appears in the SSH window | Video is sent to the board's HDMI monitor. Check the cable, monitor input and display connection. |
| The desktop terminal disappears | The demo stops LightDM. Control the demo through SSH or UART instead. |
| Camera or display is busy | Stop the previous preview or demo. Do not run multiple applications using the same camera or HDMI output. |
| Model is missing or fails to load | Check `edgeai-demo list` and use an installed compiled model. Review the terminal error and model compatibility. |
| Video appears but boxes are absent | Check the model task, supported classes, lighting, focus and object size. Try a clearly visible COCO object. |
| Desktop does not return after Ctrl+C | Once the demo has stopped, run `sudo systemctl start lightdm` through SSH or UART. |

#### Continue with AI development {#getting-started-first-npu-demo--continue-with-ai-development}

- [AI overview](#application-development-ai-overview): the C7x DSP and MMA, TIDL and the camera-to-inference software stack.
- [Pre-compiled models](#application-development-ai-model-hub): installed models, task types and compatibility references.
- [Camera & video](#application-development-camera-and-video): media topology, Bayer/NV12 formats, ISP tuning and verified camera-to-JPEG capture without inference.
- [AI development](#application-development-ai): the separate area for toolchain setup, model compilation, inference APIs and application development.
- [C/C++ SDK example guide](https://github.com/inhandnet/Mo62A/blob/HEAD/board-support/extra-applications/edgeai-cpp/examples/DEV_GUIDE.md): source examples, including the camera-free `hello_inference` program.

### Next steps {#getting-started-next-steps}

Getting started takes you from preparing the board to booting Mo OS and running an accelerated demo. Choose the next task that fits your project; you do not need to follow every route below.

#### Choose your next task {#getting-started-next-steps--choose-your-next-task}

| I want to… | Start here |
| --- | --- |
| Explore more AI models | [Pre-compiled models](#application-development-ai-model-hub) — find installed models and task types. Return to [the demo](#getting-started-first-npu-demo--5-stop-or-try-another-model) to select another model. |
| Build an inference application | [AI development](#application-development-ai) and the SDK guide below — understand the C7x DSP, MMA and TIDL, then start from an on-board C/C++ example. |
| Use my own trained model | [Toolchain and runtime compatibility](#application-development-ai-toolchain) — match the compilation tools to the board's runtime before preparing model artifacts. |
| Improve camera input | [Camera & video](#application-development-camera-and-video) — check capture and preview separately from inference, then tune the input for your application. |
| Configure connectivity | [Network](#mo-os-network) — configure Ethernet or Wi-Fi through the terminal or desktop, or try the Bluetooth / BLE example. |
| Connect external hardware | [Hardware interfaces](#hardware-development-hardware-interfaces) — check connector pinouts, signal voltage and peripheral modes before wiring. |

#### Move from the demo to your own AI application {#getting-started-next-steps--move-from-the-demo-to-your-own-ai-application}

The [first NPU demo](#getting-started-first-npu-demo) explains how to run and interpret an existing application. Model conversion, inference APIs and application design belong in [AI development](#application-development-ai).

For a concrete starting point, the image's C/C++ SDK provides examples in `/usr/share/edgeai-cpp-examples/` and an accompanying `DEV_GUIDE.md`. The maintained [SDK example guide in mo-examples](https://github.com/inhandnet/mo-examples/blob/master/products/mo62a/ai/edgeai-cpp/DEV_GUIDE.md) is currently in Chinese:

- `hello_inference` loads a compiled model, runs one inference with zero-filled input and prints the outputs. It checks the inference environment without a camera or display; it is not a real-scene accuracy test.
- `app_edgeai` provides the camera/video → inference → HDMI application and accepts YAML configurations. Use it as a starting point for a complete pipeline.

Check the [version map](#resource-download-version-map) before replacing the runtime or compiling a model. A model file alone is not a substitute for compatible TIDL artifacts. Use the inference API, model compilation and benchmark guides for each documented path. The installed example copy is part of the BSP image integration; mo-examples maintains the application-side source.

The older source SDK guide mentions ONNX Runtime 1.15; the current board's Python and C/C++ runtimes both report 1.23.0. Use [Inference APIs](#application-development-ai-inference-apis) and the measured version map for the current runtime baseline, not that older version comment.

When evaluating a change, keep the input, model and resolution fixed. Record the backend and decoder, allow warm-up and compare throughput with CPU load and accelerator activity. The demo's [C/C++ versus Python comparison](#getting-started-first-npu-demo--cc-and-python-same-model-same-video) shows one measured example; it is not a performance guarantee for other workloads.

#### Keep a reproducible setup {#getting-started-next-steps--keep-a-reproducible-setup}

Record the OS image version, board revision, camera or input video, model directory and application configuration that worked. Save your configuration files and application changes before reinstalling the OS; flashing a new image erases the selected storage device.

For system configuration, continue to [Mo OS](#mo-os). For an image update, use [Install the OS](#getting-started-install-os) and read the release notes before flashing.

#### Get help or improve the documentation {#getting-started-next-steps--get-help-or-improve-the-documentation}

Use the [contact page](https://developer.inhand.com/contact/) for product usage questions. Include the image version, relevant hardware, command or configuration, expected result and the smallest useful error excerpt. Remove passwords, Wi-Fi credentials, personal network details and other private information before sharing logs or screenshots.

For incorrect or missing documentation, use **Report an issue** on the affected page or [open a documentation issue](https://github.com/inhandnet/mo-docs/issues/new/choose). Include the page link and the behavior you observed.

## Mo OS — Mo 62A {#mo-os}

Using the Debian-based Mo OS: packages, network, display and audio, remote login, users and security.

- [Using Mo OS](#mo-os-using-mo-os) — Use the Mo62A desktop and terminal, manage Debian packages and services, inspect the system, and shut down safely.
- [Network](#mo-os-network) — Mo 62A: configure Ethernet, Wi-Fi and Bluetooth Low Energy from the command line or desktop.
- [Display & audio](#mo-os-display-and-audio) — Configure the Mo62A Micro HDMI display, DPMS screen blanking, PipeWire playback outputs and headset microphone.
- [Remote access](#mo-os-remote-access) — Log in to Mo62A over SSH, set up key login, copy files, use the desktop over VNC and run graphical applications through SSH.
- [Users & security settings](#mo-os-users-and-security) — Manage Mo62A accounts and passwords, control sudo and device permissions, harden the SSH server and enable a firewall.

### Using Mo OS {#mo-os-using-mo-os}

Mo OS is the software environment supplied for Mo62A. It combines Debian GNU/Linux, the XFCE desktop, the Linux kernel and board support, and the TI Edge AI runtime. You can perform the same administration tasks from the local desktop terminal, SSH or the debug UART unless a step specifically needs the graphical desktop.

!!! info "Tested software"
    This page was tested on **Mo62A image V1.1.0** (built 2026-08-19), with Debian 13 (Trixie) and Linux 6.12.35. Commands and screen layout can differ in later releases. Check the [release notes](#resource-download-release-notes) for changes that affect your image.

#### Use the XFCE desktop {#mo-os-using-mo-os--use-the-xfce-desktop}

After a local login, select **Applications** at the upper-left to open programs and settings. Common starting points are:

- **Terminal Emulator** for commands on Mo62A.
- **File Manager** for files in your home directory and mounted storage.
- **Settings** for desktop, display, keyboard, mouse, session and network tools.
- **Log Out** for switching users, restarting or shutting down.

The bottom panel also provides shortcuts to frequently used applications. The exact menu entries depend on the packages installed in your image.

[![Mo62A XFCE desktop with the Applications menu open](images/mo62a-manual-4f5247efcc719f0d.png)](images/mo62a-manual-4f5247efcc719f0d.png)

For the initial desktop login, SSH and serial-console steps, see [First boot](#getting-started-first-boot). Network settings are covered in [Network](#mo-os-network), and monitor and sound settings are covered in [Display & audio](#mo-os-display-and-audio).

#### Identify the software and resources {#mo-os-using-mo-os--identify-the-software-and-resources}

Record the image, Debian and kernel versions before debugging or reporting a problem:

```bash
mo-version
grep '^PRETTY_NAME=' /etc/os-release
uname -r
```

Check uptime, memory, mounted filesystems and block devices:

```bash
uptime -p
free -h
df -h
lsblk -o NAME,SIZE,FSTYPE,MOUNTPOINTS
```

`free -h` separates currently used memory from cache that Linux can reclaim. `df -h` reports filesystem space; `lsblk` shows the underlying devices and partitions. A nearly full root filesystem can prevent package installation and services from writing data.

The terminal output below was recorded over SSH on the tested image. Resource use and available storage will differ on your board. The shell prompt is shortened to `$` to hide account and network details.

[![Mo62A SSH terminal showing the Mo OS version, Debian release, kernel, uptime, memory and root filesystem usage](images/mo62a-manual-9b8d199baa69d1ec.png)](images/mo62a-manual-9b8d199baa69d1ec.png)

#### Work with files and storage {#mo-os-using-mo-os--work-with-files-and-storage}

Your personal files belong under your home directory. Use `pwd` to show the current directory and `ls` to inspect it:

```bash
pwd
ls -la
mkdir -p ~/projects
cp SOURCE_FILE ~/projects/
```

Quote a path that contains spaces. Add `-i` to `cp`, `mv` or `rm` when you want a prompt before overwriting or deleting a file. Do not edit the boot or root filesystem from another computer while Mo62A is running.

Mo image components and examples can also appear outside your home directory. On the tested image:

- `/opt/model_zoo` points to the installed TI model collection.
- `/usr/share/edgeai-cpp-examples/` contains the C++ Edge AI examples.
- `/var/log/` contains persistent or rotated logs for many system services.

Locations can change with an image release. Test for a directory before relying on it in a script, for example `test -d /usr/share/edgeai-cpp-examples`.

For AI development, use the [measured AI stack version map](#resource-download-version-map). The current board's Python/runtime packages differ from TI's x86 compiler environment; the Mo OS image label alone does not identify every installed component or development patch.

For partitions, boot media and backup guidance, see [Storage & boot](#system-configuration-storage-and-boot).

#### Run administrative commands {#mo-os-using-mo-os--run-administrative-commands}

Your normal account limits accidental changes to the operating system. Prefix a command with `sudo` only when it needs administrator privileges:

```bash
sudo systemctl status ssh
```

Enter your Mo62A account password when prompted. Password characters are not displayed. `sudo` runs only that command with elevated privileges; review a downloaded command or script before running it with `sudo`.

Account permissions, password changes, SSH keys and security configuration belong in [Users & security settings](#mo-os-users-and-security).

#### Install Debian packages {#mo-os-using-mo-os--install-debian-packages}

Mo OS uses APT for standard Debian user-space packages. Search and inspect a package before installation:

```bash
apt search SEARCH_TERM
apt show PACKAGE_NAME
```

Refresh the package index, install the package and verify the program:

```bash
sudo apt update
sudo apt install PACKAGE_NAME
PACKAGE_COMMAND --version
```

The terminal output below installs `ripgrep` as an example and runs `rg --version`. Replace it with the package you need.

[![Mo62A terminal recording of apt update, installing ripgrep and checking the installed version](images/mo62a-manual-5c10984bb1e00dc3.gif)](images/mo62a-manual-a68d6e4bde6ff82f.png)

Remove a package when it is no longer needed:

```bash
sudo apt remove PACKAGE_NAME
```

Use `sudo apt purge PACKAGE_NAME` only if you also intend to remove that package's system-wide configuration. Review the proposed changes before confirming either operation.

##### Update packages safely {#mo-os-using-mo-os--update-packages-safely}

`sudo apt update` refreshes the package lists; it does not install upgrades. Inspect available Debian package upgrades first:

```bash
apt list --upgradable
sudo apt upgrade --dry-run
```

!!! caution "Debian packages are not a complete Mo platform update"
    APT can update standard Debian user-space packages. It does not replace the complete Mo BSP, custom kernel and device tree, TI firmware, or the validated Edge AI software stack as one tested unit. Back up important data, read the Mo [release notes](#resource-download-release-notes), and review the package list before upgrading. Re-test camera, media and AI pipelines after relevant library changes. Use a published Mo OS image when you need a complete platform update.

Avoid an unattended full upgrade on a production device unless you have tested the resulting package set and have a recovery plan.

#### Manage services and read logs {#mo-os-using-mo-os--manage-services-and-read-logs}

Mo OS uses systemd. Check failed services and inspect one service without opening a pager:

```bash
systemctl --failed --no-pager
systemctl status SERVICE_NAME --no-pager
```

Read messages from the current boot, then follow new messages if needed:

```bash
sudo journalctl -u SERVICE_NAME -b -n 100 --no-pager
sudo journalctl -u SERVICE_NAME -f
```

Press **Ctrl+C** to stop following the log. To act on a service:

```bash
sudo systemctl restart SERVICE_NAME
sudo systemctl enable --now SERVICE_NAME
sudo systemctl disable --now SERVICE_NAME
```

!!! warning "warning"
    Restarting or stopping a network, login or remote-access service can disconnect your session. Check the service name and keep a local desktop or serial console available when changing a service needed for remote access.

The terminal output below shows no failed units and confirms that `NetworkManager`, `lightdm` and `s1-powerkey` are active. It then shows the status of `s1-powerkey` and its log for the current boot. Timestamps, process IDs and resource use will differ on your board.

[![Mo62A SSH terminal checking failed systemd units, active services and the s1-powerkey journal](images/mo62a-manual-b46de3028cf9e8cf.png)](images/mo62a-manual-b46de3028cf9e8cf.png)

#### Set time, time zone and synchronization {#mo-os-using-mo-os--set-time-time-zone-and-synchronization}

Correct time is required for TLS certificates, package repositories and useful logs. Inspect the clock and network synchronization:

```bash
timedatectl
```

Choose a time zone from the system list and enable network time synchronization:

```bash
timedatectl list-timezones
sudo timedatectl set-timezone Region/City
sudo timedatectl set-ntp true
timedatectl
```

Replace `Region/City` with a listed value such as `Asia/Shanghai`. Network synchronization needs a working network path to a time source and may take a short time after boot. Confirm that `System clock synchronized` becomes `yes`; setting NTP to active alone does not prove that synchronization has completed.

#### Restart and shut down safely {#mo-os-using-mo-os--restart-and-shut-down-safely}

Save open work before restarting or shutting down. From a terminal, run:

```bash
sudo systemctl reboot
sudo systemctl poweroff
```

Run only the command you intend to use. After `poweroff`, wait for shutdown to complete before disconnecting USB-C power or removing the microSD card.

On the XFCE desktop, select **Applications → Log Out**, then choose **Restart** or **Shut Down**. The account name in the dialog title has been anonymized.

[![Mo62A XFCE logout dialog with Restart and Shut Down actions and an anonymized account name](images/mo62a-manual-61e887467d91c796.png)](images/mo62a-manual-61e887467d91c796.png)

On the tested image, a short press of the board's **S1** button opens this desktop shutdown dialog. Holding S1 for about five seconds requests an operating-system shutdown; holding it for about seven seconds can force a hardware power-off. Use a forced power-off only when the system is unresponsive, because it can lose unwritten data or damage a filesystem. The S1 timing behavior is defined by the supplied image and board hardware and can vary with a later release.

#### Troubleshooting {#mo-os-using-mo-os--troubleshooting}

| Symptom | What to check |
| --- | --- |
| A command is not found | Check spelling and `command -v COMMAND`. Search for its package with APT, and confirm the instructions match your image version. |
| APT cannot download packages | Check address, route, DNS and system time. Continue with [Network](#mo-os-network). |
| APT reports locks in use | Wait for the active package operation to finish. Do not delete lock files or interrupt package configuration. |
| A service does not start | Run `systemctl status SERVICE_NAME --no-pager` and `sudo journalctl -u SERVICE_NAME -b --no-pager`, then address the first relevant error. |
| The root filesystem is full | Use `df -h /` and `sudo du -xhd1 /var /home 2>/dev/null` to find large areas. Back up and remove only files you recognize. |
| The desktop is unavailable | Use SSH or the debug UART, check `systemctl status lightdm --no-pager`, and inspect its current-boot journal. |

#### Continue with Mo OS {#mo-os-using-mo-os--continue-with-mo-os}

- [Network](#mo-os-network): Ethernet, Wi-Fi and Bluetooth Low Energy.
- [Display & audio](#mo-os-display-and-audio): monitor modes and sound devices.
- [Remote access](#mo-os-remote-access): SSH, file transfer and remote desktop access.
- [Users & security settings](#mo-os-users-and-security): accounts, credentials, permissions and hardening.
- [Application development](#application-development): cameras, peripherals and AI applications.

### Network {#mo-os-network}

Mo62A uses NetworkManager for Ethernet and Wi-Fi, and BlueZ for Bluetooth. You can configure networking from a terminal or the XFCE desktop. For initial connections and login, start with [First boot](#getting-started-first-boot).

#### Ethernet {#mo-os-network--ethernet}

Connect the Gigabit Ethernet port to a router or switch. The default Ethernet profile requests an address automatically using DHCP. Use the same local network as your computer when connecting by SSH.

##### Command line {#mo-os-network--command-line}

Identify the Ethernet interface and its active connection profile:

```bash
nmcli device status
nmcli -f NAME,TYPE,DEVICE connection show --active
ip -br address
```

The examples below use `end0` and `Wired connection 1`. Replace them with the interface and profile names reported on your board. A connection profile stores configuration; an interface is the physical network device.

**Use automatic addressing (DHCP)**

```bash
sudo nmcli connection modify "Wired connection 1" \
  ipv4.method auto ipv4.addresses "" ipv4.gateway "" \
  ipv4.dns "" ipv4.ignore-auto-dns no
sudo nmcli connection up "Wired connection 1"
```

**Use a static IPv4 address**

Obtain an unused address, prefix length, gateway and DNS server from your network administrator. The following documentation addresses are examples; replace every address with values suitable for your network:

```bash
sudo nmcli connection modify "Wired connection 1" \
  ipv4.method manual ipv4.addresses "192.0.2.20/24" \
  ipv4.gateway "192.0.2.1" ipv4.dns "192.0.2.53"
sudo nmcli connection up "Wired connection 1"
```

!!! note "note"
    Applying a profile can interrupt an SSH session using that interface. Make address changes from the local desktop or debug UART when possible. Reconnect using the new address after applying the change.

To set a static address before the first boot, use `static_ip`, `static_mask`, `static_gateway` and `static_dns` in [`sysconfig.txt`](#system-configuration-sysconfig-reference). For later changes, use NetworkManager; the first-boot file is not read again on every boot.

##### Desktop {#mo-os-network--desktop}

**1. Choose the Ethernet profile.** Open **Applications → Settings → Advanced Network Configuration**, or run `nm-connection-editor` in a desktop terminal. Under **Ethernet**, select your connection and choose the gear-shaped edit button. The saved Wi-Fi profile name in this screenshot has been anonymized.

[![Network Connections with Wired connection 1 selected and the saved Wi-Fi name anonymized](images/mo62a-manual-71f336ea8af36575.png)](images/mo62a-manual-71f336ea8af36575.png)

**2. Choose automatic or manual addressing.** Open **IPv4 Settings**. For a network with a DHCP server, keep **Automatic (DHCP)**. Addresses, gateway and DNS are supplied by the network.

[![Ethernet IPv4 Settings using Automatic DHCP on the Mo62A desktop](images/mo62a-manual-ee4fb821d9f26657.png)](images/mo62a-manual-ee4fb821d9f26657.png)

For a static address, select **Manual**, choose **Add**, and enter the address, netmask or prefix length, and gateway. Enter the DNS server below the address table. The screenshot uses documentation-only example values; replace them with the settings for your network.

[![Ethernet manual IPv4 draft showing example address 192.0.2.20, prefix 24, gateway 192.0.2.1 and DNS 192.0.2.53](images/mo62a-manual-b1383b518de6a22f.png)](images/mo62a-manual-b1383b518de6a22f.png)

**3. Apply and verify.** Select **Save** and authenticate if prompted. Use the network icon in the top panel to disconnect and reconnect the Ethernet profile, then check the address as described below. This interrupts traffic on that interface. Select **Cancel** if you are only reviewing a draft; the example static settings above were not applied to the test board.

##### Check the connection {#mo-os-network--check-the-connection}

```bash
nmcli -f GENERAL.STATE,IP4.ADDRESS,IP4.GATEWAY,IP4.DNS device show end0
ip route
```

`connected` confirms that NetworkManager activated the interface. Check the address, subnet, route and DNS separately. A link-local address alone does not provide Internet access. If both Ethernet and Wi-Fi are connected, Linux chooses routes by destination and metric; a successful Internet request does not by itself prove which interface carried it.

The terminal output below shows an active Ethernet link, the default DHCP method and enabled link-local addressing. The shell prompt is shortened to `$` to hide account and network details.

[![Live Mo62A Ethernet check showing an active carrier, DHCP and enabled IPv4 link-local addressing](images/mo62a-manual-e0ff98b2bb99a143.png)](images/mo62a-manual-e0ff98b2bb99a143.png)

##### Find the board {#mo-os-network--find-the-board}

Use the hostname configured in `sysconfig.txt` followed by `.local`, for example `BOARD_HOSTNAME.local`. The image includes Avahi for mDNS discovery. Your computer must support mDNS and be on a local network that permits it. A hostname without `.local` depends on your network's DNS or other name-resolution settings.

If discovery fails, find the board in your router's DHCP client list, or use `hostname` and `ip -br address` on its desktop or serial console. Then connect by IP address as described in [First boot — SSH](#getting-started-first-boot--ssh).

For a direct Ethernet cable between the board and a computer without a DHCP server, configure the computer for IPv4 link-local addressing. The board's default Ethernet profile enables an IPv4 link-local address (`169.254.x.x`) alongside DHCP. Both ends need compatible link-local addresses; `.local` also requires working mDNS. A direct cable alone does not provide Internet access.

#### Shared Wi-Fi and BLE antenna {#mo-os-network--shared-wi-fi-and-ble-antenna}

Wi-Fi and Bluetooth Low Energy share the antenna connected to **CON1**. Attach a compatible antenna before using either radio. If the board is running, shut it down with `sudo poweroff`, wait for shutdown to finish, and disconnect USB-C power before handling the antenna connector.

Align the small snap connector over CON1 with its mating face pointing down toward the board. Press it straight down gently until seated; do not push it sideways into the socket or pull on the cable. The animation first moves the assembly into position, then shows the final seating motion. It omits other cables for clarity.

[![Complete straight Wi-Fi and BLE antenna moving toward Mo62A and seating downward on CON1](images/mo62a-manual-3114f8129f2493da.gif)](images/mo62a-manual-4e3ec39fd98d4d11.png)

#### Wi-Fi {#mo-os-network--wi-fi}

Mo62A supports dual-band Wi-Fi 5 (802.11ac). Attach the shared CON1 antenna, then use either method below. Keep an Ethernet, local desktop or serial session available while configuring Wi-Fi.

##### Command line {#mo-os-network--command-line-1}

Check the interface, enable Wi-Fi and scan for access points:

```bash
nmcli device status
nmcli radio wifi on
nmcli device wifi list ifname wlan0 --rescan yes
```

Replace `wlan0` if your image reports a different wireless interface. Select the exact network name (SSID), then connect:

```bash
nmcli --ask device wifi connect "YOUR_WIFI_SSID" ifname wlan0
```

Enter the Wi-Fi password at the interactive prompt. It is hidden during entry and is not included in the command line or shell history. If NetworkManager requests administrator authorization, authenticate when prompted, or run the command with `sudo` from a serial or SSH session.

For a hidden network whose SSID and security settings you already know:

```bash
nmcli --ask device wifi connect "YOUR_WIFI_SSID" ifname wlan0 hidden yes
```

NetworkManager saves a connection profile after a successful connection. List profiles and reconnect an existing one with:

```bash
nmcli -f NAME,TYPE,DEVICE connection show
nmcli connection up "YOUR_WIFI_PROFILE"
```

For enterprise Wi-Fi, obtain the authentication method and required certificates from your administrator. The personal-network example above is not an enterprise configuration.

##### Desktop {#mo-os-network--desktop-1}

The screenshots below show the connection steps on the Mo62A XFCE desktop. Network names have been replaced with generic labels, and the password is hidden. Select a screenshot to open it at full size.

**1. Select the network.** Click the network icon in the top panel. Under **Wi-Fi Networks**, open **Available networks** if shown, then select your access point. If Wi-Fi is disabled, right-click the network icon and enable it first.

[![XFCE network menu showing available secured Wi-Fi networks with all SSIDs anonymized](images/mo62a-manual-2e4283f4fdfcac2c.png)](images/mo62a-manual-2e4283f4fdfcac2c.png)

**2. Authenticate.** In **Wi-Fi Network Authentication Required**, enter the access point's password. Leave **Show password** unchecked, then select **Connect**. Use the Wi-Fi password, which may differ from your Mo62A login password.

[![Wi-Fi authentication dialog with anonymized SSID and a masked password before selecting Connect](images/mo62a-manual-d823753b910b68f4.png)](images/mo62a-manual-d823753b910b68f4.png)

**3. Confirm the connection.** Wait for authentication and address assignment. Reopen the network menu: the active Wi-Fi network appears above **Disconnect**. Ethernet may remain connected at the same time.

[![XFCE menu after a successful Wi-Fi connection, showing the anonymized active network and Disconnect action](images/mo62a-manual-d40852858c19bd6b.png)](images/mo62a-manual-d40852858c19bd6b.png)

##### Check and manage Wi-Fi {#mo-os-network--check-and-manage-wi-fi}

```bash
nmcli -f DEVICE,TYPE,STATE device
nmcli -f GENERAL.STATE,IP4.ADDRESS,IP4.GATEWAY,IP4.DNS device show wlan0
ip route
```

Look for `wlan0` in the connected state and an address valid for your network. Connection to an access point is separate from Internet access; visitor networks may require a browser-based sign-in page.

[![Live Mo62A terminal confirming Wi-Fi is enabled and wlan0 is connected](images/mo62a-manual-9795a6875d6dd535.png)](images/mo62a-manual-9795a6875d6dd535.png)

To disconnect Wi-Fi without deleting its saved profile:

```bash
nmcli device disconnect wlan0
```

To forget a saved network, open **Advanced Network Configuration**, select the Wi-Fi profile and choose the delete button, or run:

```bash
nmcli connection delete "YOUR_WIFI_PROFILE"
```

Deleting or disconnecting the profile used by your current SSH session will end that connection. Use another access method first.

To pre-configure Wi-Fi before the first boot, set `wifi_ssid`, `wifi_password` and the appropriate `wifi_country` in [`sysconfig.txt`](#system-configuration-sysconfig-reference). Use the country where the board operates; allowed channels vary by location. Certification and regulatory information is published under [Compliance](#compliance) when it becomes available.

#### Bluetooth Low Energy (BLE) {#mo-os-network--bluetooth-low-energy-ble}

BLE is configured separately from Wi-Fi, although both share the CON1 antenna. BlueZ provides command-line control, while **Bluetooth Manager** (Blueman) provides device discovery and pairing on the desktop. Pairing establishes a bond; connecting establishes a live link. GATT service discovery and characteristic reads/writes are separate operations and depend on the peripheral.

##### Turn Bluetooth on {#mo-os-network--turn-bluetooth-on}

From V1.1.3, Bluetooth is off by default: the service that attaches the Bluetooth controller and the BlueZ service are disabled, and no controller (`hci0`) exists. To turn Bluetooth on and keep it on after a restart:

```bash
sudo systemctl unmask dbus-org.bluez.service
sudo systemctl enable --now rtk-hciattach.service bluetooth.service
```

The first command removes the block on BlueZ's D-Bus name, the second starts the controller and BlueZ now and at every boot. To turn Bluetooth off again, run `sudo systemctl disable --now bluetooth.service rtk-hciattach.service`. Images up to V1.1.1 start Bluetooth by default.

##### Command line {#mo-os-network--command-line-2}

Confirm that the Bluetooth service is active, then open BlueZ's interactive controller:

```bash
systemctl is-active bluetooth
bluetoothctl
```

At the `bluetoothctl` prompt:

```text
power on
agent on
default-agent
scan le
```

Put your peripheral in advertising or pairing mode. Identify it by its advertised name and address. Replace `DEVICE_ADDRESS` below with the address actually discovered; do not use an unrelated nearby device.

```text
scan off
pair DEVICE_ADDRESS
trust DEVICE_ADDRESS
connect DEVICE_ADDRESS
info DEVICE_ADDRESS
```

Follow any passkey or confirmation prompts on both devices. Only trust peripherals you recognize. Some BLE peripherals provide unencrypted GATT access without pairing; others require pairing before access. `Paired: yes`, `Trusted: yes`, `Connected: yes` and `ServicesResolved: yes` describe different states, so check the ones required by your peripheral.

To inspect GATT attributes on a connected device:

```text
menu gatt
list-attributes DEVICE_ADDRESS
select-attribute CHARACTERISTIC_UUID
read
back
```

Replace `CHARACTERISTIC_UUID` with a readable characteristic from the peripheral's service specification. A write operation must use the characteristic's expected format and supported write type; arbitrary data may change the peripheral's settings. The reproducible demo below provides a dedicated characteristic for testing.

When finished:

```text
disconnect DEVICE_ADDRESS
quit
```

To remove a bond and its saved trust setting, use `remove DEVICE_ADDRESS` in `bluetoothctl`. The peripheral may also need its old bond cleared before pairing again.

##### Desktop {#mo-os-network--desktop-2}

**1. Open Bluetooth Manager.** Use **Applications → Settings → Bluetooth Manager**, or run `blueman-manager` in a desktop terminal. Ensure the Bluetooth switch is on, then select **Search** while the peripheral is advertising. Select the device you recognize. The screenshots use a Linux computer advertising the test name **Mo BLE Demo**; its address is hidden.

[![Mo62A Bluetooth Manager with the discovered Mo BLE Demo peripheral selected and its address hidden](images/mo62a-manual-ad4062e419c3dc2e.png)](images/mo62a-manual-ad4062e419c3dc2e.png)

**2. Pair.** Select the key-shaped **Pair** button. Follow any confirmation or passkey prompt shown by the two devices. A peripheral using a no-input/no-output pairing method may complete without a passkey dialog. Wait for the paired status before continuing.

[![Mo62A Bluetooth Manager after successful pairing with the BLE test peripheral, with the address hidden](images/mo62a-manual-cada05a1a02a8c6c.png)](images/mo62a-manual-cada05a1a02a8c6c.png)

**3. Trust and use the peripheral.** If you want to allow future connections to this known device, select the check-mark **Trust** button. Available connection actions depend on the peripheral's services. Blueman manages discovery, pairing and supported desktop profiles; it is not a general-purpose GATT characteristic editor. Use a BLE application or the command-line GATT procedure for custom sensor data and characteristic reads/writes. The disabled **Send File** action on a GATT-only peripheral is not a BLE failure.

[![Bluetooth Manager showing the trusted test peripheral with a green check mark and an active connection, with its address hidden](images/mo62a-manual-ce086f23951dd435.png)](images/mo62a-manual-ce086f23951dd435.png)

The green check mark on the device icon indicates trust. The live connection shown here was established for the GATT test below. The device category or icon may vary with the computer's advertised Bluetooth class.

To forget a peripheral, select it and choose **Remove**, then confirm. Turn Bluetooth off using the switch only when you no longer need any Bluetooth connection.

##### Verify BLE data transfer {#mo-os-network--verify-ble-data-transfer}

A successful pair alone does not verify data transfer. For a repeatable test, use a second Linux computer with BlueZ and an adapter supporting BLE peripheral advertising. Mo62A acts as the central device, and the computer provides a small read/write GATT service.

The demo uses service UUID `12345678-1234-5678-1234-56789abcdef0` and characteristic UUID `12345678-1234-5678-1234-56789abcdef1`. The characteristic holds a short test string. These UUIDs belong to this example, not to every BLE device.

**1. Prepare the two devices.** On both Mo62A and the second Linux computer, install the dependencies if needed (Debian/Ubuntu):

```bash
sudo apt update
sudo apt install bluez python3-dbus python3-gi
sudo systemctl start bluetooth
bluetoothctl power on
```

If the radio is soft-blocked, unblock it with `sudo rfkill unblock bluetooth`. A hardware block must be released using the computer's switch or firmware setting. The computer's adapter must support LE advertising and the BlueZ GATT server API; a Bluetooth adapter that only supports central mode is insufficient.

On Mo62A, run `bluetoothctl show` and note its **Controller** address. This is the board's Bluetooth address, not its Ethernet or Wi-Fi address.

**2. Start the peripheral on the Linux computer.** Download [mo-ble-demo-peripheral.py](https://developer.inhand.com/docs/downloads/network/mo-ble-demo-peripheral.py) onto that computer. In the directory containing the file, run:

```bash
sudo python3 mo-ble-demo-peripheral.py BOARD_BLUETOOTH_ADDRESS
```

Replace `BOARD_BLUETOOTH_ADDRESS` with the board's address from step 1. Wait for `GATT application ready` and `Advertising Mo BLE Demo`, and leave this terminal running. The script uses the first adapter supporting GATT and LE advertising, temporarily names it **Mo BLE Demo**, and accepts pairing requests only from the selected board. If needed, pair and trust it from Mo62A using either procedure above.

This is a short-lived demonstration service with an unencrypted read/write test value. It is not a secure application protocol; do not send credentials or sensitive data through it.

**3. Run the central on Mo62A.** Download [mo-ble-gatt-check.py](https://developer.inhand.com/docs/downloads/network/mo-ble-gatt-check.py) onto Mo62A and save it as `/tmp/mo-ble-gatt-check.py`. Then run:

```bash
python3 /tmp/mo-ble-gatt-check.py --name "Mo BLE Demo"
```

Keep only one peripheral with that name in range. The client discovers the peripheral if necessary, connects, waits for service discovery, reads the test characteristic, writes `Mo62A BLE OK`, and reads it again. Success ends with `PASS: read-back matches the written value`. If access is denied in a remote terminal, rerun with `sudo`.

The terminal output below shows a test between Mo62A and a Linux computer: the connection and services resolve, a value is read, `Mo62A BLE OK` is written, and reading the characteristic again returns the same value. If the example has already run, the initial read may show the previous test value.

[![BLE GATT test on Mo62A showing connected state, resolved services, a write and matching read-back](images/mo62a-manual-c0646416cbb6e990.png)](images/mo62a-manual-c0646416cbb6e990.png)

**4. Finish the test.** The client disconnects a connection that it opened; an already-connected device stays connected. Use `disconnect DEVICE_ADDRESS` in `bluetoothctl` on Mo62A if needed. Press **Ctrl+C** in the peripheral terminal to stop advertising, unregister the demo service and restore the adapter settings changed by the script. Pairing bonds remain until removed: use the **Remove** action or `bluetoothctl remove DEVICE_ADDRESS` on each device if this was a temporary pairing. If you enabled or unblocked Bluetooth only for this test, restore its previous power/block state afterward.

#### Troubleshooting {#mo-os-network--troubleshooting}

| Symptom | What to check |
| --- | --- |
| Ethernet has no carrier | Check the RJ45 cable, switch port and link indicator. Use `nmcli device status` and `nmcli -f WIRED-PROPERTIES.CARRIER device show end0`. |
| Ethernet link up but no network | Verify the address, prefix, gateway, DNS and route. Avoid duplicate static addresses. |
| `.local` name does not resolve | Confirm the configured hostname, same local network and mDNS support. Try the board's IP address. |
| Wi-Fi network is missing or signal is weak | Check the CON1 antenna, distance, Wi-Fi radio state, channel/country settings and whether the SSID is hidden. Rescan after enabling Wi-Fi. |
| Wi-Fi authentication fails | Check the exact SSID, password, keyboard layout and required security method. A login password is not necessarily the Wi-Fi password. |
| Wi-Fi connects but Internet access fails | Check address assignment, gateway and DNS. Visitor networks may require a browser sign-in. With Ethernet also connected, inspect which route is used. |
| Bluetooth controller is unavailable | Check `systemctl status bluetooth` and `bluetoothctl show`; ensure the radio is powered on and not blocked. |
| BLE peripheral is not found | Attach the shared antenna, enable advertising/pairing on the peripheral, move it closer and scan for LE devices. |
| BLE pairs but data is unavailable | Check live connection and service resolution, then use the correct service/characteristic UUIDs, permissions and data format. Pairing does not create a GATT service. |

For account access and terminal login, return to [First boot](#getting-started-first-boot).

### Display & audio {#mo-os-display-and-audio}

Mo62A provides video and stereo playback through its Micro HDMI connector. Its 3.5 mm CTIA headset connector provides stereo headphone playback and microphone capture. Mo OS manages desktop audio with PipeWire and WirePlumber and provides PulseAudio-compatible tools for applications.

!!! info "Tested software"
    This page was tested on **Mo62A image V1.1.0** with Debian 13, Linux 6.12.35, PipeWire 1.4.2 and WirePlumber 0.5.8. The detected monitor modes and controls depend on your display, adapter and later image updates.

#### Connect a display {#mo-os-display-and-audio--connect-a-display}

Use a **Micro HDMI to HDMI** cable or adapter. For the most predictable first boot, connect the display and select its HDMI input before applying USB-C power to Mo62A. The connector carries both video and audio. A passive HDMI-to-DVI adapter can carry video but normally does not carry audio.

The desktop uses the modes reported by the display's EDID. On the tested monitor, Mo OS selected 1920×1080 at 60 Hz. Your monitor can report a different preferred mode.

For the full board connection order and the first local login, see [First boot](#getting-started-first-boot).

#### Configure the display from XFCE {#mo-os-display-and-audio--configure-the-display-from-xfce}

Open **Applications → Settings → Display**, or run this command in a terminal on the local desktop:

```bash
xfce4-display-settings
```

Select the connected display, then choose its resolution, refresh rate, scale and rotation. Keep a mode that the monitor reports as supported. Select **Apply** after reviewing the change.

[![Mo62A XFCE Display settings showing a connected HDMI monitor at 1920 by 1080, 60 hertz and scale 1](images/mo62a-manual-9aa69d4b014b7090.png)](images/mo62a-manual-9aa69d4b014b7090.png)

If a new mode produces a blank or unstable picture, wait for the confirmation timeout where offered, or use SSH or the debug UART to restore a known-good mode. Do not disconnect power while the system is writing files.

#### Inspect or set a mode from the terminal {#mo-os-display-and-audio--inspect-or-set-a-mode-from-the-terminal}

List the connector, current mode and modes reported by the monitor:

```bash
xrandr --current
```

The active mode has `*`; the preferred mode has `+`. The desktop HDMI connector is normally named `HDMI-1` on Mo62A. Use the name reported on your board rather than assuming it in a script.

Set a mode that appears in the list:

```bash
xrandr --output HDMI-1 --mode 1920x1080 --rate 60
```

Ask X11 to select a suitable mode automatically:

```bash
xrandr --output HDMI-1 --auto
```

An `xrandr` change affects the running X11 session. Use the XFCE Display settings when you want the desktop to save a configuration for later sessions.

The terminal output below shows the connected monitor, its current mode and the display power settings. The shell prompt is shortened to `$` to hide account and network details.

[![Mo62A terminal showing HDMI-1 at 1920 by 1080 and enabled DPMS with a 600 second off timeout](images/mo62a-manual-ee48bbe47a363e5d.png)](images/mo62a-manual-ee48bbe47a363e5d.png)

#### Screen blanking and wake-up {#mo-os-display-and-audio--screen-blanking-and-wake-up}

Mo OS enables Display Power Management Signaling (DPMS). The supplied desktop configuration keeps the X11 screen saver disabled and turns the monitor off after **600 seconds (10 minutes)** of inactivity. Keyboard or mouse input wakes it.

Check the current session:

```bash
xset q
```

The relevant lines should report `DPMS is Enabled`, an `Off` value of `600`, and whether the monitor is currently on or off. To test blanking and restore the display manually:

```bash
xset dpms force off
xset dpms force on
```

The first command blanks the display immediately, so run the second from SSH or the debug UART if local input does not restore the picture. To restore the supplied 10-minute session policy:

```bash
xset +dpms
xset dpms 0 0 600
xset s off
xset s noblank
```

These commands change the active X11 session. The image applies its standard policy again when the desktop session starts.

#### Choose an audio output {#mo-os-display-and-audio--choose-an-audio-output}

Open **Applications → Multimedia → PulseAudio Volume Control**, or run:

```bash
pavucontrol
```

Open **Output Devices**. Mo OS exposes two playback paths:

| Output | Use |
| --- | --- |
| Mo62A Headset Output | Stereo playback through the 3.5 mm CTIA headset connector. |
| Mo62A HDMI Output | Stereo playback through Micro HDMI to a display, television or receiver that accepts HDMI audio. |

Use the speaker button to mute or unmute an output, adjust its level, and select the green fallback button for the output new applications should prefer. An application that is already playing can also be moved from the **Playback** tab.

[![Mo62A PulseAudio Volume Control showing separate Mo62A Headset Output and Mo62A HDMI Output devices](images/mo62a-manual-72764f074ca69be6.png)](images/mo62a-manual-72764f074ca69be6.png)

The screenshot uses the descriptive endpoint names supplied by the current Mo62A board configuration. An earlier image can show both outputs as **Built-in Audio Stereo**. In that case, distinguish them by their stable node names in the command-line section below: `platform-sound` is the headset codec and `platform-sound-hdmi` is HDMI.

HDMI audio also depends on the receiving device. Confirm that the display has speakers or an audio output, accepts audio on the selected HDMI input, is not muted and is set to a suitable volume. A successful software playback command alone does not prove that sound is audible at the far end.

#### Configure the headset microphone {#mo-os-display-and-audio--configure-the-headset-microphone}

Open **Input Devices** in PulseAudio Volume Control. **Mo62A Headset Microphone** is the capture path for the microphone contact on a CTIA headset. Select **All Except Monitors** in the **Show** list to hide loopback monitor sources, then check that the microphone is unmuted and watch the level meter while speaking.

[![Mo62A PulseAudio Volume Control Input Devices tab showing the Mo62A Headset Microphone and its input level meter](images/mo62a-manual-79f6cd496fb1dfc0.png)](images/mo62a-manual-79f6cd496fb1dfc0.png)

Use a CTIA-compatible four-contact headset if you need both headphones and a microphone on the same plug. A three-contact stereo headphone plug provides playback only. A standalone microphone or an OMTP-wired headset can require an adapter.

HDMI is a playback path on Mo62A; it does not provide a microphone input.

#### Manage audio from the terminal {#mo-os-display-and-audio--manage-audio-from-the-terminal}

List PipeWire devices and identify the defaults:

```bash
wpctl status
pactl get-default-sink
pactl get-default-source
```

An asterisk in `wpctl status` marks the current default. Numeric WirePlumber IDs can change after a reboot or service restart. For repeatable commands, use the stable node names:

```bash
# 3.5 mm headset output
pactl set-default-sink alsa_output.platform-sound.stereo-fallback

# HDMI output
pactl set-default-sink alsa_output.platform-sound-hdmi.stereo-fallback

# 3.5 mm headset microphone
pactl set-default-source alsa_input.platform-sound.stereo-fallback
```

Set the current default output to 50 percent or toggle mute:

```bash
wpctl set-volume @DEFAULT_AUDIO_SINK@ 50%
wpctl set-mute @DEFAULT_AUDIO_SINK@ toggle
```

Avoid unexpectedly high output levels when using headphones. Start at a low level and increase it gradually.

The terminal output below shows the two audio devices, both playback paths, the microphone capture path and the active defaults. During testing, both playback nodes reached the running state and the microphone produced a 48 kHz PCM recording. This confirms the software audio path only, not loudness or audio quality.

[![Mo62A terminal showing named PipeWire analog and HDMI devices, two playback sinks, the headset microphone source and default nodes](images/mo62a-manual-891ee16f4dbdb965.png)](images/mo62a-manual-891ee16f4dbdb965.png)

##### Test playback and recording {#mo-os-display-and-audio--test-playback-and-recording}

Play a WAV file through a specific output without changing the system default:

```bash
pw-play --target alsa_output.platform-sound.stereo-fallback FILE.wav
pw-play --target alsa_output.platform-sound-hdmi.stereo-fallback FILE.wav
```

Record from the headset microphone until you press **Ctrl+C**:

```bash
pw-record \
  --target alsa_input.platform-sound.stereo-fallback \
  --rate 48000 --channels 2 --format s16 recording.wav
```

Play the file back through the selected default output:

```bash
pw-play recording.wav
```

Low-level ALSA enumeration can help when a PipeWire node is missing:

```bash
aplay -l
arecord -l
```

On the tested hardware, ALSA card 0 is the TLV320AIC3106 analog codec with playback and capture; card 1 is HDMI playback.

#### Troubleshooting {#mo-os-display-and-audio--troubleshooting}

| Symptom | What to check |
| --- | --- |
| No image at startup | Confirm the Micro HDMI cable, adapter, monitor power and selected input. Connect the display before power-up, then check `xrandr --current` from SSH or the debug UART. |
| `HDMI-1` is disconnected | Reseat the cable, remove an unnecessary adapter, try another known-good cable/input and inspect `dmesg` for display or DRM errors. |
| Desktop mode unsupported or unstable | Select a mode listed by `xrandr`; restore one with `xrandr --output HDMI-1 --mode MODE --rate RATE`. |
| Screen goes black after inactivity | Move the mouse or press a key. Check `xset q`; the supplied image intentionally powers the monitor off after 10 minutes. |
| Monitor stays black after wake input | From SSH or UART, run `DISPLAY=:0 XAUTHORITY=~/.Xauthority xset dpms force on`, then inspect the desktop session and `/tmp/dpms-wakeup.log`. |
| The XFCE desktop does not start | Check `systemctl status lightdm --no-pager` and `sudo journalctl -u lightdm -b --no-pager`. |
| No sound from HDMI | Select the HDMI output, unmute both Mo62A and the display, confirm the receiver supports HDMI audio, and try a WAV file with `pw-play --target`. |
| No sound from the headset | Select the headset output, check mute and volume, reseat the plug and test another CTIA-compatible headset. |
| No microphone level | Use a CTIA four-contact headset, select the headset microphone, unmute it and check that the application has selected the same source. |
| Audio devices are missing | Run `systemctl --user status pipewire pipewire-pulse wireplumber` and `wpctl status`, then inspect `journalctl --user -u wireplumber -b`. |

For the desktop and terminal basics, return to [Using Mo OS](#mo-os-using-mo-os). For connector and pin information, see [Hardware interfaces](#hardware-development-hardware-interfaces).

### Remote access {#mo-os-remote-access}

You can work on Mo62A from another computer on the same network: log in to a shell, copy files, view the XFCE desktop or open a single graphical application. Every method on this page runs over SSH, so the traffic between your computer and the board is encrypted.

!!! info "Tested software"
    This page was tested on **Mo62A image V1.1.0** (built 2026-08-19), with Debian 13 (Trixie) and Linux 6.12.35. The computer side was tested on Ubuntu 24.04 with OpenSSH 9.6 and Remmina. Commands and screen layout can differ in later releases.

#### Choose a method {#mo-os-remote-access--choose-a-method}

| Method | Use it to | Needs |
| --- | --- | --- |
| [SSH](#mo-os-remote-access--log-in-with-ssh) | Run commands in a terminal | An SSH client. Linux, macOS and Windows 10/11 include one. |
| [File transfer](#mo-os-remote-access--transfer-files) | Copy files and directories | `scp`, `sftp` or `rsync`, or a graphical SFTP client |
| [VNC](#mo-os-remote-access--use-the-desktop-with-vnc) | See and control the XFCE desktop | `x11vnc` on the board and a VNC viewer on your computer |
| [X11 forwarding](#mo-os-remote-access--run-one-graphical-application) | Open a single graphical application in a window on your computer | An X server on your computer |
| [Serial console](#getting-started-first-boot--serial-console) | Recover the board when the network is not available | A USB-to-UART adapter and the debug UART connector |

The board runs the OpenSSH server by default. It accepts password and SSH key login on port 22; the `root` account cannot log in with a password. The examples use the account `alice`, the host name `BOARD_HOSTNAME.local` and the screenshots show the test board `mo62a-demo`. Replace them with your own username and the board's host name or IP address. See [Find the board](#mo-os-network--find-the-board) if you do not know the address.

#### Log in with SSH {#mo-os-remote-access--log-in-with-ssh}

From a terminal on your computer, including PowerShell on Windows:

```bash
ssh alice@BOARD_HOSTNAME.local
```

If the `.local` name does not resolve, use the board's IP address instead, for example `ssh [email protected]`.

On the first connection, SSH shows the board's host key fingerprint and asks whether to continue. Before accepting it, compare the fingerprint with `ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub` run on the board's local or serial console (or inspect the matching host-key type). Type `yes` only when the fingerprints agree; later connections are checked against the saved key. Then enter your password. Nothing is displayed while you type it.

The recording below shows a first login and two checks on the board. The board prints a short `Debian GNU/Linux 13` banner before the password prompt. The board's network address has been replaced with a documentation example.

[![Terminal on a computer logging in to Mo62A over SSH, accepting the host key, entering a password and running hostname and whoami](images/mo62a-manual-a266473745b152e1.gif)](images/mo62a-manual-84f129abfac49557.png)

Type `exit` or press **Ctrl+D** to close the session.

!!! warning "warning"
    If you reinstall the image, the board gets a new host key and SSH refuses to connect with a `REMOTE HOST IDENTIFICATION HAS CHANGED` warning. Remove only the old entry, then connect again and check the new fingerprint:

    ```bash
    ssh-keygen -R BOARD_HOSTNAME.local
    ```

    Do this only when you know the board was reinstalled. An unexpected change can mean that you reached a different device.

#### Use SSH keys {#mo-os-remote-access--use-ssh-keys}

Key login avoids sending the account password. A protected private key may still require its passphrase unless an SSH agent has already unlocked it. Run these commands on your computer, not on the board.

**1. Create or reuse a key pair.** Check for an existing `~/.ssh/id_ed25519.pub` first. Reuse a suitable key, or choose a different filename; do not overwrite an existing private key. A passphrase protects the private key if your computer is lost; an SSH agent can remember it for the session.

```bash
ssh-keygen -t ed25519 -C "alice@workstation"
```

**2. Copy the public key to the board.** Enter your board password one last time:

```bash
ssh-copy-id alice@BOARD_HOSTNAME.local
```

Windows does not include `ssh-copy-id`. In PowerShell, use:

```powershell
type $env:USERPROFILE\.ssh\id_ed25519.pub | ssh alice@BOARD_HOSTNAME.local "mkdir -p ~/.ssh && chmod 700 ~/.ssh && cat >> ~/.ssh/authorized_keys && chmod 600 ~/.ssh/authorized_keys"
```

**3. Add a short name.** Append an entry to `~/.ssh/config` on your computer (`%USERPROFILE%\.ssh\config` on Windows):

```text
Host mo62a
    HostName BOARD_HOSTNAME.local
    User alice
```

Now `ssh mo62a` can log in without the board account password. A private-key passphrase prompt is separate and can be handled by your SSH agent. If you chose a different key filename, pass its public key with `ssh-copy-id -i PATH.pub` and add `IdentityFile PATH` to this SSH configuration. The same name works with `scp`, `sftp`, `rsync` and the tunnel commands below.

The recording below creates a key without a passphrase for brevity, installs it, and logs in by key and by the short name. Local paths are shown as `/home/you`.

[![Terminal on a computer creating an ed25519 key, copying it to Mo62A with ssh-copy-id, adding a Host entry and logging in without a password](images/mo62a-manual-9d93c73b9b3368a3.gif)](images/mo62a-manual-882ff015997f6fa8.png)

After key login works for every account that needs remote access, you can turn off password login on the board. See [Users & security settings](#mo-os-users-and-security) and keep a local desktop or serial console available while you change SSH settings.

#### Transfer files {#mo-os-remote-access--transfer-files}

The board includes the SFTP server and `rsync`. Run these commands on your computer. The examples use the `mo62a` short name from the previous section; without it, write `alice@BOARD_HOSTNAME.local` instead.

Copy a file to your home directory on the board, and copy a file back:

```bash
scp notes.txt mo62a:~/
scp mo62a:/etc/os-release ./mo62a-os-release
```

Synchronize a directory. `rsync` transfers only files that changed, so it is faster for repeated copies:

```bash
rsync -av --progress project/ mo62a:~/project/
```

The trailing `/` on `project/` copies the directory contents. Use `scp -r` for a one-off recursive copy, or `sftp mo62a` for an interactive session with `put`, `get` and `ls`. Graphical clients such as FileZilla or WinSCP also work: choose the **SFTP** protocol, port 22 and your board login.

[![Terminal on a computer copying files to and from Mo62A with scp, synchronizing a directory with rsync and listing the result](images/mo62a-manual-dc27c20ac3f36fa1.gif)](images/mo62a-manual-b03f090f53b8f3a4.png)

#### Use the desktop with VNC {#mo-os-remote-access--use-the-desktop-with-vnc}

VNC shows the XFCE desktop that is on the HDMI display and passes your keyboard and mouse to it. The steps below share that existing desktop with `x11vnc`. VNC traffic is not encrypted by itself, so the server listens only on the board and your computer reaches it through an SSH tunnel.

These steps were tested with a monitor connected and a user logged in to the desktop.

**1. Install x11vnc on the board.** Use SSH or the desktop terminal:

```bash
sudo apt update
sudo apt install x11vnc
```

**2. Set a VNC password.** Log in as the user who is signed in to the desktop, then run:

```bash
x11vnc -storepasswd
```

The password is saved in `~/.vnc/passwd`. VNC uses only the first eight characters, so do not reuse your login password.

**3. Start the server for the current desktop:**

```bash
x11vnc -display :0 -auth guess -localhost -rfbauth ~/.vnc/passwd -forever -shared
```

`-localhost` accepts connections only from the board itself, and `-forever` keeps the server running after a viewer disconnects. Leave this command running; press **Ctrl+C** to stop sharing the desktop.

**4. Open a tunnel from your computer.** In a new terminal on your computer:

```bash
ssh -N -L 5900:localhost:5900 mo62a
```

The command shows no output while the tunnel is open. Keep it running.

**5. Connect a VNC viewer to `localhost:5900`.** Use a viewer such as Remmina on Linux, or TigerVNC Viewer or RealVNC Viewer on Windows and macOS. Enter the VNC password when prompted.

[![Remmina on a computer asking for the VNC password of the Mo62A desktop connection](images/mo62a-manual-2772bc5f0fd34610.png)](images/mo62a-manual-2772bc5f0fd34610.png)

The board's desktop then opens in the viewer. The account name in the panel has been anonymized.

[![Mo62A XFCE desktop shown in Remmina on a computer through an SSH tunnel](images/mo62a-manual-ceff270ede477638.png)](images/mo62a-manual-ceff270ede477638.png)

When you finish, close the viewer, press **Ctrl+C** in the tunnel terminal and stop `x11vnc` on the board. If the viewer shows only a black screen, the display may be in power-saving mode; move the mouse in the viewer or wake the monitor.

#### Run one graphical application {#mo-os-remote-access--run-one-graphical-application}

X11 forwarding opens a single application from the board as a window on your computer, without sharing the whole desktop. Your computer needs an X server: Linux desktops include one, macOS needs XQuartz and Windows needs a separate X server.

```bash
ssh -X mo62a mousepad
```

The application runs on Mo62A and only its window is drawn on your computer. Close the window to end the command. The screenshot shows the Mousepad text editor started from a terminal on the computer.

[![Terminal on a computer running ssh -X to Mo62A, with the Mousepad window from the board displayed next to it](images/mo62a-manual-1f204d9ff802c192.png)](images/mo62a-manual-1f204d9ff802c192.png)

Forwarding sends every screen update over the network. It suits occasional tools and settings dialogs; use VNC for longer desktop work or video.

#### Access from outside your local network {#mo-os-remote-access--access-from-outside-your-local-network}

Do not forward port 22 or 5900 from a router to the board. Exposed SSH and VNC ports are scanned and attacked continuously. To reach the board from another site, connect your computer to the board's network through a VPN, such as your organization's VPN or a WireGuard tunnel, and then use the methods on this page as if you were on the local network.

#### Troubleshooting {#mo-os-remote-access--troubleshooting}

| Symptom | What to check |
| --- | --- |
| The connection times out | SSH reports `Connection timed out` or `No route to host`. Check that the board is powered and connected, and that your computer is on the same network. Try the IP address from the board's desktop or serial console. |
| The `.local` name does not resolve | SSH reports `Could not resolve hostname`. Use the IP address. `.local` names need mDNS on your computer and network; see [Find the board](#mo-os-network--find-the-board). |
| The connection is refused | SSH reports `Connection refused`. Check the SSH service on the board with `systemctl status ssh --no-pager`. |
| The host key has changed | SSH reports `REMOTE HOST IDENTIFICATION HAS CHANGED`. If the board was reinstalled, remove the old key with `ssh-keygen -R BOARD_HOSTNAME.local`. Otherwise, check that you reached the right device. |
| Key login asks for a password | Check that you copied the key for the same username, and that `~/.ssh` is `700` and `~/.ssh/authorized_keys` is `600` on the board. |
| The VNC viewer cannot connect | Keep the `ssh -L` tunnel and `x11vnc` running, and connect to `localhost:5900`, not to the board's address. |
| The VNC viewer shows a black screen | Wake the display by moving the mouse in the viewer, and check that a user is logged in to the desktop. |
| `ssh -X` cannot open a display | The application reports `cannot open display`. Start an X server on your computer and use `ssh -X`. Check that `echo $DISPLAY` shows a value in the forwarded session. |

#### Continue with Mo OS {#mo-os-remote-access--continue-with-mo-os}

- [Users & security settings](#mo-os-users-and-security): accounts, SSH settings and hardening.
- [Network](#mo-os-network): Ethernet, Wi-Fi and Bluetooth Low Energy.
- [Using Mo OS](#mo-os-using-mo-os): packages, services and safe shutdown.

### Users & security settings {#mo-os-users-and-security}

Mo OS is a standard Debian system: accounts, passwords, `sudo` and SSH use Debian tools. Kernel-dependent features such as firewall front ends still need board-specific verification. This page covers the settings that matter for a board that is reachable over the network, starting with the account created at first boot.

!!! info "Tested software"
    The account, password, `sudo` and SSH defaults on this page are those of **Mo62A image V1.1.3**, checked against the image source and on a V1.1.3 release candidate board in December 2026. The other procedures were tested on **V1.1.0** (built 2026-08-19), with Debian 13 (Trixie) and Linux 6.12.35.

#### Accounts created at first boot {#mo-os-users-and-security--accounts-created-at-first-boot}

The first boot reads `sysconfig.txt` from the `BOOT` partition and creates the account named there before the network starts (see [Pre-configure the board](#getting-started-install-os--3-pre-configure-the-board)). Its password comes from `user_password` or is typed on the serial console; from V1.1.3 there is no default password. This account:

- is a member of the `sudo` group, and `sudo` asks for the account's password;
- joins the hardware groups listed below, from `audio` to `i2c`, but not `docker`;
- receives the SSH public key from `user_ssh_key`, if one was set.

The `root` account stays locked, and the SSH server refuses root logins. Each board creates its own SSH host keys during the first boot.

!!! note "Images up to V1.1.1"
    Images up to V1.1.1 shipped a public default password, let the first account run `sudo` without a password and supported `root_password` and `root_ssh_key`. On a board still running such an image, change the password and follow [Require a password for sudo](#mo-os-users-and-security--require-a-password-for-sudo).

#### Password rules and lockout {#mo-os-users-and-security--password-rules-and-lockout}

From V1.1.3 these rules apply to every password set with `passwd`, also by an administrator:

- at least 12 characters from at least three classes: lowercase letters, uppercase letters, digits and other characters;
- no more than three identical characters in a row;
- no common dictionary words.

Five wrong passwords for an account within 15 minutes lock password login for that account for 10 minutes. During the lock, the correct password is refused as well, both for login and for `sudo`, while login with an SSH key keeps working. The lock ends by itself; an administrator can also check and clear it:

```bash
sudo faillock --user USERNAME
sudo faillock --user USERNAME --reset
```

The rules come from `/etc/security/pwquality.conf.d/90-mo62a.conf` and `/etc/security/faillock.conf`.

#### Change your password {#mo-os-users-and-security--change-your-password}

Run `passwd` as the user whose password you want to change. Enter the current password once and the new password twice. Nothing is displayed while you type.

```bash
passwd
```

`passwd -S` shows the account status: `P` means the password is set and usable, `L` means password authentication is locked; this does not disable every login method.

[![Mo62A terminal changing a user password with passwd and showing the account status with passwd -S](images/mo62a-manual-2d56be84e49941b9.png)](images/mo62a-manual-2d56be84e49941b9.png)

An administrator can set another user's password with `sudo passwd USERNAME`, or lock its password with `sudo passwd -l USERNAME`. SSH keys and other authentication methods may still permit access; review those separately when disabling an account.

#### Add users and grant permissions {#mo-os-users-and-security--add-users-and-grant-permissions}

Create a user, set a password and add the groups the user needs. Group membership takes effect at the next login.

```bash
sudo adduser --gecos 'Bob Example' --disabled-password bob
sudo passwd bob
sudo usermod -aG sudo,dialout,video,render bob
groups bob
```

[![Mo62A terminal creating the user bob, setting a password, adding groups with usermod and listing the result](images/mo62a-manual-8265d828b45724a5.png)](images/mo62a-manual-8265d828b45724a5.png)

Groups that control access to Mo62A hardware and services:

| Group | Grants access to |
| --- | --- |
| `sudo` | Administrative commands through `sudo` |
| `dialout` | Serial ports, including USB-to-UART adapters |
| `video`, `render` | Cameras, the display controller and the GPU |
| `audio` | Sound devices |
| `plugdev` | Removable USB devices |
| `netdev`, `bluetooth` | Changing network connections and Bluetooth settings from the desktop |
| `i2c`, `gpio` | I²C and GPIO character devices on the 40-pin header |
| `docker` | The Docker daemon, which is equivalent to root access |

The AI demos and the TI Edge AI runtime use `/dev/mem`, DMA heaps and the C7x remote processor. On the tested image these need root, so run them with `sudo` or through the supplied `edgeai-demo` launcher. Remove a user with `sudo deluser --remove-home USERNAME`.

#### Require a password for sudo {#mo-os-users-and-security--require-a-password-for-sudo}

From V1.1.3, `sudo` always asks for the password. On images up to V1.1.1, the first-boot account runs `sudo` without a password. This is convenient on a development bench, but any process running as that user can then become root. To require the user's password again on such an image, remove the drop-in file and check the result:

```bash
sudo rm /etc/sudoers.d/010-USERNAME-nopasswd
sudo -k
sudo -l
```

Replace `USERNAME` with the account name. `sudo -k` clears cached authentication and `sudo -l` lists the effective rules. Check for any remaining `NOPASSWD` entries. Membership in `sudo` normally requires a password on Debian, but another matching rule can override that policy.

#### Harden the SSH server {#mo-os-users-and-security--harden-the-ssh-server}

From V1.1.3, `/etc/ssh/sshd_config.d/00-mo62a.conf` already sets `PermitRootLogin no`, `PermitEmptyPasswords no` and `MaxAuthTries 3`. To allow key login only, set up key login first, as described in [Remote access](#mo-os-remote-access--use-ssh-keys), and confirm that it works for every account that needs remote access. Then put your settings in a drop-in file rather than editing `/etc/ssh/sshd_config`:

```bash
sudo tee /etc/ssh/sshd_config.d/50-local.conf <<'EOF'
PasswordAuthentication no
PermitRootLogin no
MaxAuthTries 3
EOF
sudo sshd -t && sudo systemctl reload ssh
sudo sshd -T | grep -E '^(passwordauthentication|permitrootlogin|maxauthtries) '
```

`sshd -t` checks the syntax before anything changes, `reload` applies the new settings without closing existing sessions, and `sshd -T` prints the values the server now uses.

!!! warning "warning"
    Keep your current SSH session open and log in from a second terminal to confirm that key login still works. If it fails, remove the drop-in file from the first session and reload again. Without a working key, a local desktop or the serial console is the only way back in.

[![Mo62A terminal writing an SSH drop-in file that disables password login, testing the configuration, reloading the service and showing the active values](images/mo62a-manual-f01a455fd616bb23.png)](images/mo62a-manual-f01a455fd616bb23.png)

To restore the previous settings, delete `/etc/ssh/sshd_config.d/50-local.conf`, then run `sudo sshd -t && sudo systemctl reload ssh`. Confirm the effective settings and a new login.

#### Enable a firewall {#mo-os-users-and-security--enable-a-firewall}

On the inspected board, the system nftables service is inactive, while Docker maintains its own tables. Use the dedicated `inet mo_host_filter` table below to filter traffic addressed to the host. It leaves other tables intact and does not control forwarded container ports. Review Docker's published ports separately.

!!! warning "Keep a recovery path"
    Keep a serial console or local desktop available, leave the current SSH session open and test a second SSH connection after applying changes. Do not combine this example with an existing firewall manager without reviewing the combined policy. An accept here cannot override a drop in another base chain.

!!! note "Mo62A kernel and service behavior"
    The V1.1.0 kernel lacks match modules needed by the installed `ufw` front end; `ufw enable` can leave the board unreachable. Also, Debian's stock `nftables.service` uses `nft flush ruleset` when stopped, which removes Docker rules too. Do not start, reload or stop that service to manage this example, and do not use a global `flush ruleset`.

**1. Review the rules and service.** Download [mo-host-filter.nft](https://developer.inhand.com/docs/downloads/security/mo-host-filter.nft) and [mo-host-filter.service](https://developer.inhand.com/docs/downloads/security/mo-host-filter.service) into a working directory on the board. Their contents are shown here:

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

The file replaces only its own table in one atomic transaction. It accepts established traffic, loopback, ICMP/ICMPv6, DHCP client replies, SSH and mDNS. Add a `tcp dport` or `udp dport` rule for every additional host service you expose. VNC through an [SSH tunnel](#mo-os-remote-access--use-the-desktop-with-vnc) needs no extra port.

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

**2. Install and check the files.** Run from the download directory:

```bash
sudo install -m 0644 mo-host-filter.nft /etc/mo-host-filter.nft
sudo install -m 0644 mo-host-filter.service /etc/systemd/system/mo-host-filter.service
sudo systemctl daemon-reload
sudo nft -c -f /etc/mo-host-filter.nft && sudo systemctl enable --now mo-host-filter
sudo nft list chain inet mo_host_filter input
```

`nft -c` checks without applying changes; the service also checks before each start or reload. Confirm a fresh SSH login and any required network services. After editing `/etc/mo-host-filter.nft`, use `sudo systemctl reload mo-host-filter`. To remove only this firewall, use `sudo systemctl disable --now mo-host-filter`; its stop command deletes only `inet mo_host_filter`.

!!! info "Validation boundary"
    On 2026-10-23, the example passed `systemd-analyze verify` and nftables syntax, apply, repeated-load and table-removal checks in an isolated network namespace on the Mo62A development board (Linux 6.12.35, nftables 1.1.3). An unrelated table survived each operation, and the host ruleset fingerprint was unchanged. This did not enable a persistent firewall on the board or test a reboot, DHCP renewal or forwarded container connectivity. Validate those paths for your deployment.

#### Keep the system updated {#mo-os-users-and-security--keep-the-system-updated}

Security fixes for Debian packages arrive through APT. Check for and install updates regularly as described in [Install Debian packages](#mo-os-using-mo-os--install-debian-packages), and follow the [release notes](#resource-download-release-notes) for Mo OS image updates that replace the kernel, firmware and AI runtime.

#### Troubleshooting {#mo-os-users-and-security--troubleshooting}

| Symptom | What to check |
| --- | --- |
| `sudo` says the user is not in sudoers | Add the user to the `sudo` group with `sudo usermod -aG sudo USERNAME` from an administrator account, then log in again. |
| A new group does not take effect | Group changes apply at the next login. Log out and back in, or start a new SSH session. |
| Password rejected after SSH hardening | `PasswordAuthentication no` is active. Log in with your key, or remove `/etc/ssh/sshd_config.d/50-local.conf` from a local or serial console and reload the service. |
| Unreachable after `ufw enable` | `ufw` is not supported on this kernel. From the local desktop or serial console, disable ufw with `sudo ufw disable`, inspect `sudo nft list ruleset` and restore the known-good host policy if necessary. Do not globally flush tables belonging to Docker or another manager. |
| `sshd -t` reports an error | Fix the drop-in file before reloading; the running server keeps the previous configuration until the reload succeeds. |
| The `.local` name stops answering | The firewall blocks mDNS. Keep `udp dport 5353 accept` in the `input` chain and reload `mo-host-filter`. |
| A service is blocked by the firewall | Run `sudo nft list chain inet mo_host_filter input` and add an `accept` rule for the port; compare with `ss -ltnu` to see which ports are listening. |

#### Related pages {#mo-os-users-and-security--related-pages}

- [Remote access](#mo-os-remote-access): SSH keys, file transfer and the desktop over VNC.
- [Secure boot & OP-TEE](#low-level-development-secure-boot): protecting the boot chain.
- [Vulnerability reporting](https://developer.inhand.com/docs/security/vulnerability-reporting/): how to report a security issue in Mo OS.

## System configuration — Mo 62A {#system-configuration}

Boot and storage, device tree overlays, first-boot configuration, and sleep and wake-up.

- [Storage & boot](#system-configuration-storage-and-boot) — How Mo62A boots from the microSD card: partition layout, the first-boot expansion, the boot entries in extlinux.conf and recovery when the board does not start.
- [Device tree overlays](#system-configuration-device-tree-overlays) — Enable I²C, UART, SPI, PWM or I²S on the Mo62A 40-pin header, or the CSI camera, by selecting a boot entry that loads the matching device tree overlay.
- [sysconfig.txt reference](#system-configuration-sysconfig-reference) — Every setting that Mo62A applies from sysconfig.txt on the first boot: account and password, host name, SSH key, locale, time zone, Wi-Fi and a static Ethernet address.
- [Sleep, wake-up & watchdog](#system-configuration-sleep-and-wake) — Put Mo62A into suspend-to-idle, wake it at a set time with the battery-backed RTC, why Deep Sleep is not offered, and how the PMIC watchdog behaves around sleep.

### Storage & boot {#system-configuration-storage-and-boot}

Mo62A boots from the microSD card. The boot ROM starts the bootloader chain from the card, U-Boot reads a text configuration from the `BOOT` partition, and the Linux kernel mounts the Debian root file system from the same card. This page explains that layout, what the first boot changes, and how to pick a different boot entry.

!!! info "Tested software"
    This page was tested on **Mo62A image V1.1.0** (built 2026-08-19), with Debian 13 (Trixie) and Linux 6.12.35, on a 32 GB microSD card. Sizes shown in the examples depend on the card.

#### Boot sequence {#system-configuration-storage-and-boot--boot-sequence}

1. The boot ROM in the AM62A SoC is strapped to boot from the microSD card (MMC1, 4-bit) with Ethernet as the fallback. There is no on-board eMMC or flash, so the card must be present.
2. The boot ROM loads `tiboot3.bin` to start the SPL boot chain, which continues with `tispl.bin` and `u-boot.img` from the `BOOT` partition.
3. U-Boot reads `extlinux/extlinux.conf` and loads the kernel `Image`, base device tree and overlays for the selected default entry. The current supplied configuration does not request an interactive menu; do not assume a countdown or numbered menu appears on the debug UART.
4. The kernel mounts the third partition as `/` and systemd starts Mo OS.

Boot progress is printed on the [debug UART](#getting-started-first-boot--serial-console) at 115200 baud. Nothing appears on HDMI until the kernel has started.

#### Partition layout {#system-configuration-storage-and-boot--partition-layout}

The flashing tool creates three MBR partitions:

| Partition | Device | File system | Size | Label | Contents |
| --- | --- | --- | --- | --- | --- |
| 1 | `/dev/mmcblk1p1` | FAT32 | 255 MiB | `BOOT` | Bootloaders, kernel, device trees, boot menu, `sysconfig.txt` |
| 2 | `/dev/mmcblk1p2` | swap | 4 GiB | `swap` | Swap space |
| 3 | `/dev/mmcblk1p3` | ext4 | Remaining space | `rootfs` | Debian root file system |

`BOOT` holds `tiboot3.bin`, `tispl.bin`, `u-boot.img`, the kernel `Image`, the device trees in `ti/` and the boot menu `extlinux/extlinux.conf`. It is mounted at `/boot/firmware` on the running system, so the menu and device trees can be edited from Mo OS. The terminal output below shows the layout on the tested card; `/` is already expanded to the end of the card.

```bash
lsblk -o NAME,SIZE,FSTYPE,LABEL,MOUNTPOINT /dev/mmcblk1
df -h / /boot/firmware
swapon --show
```

[![Mo62A terminal listing the three microSD partitions with lsblk, the free space with df and the active swap partition](images/mo62a-manual-726935c66d54b4cb.png)](images/mo62a-manual-726935c66d54b4cb.png)

#### What the first boot changes {#system-configuration-storage-and-boot--what-the-first-boot-changes}

From V1.1.3, the first power-on starts with account setup (`mo62a-enroll.service`) before the network starts. It creates the login account, sets its password from `sysconfig.txt` or the serial console, removes the password from `sysconfig.txt`, creates the SSH host keys and restarts the board. See [First boot](#getting-started-first-boot--2-power-on-and-wait).

After that restart, Mo OS runs `mo-62a-firstboot-install.service` once. It:

1. installs the packages bundled with the image that are not part of the base system;
2. grows the root partition to the end of the card and expands the ext4 file system online, so a 32 GB card gives about 25 GB for `/`;
3. processes `sysconfig.txt` from the `BOOT` partition and then removes the file. Deletion is not secure erasure of flash media; change any temporary password after setup.

On the running board the `BOOT` partition is mounted at `/boot/firmware` and readable only by root.

Do not treat the appearance of the login screen as proof that every first-boot step completed. Check the service status, logs and resulting settings. The logs are `/var/log/mo-62a-firstboot-install.log` and `/var/log/mo-62a-auto-config.log`. The settings themselves are described in [sysconfig.txt reference](#system-configuration-sysconfig-reference).

#### Boot entries {#system-configuration-storage-and-boot--boot-entries}

`extlinux/extlinux.conf` on the `BOOT` partition contains one `label` per boot entry and a `default` line that selects the entry U-Boot loads automatically. Every entry loads the same kernel and base device tree; they differ only in the device tree overlay that enables peripherals on the 40-pin header or the CSI camera.

List the entries and the current default with the `bootcfg` tool:

```bash
bootcfg list
bootcfg show
```

To make another entry the default, run `sudo bootcfg switch LABEL`. The tool backs up `extlinux.conf` to `extlinux.conf.bak`, asks for confirmation and reboots immediately.

[![Mo62A terminal listing the boot entries with bootcfg, then switching the default to microSD-uart5 and rebooting](images/mo62a-manual-bcfaef59c2ca4335.png)](images/mo62a-manual-bcfaef59c2ca4335.png)

The entries supplied with the image and the pins they use are listed in [Device tree overlays](#system-configuration-device-tree-overlays). Use `bootcfg` from a running system, or edit the `default` line with a text editor on a computer that can read the `BOOT` partition. Older images may present an interactive U-Boot menu; the current configuration must not be documented as always doing so.

!!! note "note"
    The CSI camera overlay is part of the `microSD-default` entry only. Peripheral entries such as `microSD-uart5` or `microSD-spi0` boot without the camera.

#### Back up and clone the card {#system-configuration-storage-and-boot--back-up-and-clone-the-card}

The whole card can be copied as an image from a computer. Shut the board down first, move the card to a card reader, and use the same tool you flashed with, or on Linux:

```bash
sudo dd if=/dev/sdX of=mo62a-backup.img bs=4M status=progress conv=fsync
```

Replace `/dev/sdX` with the card reader's device. A copy of the card boots on another Mo62A with the same host name, accounts and SSH host keys. For a fresh identity, flash the image again and use `sysconfig.txt`.

#### Troubleshooting {#system-configuration-storage-and-boot--troubleshooting}

| Symptom | What to check |
| --- | --- |
| Debug UART silent after power-on | First check power, the UART adapter voltage, wiring, serial port and 115200 8N1 settings. Silence alone does not identify a bootloader failure. Re-seat the card until it clicks, check that the `BOOT` partition contains `tiboot3.bin`, `tispl.bin` and `u-boot.img`, and re-flash if in doubt. |
| U-Boot starts but the kernel does not | Check `extlinux/extlinux.conf`: the `default` label must exist, and `Image` and the device tree files it names must be present in `BOOT`. Restore `extlinux.conf.bak` if a change broke the menu. |
| A 40-pin peripheral is missing | Run `bootcfg show`; the default entry may not include the overlay you need. See [Device tree overlays](#system-configuration-device-tree-overlays). |
| The camera is not detected | The current entry is not `microSD-default`. Switch back with `sudo bootcfg switch microSD-default`. |
| `/` is smaller than the card | Some difference is expected: BOOT and swap use space, and advertised GB differs from GiB. Compare the card and partition layout with `lsblk` and `df -h`. If unused space remains after the root partition, inspect `/var/log/mo-62a-firstboot-install.log` before considering the resize script; back up important data first. |
| The file system is reported read-only | Inspect `findmnt /` and `sudo journalctl -k -b` for I/O or ext4 errors. Back up readable data before further writes; check power and the card, and repair the file system offline from another system if appropriate. Do not force it writable or assume a reboot repairs corruption. |

#### Related pages {#system-configuration-storage-and-boot--related-pages}

- [Device tree overlays](#system-configuration-device-tree-overlays): the entries and overlays supplied with the image.
- [sysconfig.txt reference](#system-configuration-sysconfig-reference): every first-boot setting.
- [Install the OS](#getting-started-install-os): flashing the image.

### Device tree overlays {#system-configuration-device-tree-overlays}

The pins on the 40-pin header can be plain GPIO or a bus such as I²C, UART or SPI. Which function is active is decided at boot by a **device tree overlay** that U-Boot applies on top of the base device tree. Mo OS ships one overlay per function and one boot entry per overlay, so enabling a bus means selecting a different boot entry and rebooting. No kernel build or `dtc` run is needed.

!!! info "Tested software"
    This page was tested on **Mo62A image V1.1.0** (built 2026-08-19), with Debian 13 (Trixie) and Linux 6.12.35.

#### Boot entries and overlays {#system-configuration-device-tree-overlays--boot-entries-and-overlays}

Each entry in `extlinux/extlinux.conf` on the `BOOT` partition loads the base device tree `ti/k3-am62a7-mo-62a.dtb` plus the overlay named in its `fdtoverlays` line. The overlay files are `ti/k3-am62a7-mo-62a-NAME.dtbo`; the table shows the `NAME` part. The entries supplied with the image:

| Boot entry | Overlay | Linux device | Header pins |
| --- | --- | --- | --- |
| `microSD-default` | `cam-imx219` | CSI camera | Unreserved signal pins are GPIO; pins 27/28 are camera I²C; power/ground are not GPIO |
| `microSD-i2c0` | `exp-i2c0` | `/dev/i2c-3` (V1.1.2 and earlier: `/dev/i2c-0`) | 3 (SDA), 5 (SCL) — WKUP_I2C0 |
| `microSD-uart5` | `exp-uart5` | `/dev/ttyS3` | 8 (TXD), 10 (RXD) — UART5 |
| `microSD-spi0` | `exp-spi0` | SPI0 bus | 19 (MOSI), 21 (MISO), 23 (CLK), 24 (CS0), 26 (CS1) |
| `microSD-ehrpwm0` | `exp-ehrpwm0` | EHRPWM0 at `23000000.pwm` | 33 (EHRPWM0_A), 32 (EHRPWM0_B) |
| `microSD-audio` | `exp-audio` | WM8960 card | 3, 5 (I²C control); 12, 35, 38, 40 (I²S) |

Only `microSD-default` loads the camera overlay. The peripheral entries boot without the CSI camera, and pins 27 and 28 stay reserved for the camera I²C bus in every entry; do not drive them as GPIO. A combined overlay, `k3-am62a7-mo-62a-exp-periph.dtbo`, is also present in `BOOT/ti/` and enables all of the buses above at once, but it has no boot entry of its own; see [Add your own entry](#system-configuration-device-tree-overlays--add-your-own-entry).

The pin numbers, signal names and GPIO line numbers are in [Hardware interfaces](#hardware-development-hardware-interfaces--expansion-header).

#### Select an entry {#system-configuration-device-tree-overlays--select-an-entry}

Switch the default entry from Mo OS and reboot:

```bash
bootcfg list
sudo bootcfg switch microSD-uart5
```

`bootcfg switch` asks for confirmation and reboots immediately. After the reboot, confirm the active entry and that the peripheral node is enabled in the live device tree. UART5 is `serial@2850000`; its `status` reads `disabled` in the default entry and `okay` in `microSD-uart5`:

```bash
bootcfg show
tr -d '\0' < /proc/device-tree/bus@f0000/serial@2850000/status; echo
ls -l /dev/ttyS3
```

[![Mo62A terminal after rebooting into microSD-uart5: bootcfg show reports the entry, the UART5 device tree node is okay and /dev/ttyS3 exists](images/mo62a-manual-54b0f216df1a2d90.png)](images/mo62a-manual-54b0f216df1a2d90.png)

To return to the camera and all-GPIO configuration, run `sudo bootcfg switch microSD-default`.

Use `bootcfg` for normal entry selection. Older images may expose a numbered U-Boot menu on the [debug UART](#low-level-development-serial-console), but the current supplied configuration selects its default directly; do not rely on an interactive menu being displayed.

#### Add your own entry {#system-configuration-device-tree-overlays--add-your-own-entry}

The boot configuration is a text file. To add an entry, for example one that loads both the camera and the I²C overlay, copy an existing block in `/boot/firmware/extlinux/extlinux.conf`, give it a new `label` and list the overlays separated by spaces:

```text
label microSD-cam-i2c0
  append console=ttyS2,115200n8 earlycon=ns16550a,mmio32,0x02800000 root=/dev/mmcblk1p3 rw rootfstype=ext4 rootwait loglevel=7
  kernel /Image
  fdt    /ti/k3-am62a7-mo-62a.dtb
  fdtoverlays /ti/k3-am62a7-mo-62a-cam-imx219.dtbo /ti/k3-am62a7-mo-62a-exp-i2c0.dtbo
```

Then select it with `sudo bootcfg switch microSD-cam-i2c0`. Keep the `append`, `kernel` and `fdt` lines identical to the supplied entries, and combine only overlays that use different pins. Overlays that claim the same pins, such as `exp-i2c0` and `exp-audio`, cannot be loaded together.

!!! warning "warning"
    A typing error in `extlinux.conf` can stop the board from booting. Keep the original entries in the file, and remember that `bootcfg switch` leaves a copy in `extlinux.conf.bak`. If the board no longer boots, mount the `BOOT` partition on a computer and restore the file.

#### Build a custom overlay {#system-configuration-device-tree-overlays--build-a-custom-overlay}

The overlay sources (`.dtso`) and the base device tree live in the Mo62A repository under `board-support/ti-linux-kernel-6.12.35+git-ti-rt/arch/arm64/boot/dts/ti/`. Build them with the kernel's `make linux-dtbs` target, copy the resulting `.dtbo` into `BOOT/ti/` and reference it from a boot entry. See [Build from source](#low-level-development-build-from-source) and the [SDK README](https://github.com/inhandnet/Mo62A#47-known-dts-and-overlay-issues) for known overlay issues.

#### Troubleshooting {#system-configuration-device-tree-overlays--troubleshooting}

| Symptom | What to check |
| --- | --- |
| No bus device after switching | Run `bootcfg show` to confirm the entry took effect; the switch only applies after the reboot it performs. |
| The camera stopped working | The current entry is not `microSD-default`, which is the only supplied entry with the camera overlay. Switch back or add an entry that lists both overlays. |
| No boot after editing `extlinux.conf` | Shut down, mount the card's `BOOT` partition on a computer, and restore the saved configuration. Do not assume this image displays a recovery menu. |
| I²C bus numbers differ from an older guide | From image V1.1.3 the numbers are fixed in every boot entry: `i2c-0` to `i2c-2` are the on-board buses (camera bus on pins 27/28 = `i2c-2`), `i2c-3` is WKUP_I2C0 on pins 3/5 and `i2c-4` is the PMIC watchdog bus. Up to V1.1.2, `exp-i2c0` and `exp-audio` made WKUP_I2C0 `/dev/i2c-0` and moved the on-board buses up by one. |

#### Related pages {#system-configuration-device-tree-overlays--related-pages}

- [Storage & boot](#system-configuration-storage-and-boot): the `BOOT` partition and `bootcfg`.
- [Hardware interfaces](#hardware-development-hardware-interfaces): header pinout and GPIO line numbers.
- [GPIO & peripherals](#application-development-gpio-and-peripherals): using the buses from your programs.

### sysconfig.txt reference {#system-configuration-sysconfig-reference}

`sysconfig.txt` is a plain-text file on the `BOOT` partition of a freshly flashed card. On the first boot, Mo OS first sets the account password and removes it from the file, then restarts, applies the other settings and removes the file. This is the supplied first-boot preconfiguration workflow; afterwards, use the normal Mo OS tools described in [Users & security settings](#mo-os-users-and-security) and [Network](#mo-os-network).

!!! info "Tested software"
    This page describes the file shipped with **Mo62A image V1.1.3**, checked against the image source and on a V1.1.3 release candidate board. Images up to V1.1.1 shipped a public default password and root settings, which V1.1.3 removed. The current template is [`bin/sysconfig.txt`](https://github.com/inhandnet/Mo62A/blob/HEAD/bin/sysconfig.txt) in the Mo62A repository.

#### File format {#system-configuration-sysconfig-reference--file-format}

- One setting per line, written as `key=value`. Everything after the first `=` is the value, so a password may contain spaces or symbols. Do not add quotation marks.
- A line that starts with `#` is ignored. Remove the `#` to enable a setting.
- Edit the file on any computer: the `BOOT` partition appears as a removable drive after flashing. See [Pre-configure the board](#getting-started-install-os--3-pre-configure-the-board).
- Unknown keys are ignored. Spaces before the key or value are removed, and a file saved with Windows line endings is accepted.

#### Settings {#system-configuration-sysconfig-reference--settings}

##### Login account {#system-configuration-sysconfig-reference--login-account}

| Key | Default | Meaning |
| --- | --- | --- |
| `user_name` | `debian` (enabled) | Account to create: up to 31 lowercase letters, digits, `_` and `-`, starting with a letter, and not `root`. It joins the `sudo` group; `sudo` asks for the account's password. |
| `user_password` | off | Password for that account. There is no default: set it here or type it on the serial console during the first boot. At least 12 characters from at least three classes (lowercase, uppercase, digits, other), no more than three identical characters in a row, no common dictionary words. Removed from the file once it is set. |
| `user_realname` | off | Full name shown by the desktop. Defaults to the username. |
| `user_shell` | off (`bash`) | Login shell: `bash` or `zsh`. An unavailable shell falls back to `bash`. |
| `user_ssh_key` | off | One complete OpenSSH public key line, installed in the account's `~/.ssh/authorized_keys`. URLs are not accepted, and a line that is not a valid public key is not installed. |

The account also joins the `audio`, `video`, `render`, `input`, `plugdev`, `netdev`, `bluetooth`, `dialout`, `gpio` and `i2c` groups.

##### Root account {#system-configuration-sysconfig-reference--root-account}

The `root` account stays locked and cannot log in over SSH; use `sudo` from the login account. V1.1.3 no longer supports `root_password` and `root_ssh_key`. If the file contains them, they are ignored and removed together with `user_password`.

##### Host name {#system-configuration-sysconfig-reference--host-name}

| Key | Default | Meaning |
| --- | --- | --- |
| `hostname` | off (`Mo62A`) | Host name of the board, also announced as `HOSTNAME.local` on the local network. |

##### Locale and time zone {#system-configuration-sysconfig-reference--locale-and-time-zone}

| Key | Default | Meaning |
| --- | --- | --- |
| `locale` | off (`en_US.UTF-8`) | System locale, for example `en_US.UTF-8` or `de_DE.UTF-8`. The locale must be listed in `/etc/locale.gen`. |
| `timezone` | off (`Etc/UTC`) | Time zone name from the system list, for example `Europe/Berlin` or `Asia/Shanghai`. |

##### Wi-Fi {#system-configuration-sysconfig-reference--wi-fi}

| Key | Default | Meaning |
| --- | --- | --- |
| `wifi_ssid` | off | Network name to join on the first boot. |
| `wifi_password` | off | Its password. Required when `wifi_ssid` is set; otherwise Wi-Fi is skipped. |
| `wifi_country` | off (`CN`) | Two-letter regulatory domain, for example `CN`, `US` or `DE`. |

The connection is saved as a NetworkManager profile named `WiFi-SSID` and reconnects automatically on later boots.

##### Static Ethernet address {#system-configuration-sysconfig-reference--static-ethernet-address}

| Key | Default | Meaning |
| --- | --- | --- |
| `static_ip` | off (DHCP) | IPv4 address for the wired port. Setting it switches the port from DHCP to a static address. |
| `static_mask` | off | Netmask, either a prefix length such as `24` or dotted form such as `255.255.255.0`. |
| `static_gateway` | off | Default gateway. |
| `static_dns` | off | DNS server address. |

#### Example {#system-configuration-sysconfig-reference--example}

A file that creates a personal account with key login, names the board and sets the time zone:

```ini
user_name=alice
user_password=REPLACE_WITH_YOUR_VALUE
user_realname=Alice Example
user_ssh_key=ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAA... alice@workstation
hostname=mo62a-lab
timezone=Europe/Berlin
```

#### Check what was applied {#system-configuration-sysconfig-reference--check-what-was-applied}

After the restart, the first boot writes `/var/log/mo-62a-auto-config.log`. Review it for errors and check the resulting accounts, network connections and system settings; the final removal message alone does not prove every requested setting succeeded. Excerpt from a V1.1.3 release candidate board with `user_name`, `hostname` and `user_ssh_key` set:

```text
[mo-62a-config] Starting (2026-12-11T02:32:31+00:00); config=/boot/firmware/sysconfig.txt
[mo-62a-config] Parsed 3 active setting(s)
[mo-62a-config] Setting hostname to mo62a-lab
usermod: no changes
[mo-62a-config] Adding debian to device groups: audio,video,render,input,plugdev,netdev,bluetooth,dialout,gpio,i2c
[mo-62a-config]   installed SSH key -> /home/debian/.ssh/authorized_keys
[mo-62a-config] Config applied and /boot/firmware/sysconfig.txt removed (2026-12-11T02:32:32+00:00)
```

The host name is replaced with `mo62a-lab` in this excerpt. The password line had already been removed during account setup, so only three settings are counted. Removing `sysconfig.txt` does not securely erase its previous contents from flash media. Use a temporary setup password and change it after setup; avoid keeping copies containing credentials. After the first boot, `ls /boot/firmware/sysconfig.txt` reports that the file no longer exists. To apply a new `sysconfig.txt`, flash the card again; the settings are not re-read on later boots.

#### Troubleshooting {#system-configuration-sysconfig-reference--troubleshooting}

| Symptom | What to check |
| --- | --- |
| The board does not appear on the network after the first power-on | Account setup is waiting for a password on the serial console, because `user_password` was missing or rejected. Connect the [serial console](#low-level-development-serial-console) and set it there. |
| Login with the chosen password fails | Make sure the line had no quotation marks or trailing spaces. After five wrong passwords, password login stays locked for 10 minutes. An administrator can reset the password with `sudo passwd USERNAME`. |
| Wi-Fi did not connect | `wifi_password` is required with `wifi_ssid`. Check the SSID spelling and the country code, then connect manually as described in [Network](#mo-os-network--wi-fi). |
| The SSH key was not installed | The value must be one complete public key line; URLs are not accepted. Install it later with `ssh-copy-id`; see [Remote access](#mo-os-remote-access--use-ssh-keys). |
| The file is still on the card | The first boot did not complete. Check `/var/log/mo-62a-firstboot-install.log`. |

#### Related pages {#system-configuration-sysconfig-reference--related-pages}

- [Install the OS](#getting-started-install-os): flashing the image and editing the file.
- [Storage & boot](#system-configuration-storage-and-boot): what else happens on the first boot.
- [Users & security settings](#mo-os-users-and-security): changing accounts and passwords later.

### Sleep, wake-up & watchdog {#system-configuration-sleep-and-wake}

Mo62A can suspend to RAM using **suspend-to-idle**: processes are frozen, devices are suspended and the processor cores idle while the memory keeps its contents, so the board resumes where it stopped instead of booting again. The battery-backed RTC on the board can wake it at a set time. The AM62A's Deep Sleep mode is not offered; see [Why not Deep Sleep](#system-configuration-sleep-and-wake--why-not-deep-sleep). Images from **V1.1.3** also enable the PMIC watchdog, which resets the board if the system stops responding; it is paused while the board sleeps.

!!! info "Tested software"
    Tested in December 2026 on one Mo62A with the V1.1.3 kernel: 19 suspend-to-idle cycles of 30 s, each woken by the external RTC alarm and none before the alarm time. After wake-up, the camera demo, a VPAC scaler pipeline and AI inference on the C7x worked.

#### Sleep state {#system-configuration-sleep-and-wake--sleep-state}

`/sys/power/state` lists the states the kernel offers and `/sys/power/mem_sleep` the variant used for `mem`. On Mo62A, `mem` and `freeze` both select suspend-to-idle:

```bash
cat /sys/power/state      # freeze mem
cat /sys/power/mem_sleep  # [s2idle]
```

In suspend-to-idle, processes are frozen and devices suspended; the SoC stays powered and the cores idle. The board used about 1.79 W, compared with about 3.6 W when idle without a workload. The measurement conditions and readings are in [Power & thermal](#hardware-development-power-and-thermal--low-power-states).

#### Sleep for a set time {#system-configuration-sleep-and-wake--sleep-for-a-set-time}

`rtc0` is the battery-backed PCF85263 RTC. `rtcwake` sets its alarm and suspends the board; the command returns after the board has resumed.

```bash
sudo rtcwake -d rtc0 -m mem -s 60
```

`-s 60` sets the alarm 60 seconds after the command starts. Freezing processes and suspending devices takes part of that time, so the board itself sleeps slightly less than 60 seconds. In testing, `rtcwake` returned 1–2 s after the set time.

After the board resumes, confirm that the RTC alarm woke it:

```bash
cat /sys/power/pm_wakeup_irq
grep pcf85363 /proc/interrupts
```

The first command prints the interrupt that ended the last sleep. If it is the number in the first column of the second command's output, the RTC alarm woke the board. The RTC driver is called `pcf85363`; it also handles the PCF85263. `cat /sys/power/suspend_stats/success` counts completed suspend and resume cycles.

##### Keep other devices from waking the board {#system-configuration-sleep-and-wake--keep-other-devices-from-waking-the-board}

USB keyboards, mice and the USB controllers are wake-up sources by default, so a key press or mouse movement may end the sleep early. To rely on the RTC alarm only, list the enabled wake-up sources and disable the USB ones before sleeping:

```bash
for f in $(find /sys/devices -path '*/power/wakeup'); do
  [ "$(cat "$f")" = enabled ] && echo "${f%/power/wakeup}"
done
for f in /sys/bus/usb/devices/*/power/wakeup /sys/devices/platform/bus@f0000/f9*0000.dwc3-usb/power/wakeup; do
  echo disabled | sudo tee "$f" >/dev/null
done
```

The setting lasts until the next boot. All tests on this page disabled the USB wake-up sources this way; waking the board from a USB device was not tested.

#### What changes after wake-up {#system-configuration-sleep-and-wake--what-changes-after-wake-up}

- Devices resume one after another (`/sys/power/pm_async` is `0`), which keeps the resume order fixed. From the wake-up to `PM: suspend exit` took about 1.2–1.3 s.
- The Ethernet link comes back by itself. In testing it was up 2–7 s after `PM: suspend exit` when it negotiated 1 Gb/s, and 12–20 s after it when it negotiated only 100 Mb/s, which on the test bench happened at boot as well. In some cycles the link went down and up again before it stayed up, so network applications should retry rather than give up on the first failure.
- USB devices are reset and may be enumerated again, so their device names can change.
- The C7x DSP and the MCU R5F are stopped before sleeping and their firmware is started again on resume. Applications that talk to them over RPMsg must reconnect. The camera demo, a VPAC scaler pipeline and AI inference on the C7x worked after wake-up.
- The HDMI output restores its previous mode.

#### microSD card speed {#system-configuration-sleep-and-wake--microsd-card-speed}

From V1.1.3 the root microSD card runs in 3.3 V high-speed mode (50 MHz). The setting was introduced while Deep Sleep was tested on release candidates: in 1.8 V UHS mode the board could hang while the card was initialised again after Deep Sleep. V1.1.3 keeps it; UHS mode with suspend-to-idle was not tested. UHS-I cards work in this mode at lower transfer rates: on the test card, sequential reads (512 MiB, direct I/O) ran at 21.8–23.7 MB/s and writes (256 MiB, flushed) at 18.3–18.7 MB/s.

#### PMIC watchdog {#system-configuration-sleep-and-wake--pmic-watchdog}

The TPS65931211 PMIC has a watchdog on its own I²C bus (`/dev/i2c-4`). The `tps6594_qa_wdt` driver answers the PMIC while systemd feeds `/dev/watchdog-pmic`; if systemd stops responding for 60 seconds, the PMIC resets the board.

```bash
systemctl show -p RuntimeWatchdogUSec -p WatchdogDevice
w=/sys/class/watchdog/$(basename "$(readlink -f /dev/watchdog-pmic)")
cat $w/identity $w/state $w/timeout $w/bootstatus
```

- **During sleep** the driver returns the watchdog to its hold state before the system suspends and starts it again after user space has resumed. A hang between those two points is not detected.
- **After a watchdog reset** the next boot reports it: `dmesg | grep tps6594-qa-wdt` shows `previous reset was caused by the PMIC watchdog`, and `bootstatus` is `32` (card reset). In testing on a V1.1.3 release candidate, the board reset 62.6 s after the last keepalive.
- **To turn the watchdog off**, add a systemd drop-in and re-execute systemd; `state` then reads `inactive`. Delete the file and run `daemon-reexec` again to turn it back on:

```bash
sudo mkdir -p /etc/systemd/system.conf.d
printf '[Manager]\nRuntimeWatchdogSec=0\n' | sudo tee /etc/systemd/system.conf.d/90-watchdog-off.conf
sudo systemctl daemon-reexec
```

Timeouts other than 60 s were not tested.

#### Why not Deep Sleep {#system-configuration-sleep-and-wake--why-not-deep-sleep}

In the AM62A's Deep Sleep mode the main domain with the Cortex-A53 cores is powered off while the memory stays in self-refresh. On V1.1.3 release candidates the board used about 0.28 W in Deep Sleep. Released Mo62A images do not offer it, because the camera and AI pipelines stop working after it:

- Mo62A uses TI's Edge AI firmware for the device manager R5F (DM R5F). Besides managing power and resources for the SoC, this firmware runs the drivers of the vision pre-processing accelerator (VPAC), which the camera demo and TIOVX GStreamer elements such as `tiovxmultiscaler` use.
- On release candidates, the device manager stopped responding after the first VPAC job that followed a Deep Sleep cycle. Requests to it timed out, and the I²C bus with the PMIC, RTC and EEPROM and the audio controllers failed until the board was powered off. The same tests passed after suspend-to-idle, in which the main domain stays powered.
- TI documents this limitation. The [MCU+ SDK guide for the DM R5F](https://software-dl.ti.com/mcu-plus-sdk/esd/AM62AX/11_01_00_16/exports/docs/api_guide_am62ax/DEVELOP_AND_DEBUG_DMR5.html) states that Deep Sleep is not supported when the DM R5F also runs a general-purpose application, because the context of the peripherals it uses is lost. In [E2E thread 1466101](https://e2e.ti.com/support/processors-group/processors/f/processors-forum/1466101/processor-sdk-am62a-deep-sleep-error-on-linux-sdk-10-01-00-05), a TI engineer answers that the Edge AI Linux images do not support low-power modes because the device manager firmware and Linux cannot suspend and resume the C7x or the VPAC.

The V1.1.3 kernel therefore does not use the PSCI system-suspend call (kernel option `CONFIG_ARM_PSCI_NO_SYSTEM_SUSPEND`), and `mem` selects suspend-to-idle.

#### Limitations {#system-configuration-sleep-and-wake--limitations}

- Only the external RTC wake-up was tested.
- Only sleeps of 30 s were tested; longer sleeps were not.
- Deep Sleep and the I/O Only Plus DDR and Partial I/O modes of the AM62A are not offered.
- The MCU R5F runs the [MCU console](#real-time-cores-mcu-console) firmware by default. Firmware that synchronizes with the DM R5F and the C7x at start-up, such as the TI echo example, stops answering on the fifth start after a board boot; with it loaded, suspend-to-idle is refused after four cycles. See [Known issues](#real-time-cores-examples--the-ti-echo-example-hangs-after-repeated-reloads).
- TI's Processor SDK documentation states that its real-time Linux kernel does not support low-power modes. The Mo62A image uses a real-time kernel with suspend enabled; it was validated with the tests above, not with TI's.

#### Related pages {#system-configuration-sleep-and-wake--related-pages}

- [Power & thermal](#hardware-development-power-and-thermal): supply ratings and measured power.
- [Storage & boot](#system-configuration-storage-and-boot): the microSD layout and boot entries.
- [Device tree overlays](#system-configuration-device-tree-overlays): fixed I²C bus numbers from V1.1.3.
- [Real-time cores](#real-time-cores): the MCU R5F firmware.

## Application deployment — Mo 62A {#application-deployment}

This section explains how to deploy applications on the Mo 62A: run Docker containers, install partner applications, and check what has been tested on the board.

### Release package, source code and measured results {#application-deployment--release-package-source-code-and-measured-results}

The [Mo 62A V1.1.3 release](https://github.com/inhandnet/Mo62A/releases/tag/V1.1.3) publishes two manifests that distinguish what ships, what is available as source, and what was actually measured:

The measured checks were run on the V1.1.3-rc6 image, and on the rc6 root filesystem combined with a locally compiled kernel carrying the same patches.

| Scope | Status |
| --- | --- |
| Release package (`release.json`) | Shipped with the V1.1.3 release |
| Source code (mo-examples V1.0.2) | 8 examples available as source; they are not all covered by the V1.1.3 checks |
| Measured checks (`validation.json`) | 33 checks: 28 passed, 5 skipped. Image-flash (writing an image to a microSD card and booting from it) is skipped; image-static passed |

!!! note "note"
    Source availability is not a test result. The measured results in `validation.json` include the MCU console firmware start and stop checks.

For the tested software paths behind these results, see the [Works with Mo62A](#application-deployment-works-with-mo62a) page.

- [Containers](#application-deployment-containers) — Run Docker containers and Docker Compose services on Mo62A: the included Docker Engine, your first container, a web service that starts at boot, hardware access and troubleshooting.
- [Partner applications](#application-deployment-partner-applications) — Ready-made applications on Mo62A: Node-RED in a container, tested step by step, and the status of other ecosystem applications.
- [Works with Mo62A](#application-deployment-works-with-mo62a) — Tested software paths and integration candidates for Mo62A development.

### Containers {#application-deployment-containers}

Mo OS includes Docker Engine and Docker Compose, so applications packaged as containers run on Mo62A without any installation step. This page shows the included versions, runs a first container, deploys a web service that restarts with the board, and explains how containers reach the board's hardware.

!!! info "Tested software"
    This page was tested on **Mo62A image V1.1.0** (built 2026-08-19) with Docker Engine 26.1.5 and Docker Compose 2.26.1 from Debian 13. The board needs Internet access to pull images from a registry.

#### What is included {#application-deployment-containers--what-is-included}

| Component | Package | Notes |
| --- | --- | --- |
| Docker Engine 26.1 | `docker.io` | The `docker` service is enabled and starts at boot. |
| Docker Compose 2.26 | `docker-compose` | Used as `docker compose`. |
| Buildx | `docker-buildx` | Builds images on the board with `docker buildx`. |
| containerd | `containerd` | Container runtime used by Docker. |

Mo62A is an Arm 64-bit (`arm64`, also called `aarch64`) system. Pull images that provide an `arm64` variant; most official images on Docker Hub do. Images built only for `amd64` do not run.

The storage driver is `overlay2` on the microSD card, and cgroup v2 with the systemd driver is active. Image layers and container data count against the free space of the root file system; check it with `df -h /`.

#### Run your first container {#application-deployment-containers--run-your-first-container}

Docker commands need root or membership of the `docker` group. The examples use `sudo`.

```bash
docker --version && docker compose version
sudo docker run --rm hello-world
```

`docker run` pulls the image on first use, starts the container, prints its output and, with `--rm`, removes the container when it exits. The message confirms that the client, the daemon and the registry connection work and that the `arm64` variant was selected.

[![Mo62A terminal showing the Docker and Compose versions and the output of docker run hello-world](images/mo62a-manual-0373e4a9c27eae1b.png)](images/mo62a-manual-0373e4a9c27eae1b.png)

To let a user run Docker without `sudo`, add the account to the `docker` group and log in again:

```bash
sudo usermod -aG docker USERNAME
```

Membership of the `docker` group is equivalent to root access on the board, because a container can mount any host path. Grant it only to accounts you trust, as described in [Users & security settings](#mo-os-users-and-security--add-users-and-grant-permissions).

#### Run a service with Docker Compose {#application-deployment-containers--run-a-service-with-docker-compose}

Compose describes one or more services in a `compose.yaml` file and keeps them running. The example below serves a static page with nginx on port 8080 and restarts the container when the board reboots.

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

[![Mo62A terminal creating a compose.yaml for nginx, starting it with docker compose up, listing the service and fetching the page with curl](images/mo62a-manual-c5af7804cf5646c1.png)](images/mo62a-manual-c5af7804cf5646c1.png)

`ports` publishes container port 80 on port 8080 of the board, `volumes` makes the `html` directory available inside the container, and `restart: unless-stopped` makes Docker start the service again at boot until you stop it. From another computer on the network, open `http://BOARD_HOSTNAME.local:8080/`:

[![Terminal on a computer fetching the nginx page served by a container on Mo62A with curl](images/mo62a-manual-315d2350d9522ad4.png)](images/mo62a-manual-315d2350d9522ad4.png)

Useful Compose commands, run in the directory that holds `compose.yaml`:

```bash
sudo docker compose logs -f        # follow the service logs
sudo docker compose pull && sudo docker compose up -d   # update to a newer image
sudo docker compose down           # stop and remove the containers
```

Published ports are reachable from the whole network. Docker manages its own packet filter rules for them, so the [nftables rules](#mo-os-users-and-security--enable-a-firewall) on the board do not block published container ports.

#### Keep data outside the container {#application-deployment-containers--keep-data-outside-the-container}

Anything written inside a container is lost when the container is recreated. Store application data in a bind mount, as in the nginx example, or in a named volume:

```bash
sudo docker volume create app_data
sudo docker run -d --name app -v app_data:/data IMAGE
```

Named volumes live under `/var/lib/docker/volumes/` on the microSD card. Include them in your backups, or bind-mount a directory under `/home` instead so the data is visible as ordinary files.

#### Give a container access to hardware {#application-deployment-containers--give-a-container-access-to-hardware}

Containers do not see the board's devices by default. Pass the device files a container needs with `--device`, and add the container user to the matching group when the image does not run as root:

```bash
sudo docker run --rm -it --device /dev/ttyS3 --group-add dialout debian:trixie-slim bash
```

The same works for `/dev/i2c-*`, `/dev/spidev*`, `/dev/gpiochip*` and USB cameras (`/dev/video*`). Which devices exist depends on the selected [boot entry](#system-configuration-device-tree-overlays). Avoid `--privileged`: it exposes every device and disables most isolation.

The TI Edge AI runtime that drives the C7x accelerator needs `/dev/dma_heap`, `/dev/rpmsg*`, `/dev/mem` and the TI libraries from the Mo OS image, and the tested image runs the AI demos as root. Running accelerated inference inside a container is not covered by this page; run AI workloads on the host as described in [AI development](#application-development-ai), and use containers for the application logic around them.

#### Build an image on the board {#application-deployment-containers--build-an-image-on-the-board}

Docker Buildx builds images directly on Mo62A, which produces `arm64` images without cross-compilation:

```bash
sudo docker buildx build -t myapp:latest .
```

Builds compete with your application for CPU, memory and microSD throughput. For larger projects, build on a computer with `docker buildx build --platform linux/arm64` and copy the image with `docker save` and `docker load`, or push it to a registry.

#### Troubleshooting {#application-deployment-containers--troubleshooting}

| Symptom | What to check |
| --- | --- |
| Permission denied on the Docker socket | The message ends with `connect to the Docker daemon socket`. Use `sudo`, or add the user to the `docker` group and log in again. |
| The daemon is not running | `Cannot connect to the Docker daemon`. Check the service with `systemctl status docker --no-pager` and start it with `sudo systemctl start docker`. |
| Pulling an image times out | The board cannot reach the registry. Check Internet access and DNS with `curl -I https://registry-1.docker.io/v2/`; behind a proxy, configure it in a `docker.service` drop-in. |
| No `arm64` image variant | `no matching manifest for linux/arm64`: the image has no Arm 64-bit variant. Pick a multi-architecture image or build your own. |
| A published port is not reachable | Check `sudo docker compose ps` for the port mapping and that no other service uses the port on the board (`ss -ltn`). |
| The container cannot open a device | Pass it with `--device` and check the owning group with `ls -l /dev/DEVICE`; confirm the device exists in the current boot entry. |
| The root file system fills up | Remove unused images and containers with `sudo docker system prune`, and keep large data in a bind mount you can manage. |

#### Related pages {#application-deployment-containers--related-pages}

- [Partner applications](#application-deployment-partner-applications): ready-made applications that run in containers.
- [Users & security settings](#mo-os-users-and-security): the `docker` group and the firewall.
- [Storage & boot](#system-configuration-storage-and-boot): free space on the microSD card.

### Partner applications {#application-deployment-partner-applications}

This page collects deployment guides for applications from the Mo ecosystem. Each guide is added only after the application has been run on a Mo62A with the stated image. The overview of partners and their integration status is in [Works with Mo62A](#application-deployment-works-with-mo62a).

!!! info "Tested software"
    Node-RED was tested on **Mo62A image V1.1.0** (built 2026-08-19) with the `nodered/node-red` container image and Docker Engine 26.1. Other applications listed below have not been verified on Mo62A yet.

#### Status {#application-deployment-partner-applications--status}

| Application | Use | Status on Mo62A |
| --- | --- | --- |
| [Node-RED](#application-deployment-partner-applications--node-red) | Flow-based automation and dashboards | Tested in a container, guide below |
| Frigate | Network video recorder with object detection | Not verified; accelerated detection on the C7x is not available in Frigate |
| Mender | Over-the-air updates | Not verified |
| Viam | Robotics platform | Not verified |

#### Node-RED {#application-deployment-partner-applications--node-red}

Node-RED runs well in a container on Mo62A. The steps below keep its flows in a named volume so they survive container upgrades, publish the editor on port 1880 and restart the container with the board. Docker is included in Mo OS; see [Containers](#application-deployment-containers) for the basics.

**1. Create a volume and start the container:**

```bash
sudo docker volume create node_red_data
sudo docker run -d --name nodered --restart unless-stopped \
  -p 1880:1880 -v node_red_data:/data nodered/node-red
sudo docker ps
```

The first start downloads about 680 MB. `docker ps` shows the container as `health: starting` for a few seconds and then `healthy`.

[![Mo62A terminal creating the node_red_data volume, starting the Node-RED container and listing it with docker ps](images/mo62a-manual-69ad58e078f94cec.png)](images/mo62a-manual-69ad58e078f94cec.png)

**2. Open the editor.** On a computer in the same network, open `http://BOARD_HOSTNAME.local:1880/`. The editor loads with an empty flow; the named volume satisfies the warning about flow storage that Node-RED shows on first use.

[![Node-RED editor served from Mo62A, opened in a browser on a computer, showing the empty Flow 1 and the node palette](images/mo62a-manual-374b39d4dd435020.png)](images/mo62a-manual-374b39d4dd435020.png)

**3. Secure the editor.** The editor has no login by default, and port 1880 is reachable from the whole network. Before leaving Node-RED running, enable the admin login in `settings.js` inside the volume, or restrict the port to the board with `-p 127.0.0.1:1880:1880` and reach it through an [SSH tunnel](#mo-os-remote-access--use-the-desktop-with-vnc). See the [Node-RED security documentation](https://nodered.org/docs/user-guide/runtime/securing-node-red).

**4. Maintain the container:**

```bash
sudo docker logs -f nodered                 # follow the runtime log
sudo docker stop nodered && sudo docker start nodered
sudo docker pull nodered/node-red && sudo docker rm -f nodered   # then run step 1 again to upgrade
```

The flows stay in the `node_red_data` volume across these commands. To access serial ports or GPIO from nodes, pass the devices to the container as described in [Give a container access to hardware](#application-deployment-containers--give-a-container-access-to-hardware).

#### Related pages {#application-deployment-partner-applications--related-pages}

- [Containers](#application-deployment-containers): Docker and Docker Compose on Mo62A.
- [Works with Mo62A](#application-deployment-works-with-mo62a): ecosystem partners and integration status.

### Works with Mo62A {#application-deployment-works-with-mo62a}

Mo OS uses Debian on Arm64. Software availability, kernel features and accelerator support still need to be checked for the board and image in use. These entries distinguish documented tests from possible future integrations; inclusion does not imply partner certification or official support by another project.

#### Documented Mo62A paths {#application-deployment-works-with-mo62a--documented-mo62a-paths}

| Software | What was checked | Guide |
| --- | --- | --- |
| Docker / Compose | The commands and kernel-dependent limits described in the guide | [Containers](#application-deployment-containers) |
| Node-RED | Installation and a local flow on the documented image | [Partner applications](#application-deployment-partner-applications) |
| TI TIDL / ONNX Runtime | Selected model compilation and Python/C++ inference paths; compatibility is model-specific | [AI development](#application-development-ai) |
| TI MCU+ SDK / FreeRTOS | MCU R5F echo and console examples with documented reload limits | [Real-time cores](#real-time-cores) |

#### Integration candidates {#application-deployment-works-with-mo62a--integration-candidates}

Armbian images, Ultralytics model workflows, Frigate, Torizon, Zephyr, ROS 2 / micro-ROS, Edge Impulse, Viam and Mender are candidates for separate evaluation. These guides do not establish their board support, NPU integration, real-time behavior or production readiness. In particular, a container starting successfully does not prove that its detector uses TIDL.

For a concrete integration request, [contact InHand](https://developer.inhand.com/contact/) with the board, image, upstream version and required behavior.

## Application development — Mo 62A {#application-development}

Start with the interface you need: GPIO/UART/PWM loopbacks, IMX219 capture or the installed AI runtimes. The linked tutorials state what was tested and which parts remain unverified.

- [GPIO & peripherals](#application-development-gpio-and-peripherals): physical pin mapping, loopbacks and restoring the boot configuration.
- [Camera & video](#application-development-camera-and-video): camera discovery and repeated JPEG frame capture.
- [AI development](#application-development-ai): supplied models, inference APIs, compilation checks and performance.
- [Partner SDKs](#application-development-partner-sdks): installed development paths and third-party validation boundaries.

- [GPIO & peripherals](#application-development-gpio-and-peripherals) — Use the Mo62A 40-pin header with libgpiod, UART5 and PWM, reproduce the loopback tests, and identify the I²C and SPI interfaces.
- [Camera & video](#application-development-camera-and-video) — Develop camera pipelines on Mo62A: inspect V4L2/media topology, process Bayer through the ISP and capture reproducible JPEG frames without inference.
- [AI development](#application-development-ai) — 9 items
- [Partner SDKs](#application-development-partner-sdks) — Distinguish the verified on-board TI APIs from candidate third-party SDK integrations.

### GPIO & peripherals {#application-development-gpio-and-peripherals}

The 40-pin header exposes GPIO and multiplexed peripheral signals. This page starts with a GPIO loopback, then uses the same wiring to test UART5 and PWM after selecting their boot entries. Each test checks what arrives at an input pin, so a successful configuration command alone is not counted as a passing test.

!!! info "Tested software"
    The loopbacks were tested on Mo62A image V1.1.0 with Linux 6.12.35, libgpiod command-line tools 2.2.1, Python gpiod 2.2.0 and pyserial 3.5. GPIO, UART5 at 115200 baud and EHRPWM0_A at 50 Hz / 25% duty were verified. External I²C devices and SPI transfers were not tested for this page.

#### Connect the loopbacks {#application-development-gpio-and-peripherals--connect-the-loopbacks}

Shut down the board and disconnect power before wiring the header. Use the physical pin numbers in [Hardware interfaces](#hardware-development-hardware-interfaces--expansion-header), not BCM-style HAT numbers or Linux GPIO offsets. Connect these three pairs, then power on:

| Physical pins | Test | Boot entry |
| --- | --- | --- |
| 7 ↔ 11 | GPIO output read back through another GPIO input | `microSD-default` |
| 8 ↔ 10 | GPIO first; UART5 TX to RX after switching modes | `microSD-default`, then `microSD-uart5` |
| 33 ↔ 35 | GPIO first; EHRPWM0_A to a GPIO input after switching modes | `microSD-default`, then `microSD-ehrpwm0` |

!!! warning "warning"
    Header signals use 3.3 V logic. Do not connect a 5 V signal, a power pin or two actively driven outputs together. Pins 27 and 28 are reserved for the camera I²C bus. These loopbacks connect pins on the same board; an external peripheral also needs a common ground.

Use only the three boot entries above while these jumpers are fitted. In particular, the audio overlay uses pin 35 for I²S. The tests below run one at a time and release the resources they acquire.

#### GPIO: numbering and command line {#application-development-gpio-and-peripherals--gpio-numbering-and-command-line}

Check the boot entry and GPIO controllers:

```bash
bootcfg show
sudo gpiodetect
gpioset --version
```

If the entry is not `microSD-default`, run `sudo bootcfg switch microSD-default`. The command asks for confirmation and reboots. Reconnect before continuing.

The tested image enumerates the header controllers as follows. Confirm the controller names with `gpiodetect` if using another image; chip indices are not physical pin numbers.

| Physical pin | Controller and line offset | Function in this test |
| --- | --- | --- |
| 7 | `gpiochip1`, line 39 | GPIO0_39 |
| 11 | `gpiochip2`, line 23 | GPIO1_23 |
| 8 | `gpiochip2`, line 25 | GPIO1_25, or UART5 TX |
| 10 | `gpiochip2`, line 24 | GPIO1_24, or UART5 RX |
| 33 | `gpiochip2`, line 13 | GPIO1_13, or EHRPWM0_A |
| 35 | `gpiochip1`, line 91 | GPIO0_91 |

`gpiochip1` is `600000.gpio` and `gpiochip2` is `601000.gpio`. The MCU-domain controller is `gpiochip0` (`4201000.gpio`).

For a manual check of pins 7 and 11, hold pin 7 high in one terminal:

```bash
sudo gpioset -c gpiochip1 39=1
```

While that command is running, read pin 11 in a second terminal:

```bash
sudo gpioget --numeric -c gpiochip2 23
```

The expected value is `1`. Stop `gpioset` with **Ctrl+C**, run it again with `39=0`, and read pin 11 again; the expected value is `0`. After stopping the output command, explicitly return pin 7 to input:

```bash
sudo gpioget --numeric -c gpiochip1 39
```

With libgpiod 2.x, `gpioset` normally stays running to own the output line. `--hold-period` is a minimum hold time, not an instruction to exit after that time. A value is not guaranteed after the owning process exits.

#### GPIO: Python loopback {#application-development-gpio-and-peripherals--gpio-python-loopback}

Download [mo-docs-gpio-loopback.py](https://developer.inhand.com/docs/downloads/peripherals/mo-docs-gpio-loopback.py), copy it to the board and run it with all three jumpers fitted:

```bash
sudo python3 mo-docs-gpio-loopback.py
```

The script uses the libgpiod 2.x `request_lines`, `set_value` and `get_value` APIs. It requests all six pins as inputs first, drives `01011010` from one pin in each pair and compares the received bits, then reverses the direction. Both pins return to input before changing direction, so they are never deliberately driven against one another. A `finally` block returns all six pins to input before releasing the requests.

The terminal output below shows all six directional checks passing. The prompt is shortened, and the downloaded script was placed in `/tmp` for the test.

[![Mo62A GPIO loopback test with three physical pin pairs passing in both directions and all six lines returned to input](images/mo62a-manual-36a00f94523f3eb1.png)](images/mo62a-manual-36a00f94523f3eb1.png)

#### UART5: transmit and receive {#application-development-gpio-and-peripherals--uart5-transmit-and-receive}

Leave the 8 ↔ 10 jumper connected. Enable UART5 and reboot:

```bash
sudo bootcfg switch microSD-uart5
```

After reconnecting, confirm the live device-tree node as well as the device file:

```bash
bootcfg show
tr -d '\0' < /proc/device-tree/bus@f0000/serial@2850000/status; echo
ls -l /dev/ttyS3
```

The node status must be `okay`. `/dev/ttyS3` can exist in the default GPIO configuration too, so its existence alone does not confirm that UART5 is active.

Download [mo-docs-uart-loopback.py](https://developer.inhand.com/docs/downloads/peripherals/mo-docs-uart-loopback.py) and run:

```bash
sudo python3 mo-docs-uart-loopback.py
```

The script opens `/dev/ttyS3` at 115200 baud, 8 data bits, no parity and 1 stop bit, with software and hardware flow control disabled. It checks a 22-byte text message and a second payload containing every byte value from 0 to 255. Reads and writes have two-second timeouts; any mismatch fails the test, and the port closes on exit.

[![Mo62A UART5 node enabled after reboot and exact receive matches for text and all 256 byte values at 115200 baud](images/mo62a-manual-256eda4320582064.png)](images/mo62a-manual-256eda4320582064.png)

For an external UART device, connect board TX to device RX, board RX to device TX, and ground to ground. This header is a 3.3 V UART interface, not an RS-232 port. UART5 is separate from the [debug console](#getting-started-first-boot--serial-console).

#### PWM: verify the output with a GPIO input {#application-development-gpio-and-peripherals--pwm-verify-the-output-with-a-gpio-input}

Leave 33 ↔ 35 connected and select the PWM entry:

```bash
sudo bootcfg switch microSD-ehrpwm0
```

After reconnecting, locate the controller:

```bash
bootcfg show
for chip in /sys/class/pwm/pwmchip*; do
  readlink -f "$chip"
done
```

EHRPWM0 is the controller at `23000000.pwm`; channel 0 drives physical pin 33. Do not select a controller only because it is named `pwmchip0`: the fan controller at `23010000.pwm` is also present, and enumeration changes when EHRPWM0 is enabled.

Download [mo-docs-pwm-loopback.py](https://developer.inhand.com/docs/downloads/peripherals/mo-docs-pwm-loopback.py) and run:

```bash
sudo python3 mo-docs-pwm-loopback.py
```

The script locates EHRPWM0 by its hardware address, exports channel 0 and sets a 20,000,000 ns period with a 5,000,000 ns duty cycle: 50 Hz and 25%. GPIO0_91 on pin 35 records rising and falling edges. The median interval between rising edges gives the period; the median rising-to-falling interval gives the high time. The test requires at least ten complete cycles.

The terminal output below shows 60 edges and measured values of 50.00 Hz and 25.00%. This checks digital edge timing through the jumper; it is not an oscilloscope measurement of voltage levels or signal quality.

[![Mo62A EHRPWM0 channel 0 measured through GPIO pin 35 at 50 Hz and 25 percent duty, followed by resource cleanup](images/mo62a-manual-30a41eb319509f9a.png)](images/mo62a-manual-30a41eb319509f9a.png)

The script refuses to take over an already exported PWM channel. On exit it disables and unexports its channel and releases the GPIO input.

#### I²C and SPI {#application-development-gpio-and-peripherals--ic-and-spi}

These buses need their own overlay and suitable external wiring. No external I²C device or SPI loopback was connected for the tests above.

| Interface | Header pins | How to identify it |
| --- | --- | --- |
| WKUP_I2C0 | 3 (SDA), 5 (SCL) | Select `microSD-i2c0`; use `i2cdetect -l` to list adapters and check their controller identity before choosing a bus number |
| SPI0 | 19 (MOSI), 21 (MISO), 23 (clock), 24 (CS0), 26 (CS1) | Select `microSD-spi0`; inspect `/sys/bus/spi/devices/` and `/dev/spidev*` |

The three jumpers used on this page do not make an SPI loopback: that would require MOSI pin 19 connected to MISO pin 21. A Linux SPI controller also needs an appropriate child device and driver binding before a userspace `spidev` node is available.

For I²C, check the peripheral's voltage, pull-ups, address and register protocol before making transfers. `i2cdetect -l` lists adapters without probing device addresses; do not treat a blanket address scan or a write to an unknown register as a harmless connection test. Bus numbers can change with the selected overlay.

See [Device tree overlays](#system-configuration-device-tree-overlays) for the supplied entries and how pin ownership changes.

#### Restore the default configuration {#application-development-gpio-and-peripherals--restore-the-default-configuration}

After testing:

```bash
sudo bootcfg switch microSD-default
```

Reconnect and check `bootcfg show`. This returns pins 8/10 and 32/33 to GPIO and restores the camera overlay. Shut down and disconnect power before removing the jumpers or connecting another peripheral.

#### Troubleshooting {#application-development-gpio-and-peripherals--troubleshooting}

| Symptom | What to check |
| --- | --- |
| GPIO reports a busy line | Another process or a peripheral driver owns it. Stop your previous test and check `gpioinfo`; select the correct boot entry before requesting the pin. |
| GPIO always reads 0 or 1 | Check physical numbering, the paired input, and the controller/offset mapping. Ensure the output command is still running. Do not use BCM numbers as line offsets. |
| Python gpiod example fails at import or request creation | These examples use libgpiod 2.x. Check `python3 -c 'import gpiod; print(gpiod.__version__)'`; the older 1.x API is different. |
| UART receives nothing | Confirm `serial@2850000/status` is `okay`, pins 8 and 10 are connected, and no terminal program has the port open. |
| PWM produces no input edges | Confirm the EHRPWM0 controller address, channel 0 and the 33 ↔ 35 jumper. Pin 35 must be a GPIO input, not an I²S signal. |
| Camera disappears after a peripheral test | The supplied peripheral boot entries do not load the camera overlay. Restore `microSD-default`. |

#### Related pages {#application-development-gpio-and-peripherals--related-pages}

- [Hardware interfaces](#hardware-development-hardware-interfaces): connector orientation and the complete pin map.
- [Device tree overlays](#system-configuration-device-tree-overlays): selecting pin functions at boot.
- [Camera & video](#application-development-camera-and-video): CSI camera initialization and capture.

### Camera & video {#application-development-camera-and-video}

This is the application-development reference for camera acquisition and video processing, independent of a neural network. The worked pipeline takes Bayer frames through the TI ISP and saves 1920 × 1080 JPEG files without taking over HDMI. Use it to validate an application's input before adding inference, encoding or network transport.

For first-time hardware preparation, follow [Connect the IMX219 camera](#getting-started-first-npu-demo--1-connect-the-imx219-camera) and [Initialize and check the camera](#getting-started-first-npu-demo--2-initialize-and-check-the-camera). Those are the single setup instructions; this page starts with the connected, initialized camera. Stop any running preview or NPU demo before accessing the capture device. Disconnect power before changing the ribbon.

!!! info "Tested path"
    This procedure was tested on a V1.1.0 development installation with Linux 6.12.35. The current stack inventory reports GStreamer 1.26.2 and TI plugins 0.7.0; see the [measured version map](#resource-download-version-map), including development-patch boundaries. The V4L2 mmap capture path (`io-mode=2`) completed repeatedly with normal end-of-stream and two valid JPEG files. This is a frame-capture test, not a sustained frame-rate benchmark or a certification of every camera or codec.

#### Inspect capture interfaces and formats {#application-development-camera-and-video--inspect-capture-interfaces-and-formats}

Use the camera-enabled `microSD-default` boot entry for this pipeline. Peripheral-test entries do not all include the camera overlay; see [Device tree overlays](#system-configuration-device-tree-overlays) for selecting an entry. Inspect configuration before changing it; a capture test does not require an otherwise unnecessary reboot.

An application needs the capture node, sensor-control node and media-controller topology. The setup procedure creates aliases and records the discovered configuration in `/etc/csi-camera/csi-camera.conf`. On the tested board the capture alias resolves to `/dev/video2`; numeric nodes can change, so use the alias in application configuration.

| Node | Purpose |
| --- | --- |
| `/dev/video-imx219-cam0` | CSI image capture |
| `/dev/v4l-imx219-subdev0` | IMX219 sensor controls |
| `/dev/media0` | Media-controller topology on the tested image |

Inspect the actual devices and required plugins:

```bash
sudo v4l2-ctl --list-devices
sudo media-ctl -d /dev/media0 --print-topology
sudo gst-inspect-1.0 tiovxisp
sudo gst-inspect-1.0 jpegenc
```

The CSI node supplies Bayer data, not a ready-to-display RGB image. The pipeline must apply the sensor's ISP tuning before converting or encoding it. Codec devices and CSI devices can appear together in `v4l2-ctl`; do not choose a codec node as the camera source.

[![Live Mo62A V4L2 device and GStreamer codec-plugin discovery; enumeration does not demonstrate successful encoding](images/mo62a-manual-9e4da7972fadd740.png)](images/mo62a-manual-9e4da7972fadd740.png)

!!! note "note"
    The codec discovery screenshot comes from a development test system with earlier codec work. It shows what that system enumerated, not a stock-image support matrix. Finding an encoder plugin does not prove that encoding, format negotiation or a complete streaming application works.

#### Capture JPEG frames {#application-development-camera-and-video--capture-jpeg-frames}

Download [capture-jpeg-mmap.sh](https://developer.inhand.com/docs/downloads/camera/capture-jpeg-mmap.sh) and copy it to the board. Choose an output directory that does not already exist:

```bash
sudo bash capture-jpeg-mmap.sh /tmp/camera-capture-01
```

The script initializes the camera, processes 30 frames and retains the final two files. It refuses to reuse an existing output directory. The core pipeline is:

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

For direct use, complete the linked camera initialization, create a fresh output directory, and run GStreamer with root permissions as the downloaded script does. The helper repeats initialization internally so each capture uses the intended sensor configuration; it does not launch an AI demo.

| Stage | Work performed |
| --- | --- |
| `v4l2src` | Acquire 1920 × 1080 RGGB Bayer frames using mmap |
| `tiovxisp` | Apply the IMX219 DCC files through the TI ISP and output NV12 |
| `videoconvert` | Convert to a pixel format accepted by the JPEG encoder |
| `jpegenc` | Encode JPEG on the CPU; this is not the E5010 hardware encoder |
| `multifilesink` | Write numbered files and keep the newest two |

Expect `Got EOS`, pipeline cleanup and `file` output identifying `frame-28.jpg` and `frame-29.jpg` as 1920 × 1080 JPEG images. The capture shown below includes pipeline setup and processing; its duration is not a pure ISP or encoding benchmark.

[![Repeated mmap-based IMX219 capture completing with EOS and two valid 1920 by 1080 JPEG files](images/mo62a-manual-d76de2e735e58082.png)](images/mo62a-manual-d76de2e735e58082.png)

Open the files on the desktop, or copy them to your computer using your own SSH account and hostname. Check framing, focus and exposure as well as file validity. `/tmp` is temporary storage; copy any images you need to retain elsewhere. Review images for private information before sharing them.

To repeat the test, use a new directory such as `/tmp/camera-capture-02`. Stop one capture before starting another.

#### Buffer modes and display ownership {#application-development-camera-and-video--buffer-modes-and-display-ownership}

The example deliberately selects V4L2 mmap (`io-mode=2`). Do not change it to DMA-buffer import merely because another example uses that mode: the producer, ISP and downstream elements must agree on buffer allocation and layout. An earlier JPEG experiment using `io-mode=5` stalled on repeated starts; the mmap procedure above completed repeatedly. That observation does not establish a driver root cause or mean every DMA-buffer pipeline fails.

The saved-file pipeline leaves the desktop available. Replacing the file sink with `kmssink` introduces display ownership and permission requirements; it is not just a change of output filename. The installed `imx219-preview.sh` helper uses that separate path and stops LightDM, but HDMI preview was not revalidated for this page. Use the verified JPEG output to isolate capture problems and [Display & audio](#mo-os-display-and-audio) for display configuration.

#### Video codecs and streaming {#application-development-camera-and-video--video-codecs-and-streaming}

Camera acquisition, ISP processing, encoding, decoding and network transport are separate stages. This page verifies the first three stages only for software JPEG encoding.

| Task | Evidence and boundary |
| --- | --- |
| Camera-to-JPEG | Repeated mmap acquisition, TI ISP processing and CPU JPEG encoding verified here |
| Video-file inference | See the tested scenarios in [Run your first NPU demo](#getting-started-first-npu-demo); file decoding is a separate path |
| H.264 / H.265 encoding | Plugins were enumerated in the development environment; end-to-end encoding was not tested here |
| RTSP publishing | No validated RTSP server recipe is supplied on this page |
| USB cameras or another CSI sensor | Not tested by this IMX219 procedure; sensor format, driver and ISP tuning must be checked separately |

Do not replace `jpegenc` with a hardware codec element and assume the pipeline remains valid. Check accepted formats, buffer modes, resolution and actual output before adding transport or inference.

#### Troubleshooting {#application-development-camera-and-video--troubleshooting}

| Symptom | What to check |
| --- | --- |
| Capture alias is missing | Complete the linked [camera initialization](#getting-started-first-npu-demo--2-initialize-and-check-the-camera), confirm a camera-enabled boot entry, and inspect the media topology. |
| Camera is busy | Stop the application that owns it. `sudo fuser /dev/video-imx219-cam0` identifies users; do not kill unrelated video applications. |
| Permission denied or missing plugins as a normal user | Run the supplied procedure with `sudo`. Compare root plugin discovery before concluding that a plugin is absent. |
| Missing DCC files | Check both files under `/opt/imaging/imx219/linear/` and initialize the camera. Do not use tuning files for another sensor. |
| Pipeline stays at PLAYING without files | Check device ownership and use the tested `io-mode=2` path. Stop the stalled process before retrying; preserve its log if the problem repeats. |
| Files are valid but dark | Check lighting and sensor exposure/gain controls; file validity alone does not establish image quality. |
| Desktop is absent after preview | Exit the preview first, then check `systemctl status lightdm`. Restart it only after the preview has released the display. |

#### Related pages {#application-development-camera-and-video--related-pages}

- [Device tree overlays](#system-configuration-device-tree-overlays): camera and peripheral boot entries.
- [Run your first NPU demo](#getting-started-first-npu-demo): the single connection/initialization walkthrough and ready-made inference applications.
- [Inference APIs](#application-development-ai-inference-apis): feeding preprocessed input into an AI application.
- [Display & audio](#mo-os-display-and-audio): display configuration and ownership.

### AI development — Mo 62A {#application-development-ai}

Build a complete model-to-application workflow on Mo62A: install a fixed x86 toolchain, download a new TI YOLOX-tiny-lite model, calibrate/compile it, compare host and board outputs, then run a warehouse zone-occupancy application with JSON/CSV events and a recorded result video.

The [three-part walkthrough starts here](#application-development-ai-toolchain). It includes downloadable source and licensed inputs, actual compilation/target screenshots and repeated full-video results. This model is not included in the tested image's demo inventory. Its existing person class needs no activation replacement or retraining; new classes require their own training and validation.

#### Compatibility with Mo 62A V1.1.3 {#application-development-ai--compatibility-with-mo-62a-v113}

The 11 pre-compiled models in mo-models V1.0.3 have C7x inference records on the rc6 image of Mo OS V1.1.3. The models used in the tutorials are listed separately and are not part of that count; no additional models are claimed as compatible. What ships and what was validated in V1.1.3 is tracked on the [Application deployment](#application-deployment) section home.

The example is an illustrative offline application, not a safety-certified system or a customer case study. This section distinguishes TI's AM62A documentation, version-specific E2E guidance and local Mo62A results. Concept diagrams are not measured traces. TVM, LLMs and arbitrary custom-model exports remain explicitly unvalidated.

| Goal | Read next |
| --- | --- |
| Check the board and host versions | [Measured AI stack version map](#resource-download-version-map) |
| Understand CPU, ISP and C7x roles | [AI overview](#application-development-ai-overview) |
| Run a known-good model | [Pre-compiled models](#application-development-ai-model-hub), then [Inference APIs](#application-development-ai-inference-apis) |
| Prepare a matching host environment | [Set up the toolchain](#application-development-ai-toolchain) |
| Select a compatible model and weights | [Model preparation](#application-development-ai-compile-your-own-model--keep-architecture-and-weights-matched) |
| Evaluate a new graph | [Compile your own model](#application-development-ai-compile-your-own-model) and [Known issues](#application-development-ai-known-issues) |
| Turn detections into business events | [YOLO warehouse application](#application-development-ai-tutorial-yolo) |
| Measure the application | [Performance & benchmarks](#application-development-ai-benchmarks) |
| Explore CPU language models | [LLMs on CPU](#application-development-ai-llms-on-cpu), currently unvalidated |

- [AI overview](#application-development-ai-overview) — AM62A heterogeneous inference, CPU fallback, TI runtime paths and version compatibility, with explicit Mo62A verification boundaries.
- [Pre-compiled models](#application-development-ai-model-hub) — Inventory the supplied Mo62A model bundles and distinguish installation from reproducible inference measurements.
- [Inference APIs](#application-development-ai-inference-apis) — Use the verified supplied-model Python and C/C++ paths, with runtime compatibility, input checks and video-pipeline boundaries.
- [Set up the toolchain](#application-development-ai-toolchain) — Install an isolated x86 TI compiler and keep the model, runtime and C7x firmware on a tested compatibility baseline.
- [Compile your own model](#application-development-ai-compile-your-own-model) — Download a new TI YOLOX-tiny-lite model, prepare calibration data, compile on x86 and verify a complete AM62A deployment bundle.
- [YOLO: deployment and quantization](#application-development-ai-tutorial-yolo) — Turn a newly compiled YOLOX-tiny-lite model into a Mo62A warehouse zone-occupancy application with configuration, events and recorded output.
- [Known issues & error reference](#application-development-ai-known-issues) — Version-specific AM62A operator evidence, local unresolved failures and diagnostic checks without chip-wide conclusions.
- [Performance & benchmarks](#application-development-ai-benchmarks) — Reproduce Mo62A inference-call measurements and distinguish them from video throughput, CPU load and accuracy.
- [LLMs on CPU](#application-development-ai-llms-on-cpu) — Current verification status and memory checks for CPU language-model experiments on Mo62A.

#### AI overview {#application-development-ai-overview}

Mo62A uses the AM62A's C7x DSP with a Matrix Multiply Accelerator (MMA), TI's deep-learning accelerator, for TIDL-accelerated neural-network inference. The advertised 2 TOPS is a peak hardware capability, not application throughput. Arm Cortex-A53 cores still run application code and can execute network sections through a compatible CPU runtime. They are not guaranteed to remain idle. See [TI's AM62A peak-performance explanation](https://e2e.ti.com/support/processors-group/processors/f/processors-forum/1338450/am62a7-how-mma-2-tops-peak-performance-is-computed).

!!! info "Evidence and version scope"
    Local results refer to the Mo62A V1.1.0 development installation with TIDL `11_02_17_00` and TI ONNX Runtime 1.23.0, not a pristine TI EVM image. The `2026-08-19` value reported by `mo-version` is an image build field, not the GitHub release date. The diagrams explain software relationships; they are not traces or proof that every depicted path was tested on Mo62A.

##### Three things to know first {#application-development-ai-overview--three-things-to-know-first}

1. For TIDL acceleration, compile models on a matching x86 host, then deploy the graph, artifacts and application metadata together. Ordinary C/C++ applications can still be built on the board.
2. Use a compatible host/target combination. SDK, TIDL and runtime version numbers need not be identical; changing one component independently can break the integration.
3. CPU fallback is a runtime capability, not a universal rescue mechanism. An unsupported or custom operator still needs an implementation in the chosen CPU runtime.

##### The software stack {#application-development-ai-overview--the-software-stack}

[![Conceptual AM62A stack separating application code, OSRT CPU fallback, TI offload, native TIDL-RT and VPAC vision processing; not a measured call trace](images/mo62a-manual-40393fa414905a16.png)](images/mo62a-manual-40393fa414905a16.png)

| Path | Function | Verification boundary |
| --- | --- | --- |
| ONNX Runtime + TI execution provider | Dispatches supported subgraphs to TIDL; remaining supported operations can use the CPU provider | Supplied YOLOX models and a newly compiled 8210 warehouse application were tested |
| TFLite + TI delegate | Uses a different model/runtime integration | Board Python module is 2.12.1; installation is not proof every TFLite model passes |
| TVM runtime | Another TI-supported deployment path | Board module is 0.18.0; no new Mo62A TVM deployment is claimed |
| Native TIDL-RT | Runs compatible fully offloaded artifacts without an OSRT frontend | No OSRT CPU fallback; the board's `tidlruntime` Python package is not installed |
| TIOVX / vision plugins | Connects supported processing nodes and hardware services | Buffer reuse and CPU work depend on the application |

These distinctions follow the [pinned TI runtime overview](https://github.com/TexasInstruments/edgeai-tidl-tools/blob/11_02_17_00/README.md) and [TIDL-RT guide](https://github.com/TexasInstruments/edgeai-tidl-tools/blob/11_02_17_00/docs/tidlrt.md). The SDK 11.01 guide also describes the older Neo-AI DLR integration; an installed DLR 1.13 module is not evidence of a validated TVM 0.18.0 pipeline.

The VPAC provides vision functions such as ISP and scaling. This does not make an entire GStreamer application zero-copy or CPU-free. TI's [AM62A dataflows](https://software-dl.ti.com/processor-sdk-linux/esd/AM62AX/11_01_07_05/exports/docs/edgeai/edgeai_dataflows.html) distinguish OpTIFlow from Python/C++ applications using `appsink`, OSRT and OpenCV postprocessing.

##### Initialization and repeated inference {#application-development-ai-overview--initialization-and-repeated-inference}

[![Conceptual distinction between session initialization and repeated inference, with conditional CPU fallback and explicit timing boundaries](images/mo62a-manual-b46c18e1fdae67a1.png)](images/mo62a-manual-b46c18e1fdae67a1.png)

Initialization loads the model and artifacts and prepares resources. Repeated calls supply inputs, execute the selected runtime path and return outputs. Initialization and the first call can cost more than warmed-up calls, but there is no universal duration or single point at which every failure occurs. This follows [TI's inference guide](https://github.com/TexasInstruments/edgeai-tidl-tools/blob/11_02_17_00/docs/model_inference.md), not a function-by-function trace.

The [benchmark page](#application-development-ai-benchmarks) measures synchronous `session.run` on two supplied models. It excludes capture, input preparation, display and session creation. It is not a hardware-only C7x timer or end-to-end video FPS.

##### Subgraph partitioning {#application-development-ai-overview--subgraph-partitioning}

[![Conceptual partitioning between TIDL subgraphs and supported CPU operations; fewer subgraphs alone do not establish correctness or end-to-end speed](images/mo62a-manual-b9fcac0eab8ab254.png)](images/mo62a-manual-b9fcac0eab8ab254.png)

Offload depends on the particular graph, shapes, attributes and precision. Inspect compilation logs and the partition visualization, not just operator names. The [TI compilation guide](https://github.com/TexasInstruments/edgeai-tidl-tools/blob/11_02_17_00/docs/model_compilation.md) describes generated network/I/O binaries and runtime visualization.

The two supplied YOLOX models in our benchmark reported:

```text
Final number of subgraphs created are : 1, - Offloaded Nodes - 329, Total Nodes - 329
```

This confirms those runs' partitioning; it does not mean preprocessing, application postprocessing or data movement uses no CPU. Multiple subgraphs can be valid. Measure their performance alongside CPU sections, tensor transfers and the rest of the application.

The separately compiled [YOLOX-tiny-lite 8210 walkthrough](#application-development-ai-compile-your-own-model) reports 326/326 nodes in one TIDL subgraph and checks raw host/target outputs. Its [warehouse application](#application-development-ai-tutorial-yolo) adds CPU-side region rules and event recording. Different graph counts are not interchangeable performance metrics.

##### Compatible versions, not identical version strings {#application-development-ai-overview--compatible-versions-not-identical-version-strings}

[![Compatibility review of host tools, artifacts and target components using separate manifests rather than identical version strings](images/mo62a-manual-fe801eebbb696866.png)](images/mo62a-manual-fe801eebbb696866.png)

TI classifies `11_02_17_00` as a backward-compatible patch for AM62A SDK 11.01.07.05, with corresponding target firmware/library updates. That does not mean untouched older firmware accepts every newer artifact. Use the [pinned compatibility table](https://github.com/TexasInstruments/edgeai-tidl-tools/blob/11_02_17_00/docs/sdk_version_compatibility_table.md), the image's integration record and regression tests.

An incompatible change can require recompilation. TI explicitly requires it for the SDK 9.2 → 10.0 case in [this AM62A E2E answer](https://e2e.ti.com/support/processors-group/processors/f/processors-forum/1407278/sk-am62a-lp-model-maker-sdk-9-2-and-10-compatible); that is not a rule that every patch invalidates every older artifact.

##### Actual board inventory {#application-development-ai-overview--actual-board-inventory}

[![Actual Mo62A software inventory showing the TI runtime and available providers; an installation check, not proof of every runtime path](images/mo62a-manual-64e38ad6a2aeee43.png)](images/mo62a-manual-64e38ad6a2aeee43.png)

The current board uses Python 3.13.5, not the x86 toolchain's Python 3.10. Its TFLite module is 2.12.1, while TI's reference setup lists 2.12.0. See the [complete measured version map](#resource-download-version-map) for all runtime/plugin versions, six firmware/library hash comparisons and read-only checks. Keep installation evidence separate from conceptual diagrams and successful inference measurements; this is a development installation, not a pristine release-image manifest.

##### Where to go next {#application-development-ai-overview--where-to-go-next}

- [Pre-compiled models](#application-development-ai-model-hub): inventory and verification limits.
- [Inference APIs](#application-development-ai-inference-apis): Python, C/C++ and video integration.
- [Set up the toolchain](#application-development-ai-toolchain): version-pinned host setup.
- [Known issues](#application-development-ai-known-issues): operator evidence and diagnostics.

#### Pre-compiled models {#application-development-ai-model-hub}

The Mo62A installation includes compiled bundles derived from TI model-zoo entries. Use them as a starting point for the [demo launcher](#getting-started-first-npu-demo) and [inference APIs](#application-development-ai-inference-apis), checking each application's task and runtime support.

!!! info "Tested software"
    The inventory is from the V1.1.0 development installation with TIDL `11_02_17_00`. Installation, successful inference, accuracy and video integration are separate checks. Only the two models with downloadable raw timing records are assigned audited latency figures here.

##### Model catalog repository {#application-development-ai-model-hub--model-catalog-repository}

The machine-readable catalog of these bundles lives in the [mo-models](https://github.com/inhandnet/mo-models) repository and is published as [versioned releases](https://github.com/inhandnet/mo-models/releases). Its `models.json` records, for every entry, the task, runtime, input size, the TI model-zoo source file with its SHA-256, the TI pre-compiled AM62A artifact as an upstream reference, the Mo OS image and TIDL version it was compiled for, and whether a raw latency record exists. Following the TI model-zoo convention, the repository stores `.link` files (one URL per file) and no model binaries. The bundles below were compiled by InHand with TIDL `11_02_17_00`; InHand-hosted downloads are marked `pending-hosting` until a model server exists.

##### Models in the image {#application-development-ai-model-hub--models-in-the-image}

The bundles are available through `/opt/model_zoo/`. `edgeai-demo list` groups them by task. This is an inventory, not a claim that every model was retested in this audit:

| Task | Input resolution | Audit evidence | Model directory |
| --- | --- | --- | --- |
| Classification | 224×224 | Inventory | `ONR-CL-6360-regNetx-200mf` |
| Classification | 224×224 | Inventory | `TFL-CL-0000-mobileNetV1-mlperf` |
| Object detection | 416×416 | Raw timing + Python smoke test | `ONR-OD-8200-yolox-nano-lite-mmdet-coco-416x416` |
| Object detection | 512×512 | Inventory | `ONR-OD-8020-ssd-lite-mobv2-mmdet-coco-512x512` |
| Object detection | 640×640 | Raw timing + video demo | `ONR-OD-8220-yolox-s-lite-mmdet-coco-640x640` |
| Face detection | 640×640 | Inventory | `ONR-OD-8420-yolox-s-lite-mmdet-widerface-640x640` |
| Object detection | 320×320 | Inventory | `TFL-OD-2020-ssdLite-mobDet-DSP-coco-320x320` |
| Human pose | 640×640 | Inventory | `ONR-KD-7060-human-pose-yolox-s-640x640` |
| Semantic segmentation | 384×384 | Inventory | `ONR-SS-8690-fpnlite-aspp-regnetx400mf-ade20k32-384x384` |
| Semantic segmentation | 512×512 | Inventory | `ONR-SS-8610-deeplabv3lite-mobv2-ade20k32-512x512` |
| Semantic segmentation | 768×432 | Inventory | `ONR-SS-7618-deeplabv3lite-mobv2-qat-robokit-768x432` |

The names identify runtime/task families and model IDs. Inspect actual tensor metadata and `param.yaml`; names do not prove datatype, preprocessing or class mapping. TFLite models are not covered by the ONNX timing test.

[![Actual read-only Mo62A model-directory inventory and contents of the supplied nano bundle](images/mo62a-manual-098cb2900e7d92fd.png)](images/mo62a-manual-098cb2900e7d92fd.png)

##### Auditable timing results {#application-development-ai-model-hub--auditable-timing-results}

The [benchmark page](#application-development-ai-benchmarks) provides the script and 100 samples per model after five warm-up calls (the same raw records are kept under `benchmarks/results/` in [mo-models](https://github.com/inhandnet/mo-models)): nano mean 10.900 ms, small mean 40.402 ms. Both reported 329/329 offloaded nodes. These are synchronous inference-call timings with blank input, not accuracy or end-to-end video FPS.

[![Actual two-model benchmark capture corresponding to the downloadable raw timing records](images/mo62a-manual-37b04fe5648a0ad2.png)](images/mo62a-manual-37b04fe5648a0ad2.png)

##### Run a model {#application-development-ai-model-hub--run-a-model}

Pick a model by name or number with the demo launcher, which builds the camera or video pipeline for it:

```bash
edgeai-demo list
sudo edgeai-demo run ONR-OD-8200-yolox-nano-lite-mmdet-coco-416x416 --backend cpp --camera csi
```

For your own program, pass the model directory to the [Python or C/C++ API](#application-development-ai-inference-apis). Each directory contains:

| File | Content |
| --- | --- |
| `param.yaml` | Task type, input resolution, pre-processing (mean, scale, layout) and post-processing parameters used by the demo applications |
| `model/` | The ONNX or TFLite network, plus `.prototxt` meta files for detection models |
| `artifacts/` | Compiled network/I/O binaries and runtime-specific partition metadata |
| `config.yaml` | Recorded configuration where supplied; verify provenance and effective options before reuse |
| `dataset.yaml` | Application class/label mapping where required |

##### Models that are not included {#application-development-ai-model-hub--models-that-are-not-included}

`/opt/model_zoo/unsupported_models.txt` records specific excluded entries, including shape problems, high latency and a local importer failure. It does not establish architecture-wide restrictions. An ONNX segmentation entry is not necessarily an accuracy-equivalent replacement for a TFLite entry. See [Known issues](#application-development-ai-known-issues).

##### Add more models {#application-development-ai-model-hub--add-more-models}

For a complete tested example, follow [Set up the toolchain](#application-development-ai-toolchain), [Compile your own model](#application-development-ai-compile-your-own-model) and [the warehouse application](#application-development-ai-tutorial-yolo). They download TI YOLOX-tiny-lite 8210, which is not in the inventory above, and create new artifacts from separate calibration footage. The standalone project uses explicit code/configuration and `bundle.json`; it is not automatically a drop-in `edgeai-demo` entry with `param.yaml`.

The [TI AM62A model guide](https://software-dl.ti.com/processor-sdk-linux/esd/AM62AX/11_01_07_05/exports/docs/edgeai/inference_models.html) links to [TI's model zoo](https://github.com/TexasInstruments/edgeai-tensorlab/tree/main/edgeai-modelzoo). Select an AM62A bundle compatible with the target stack and runtime, preserve licenses and metadata, then validate the application. Matching one version string is insufficient. Use a new directory and retain the known-good baseline; see [Compile your own model](#application-development-ai-compile-your-own-model).

##### Related pages {#application-development-ai-model-hub--related-pages}

- [Run your first NPU demo](#getting-started-first-npu-demo): the launcher in use.
- [Inference APIs](#application-development-ai-inference-apis): loading a model directory from code.
- [Version map](#resource-download-version-map): the measured development-board stack and host/target differences; not a manifest for every image.
- [mo-models](https://github.com/inhandnet/mo-models): the catalog, compile scripts, benchmark records and compatibility baseline (`compat/compat.json`).

#### Inference APIs {#application-development-ai-inference-apis}

This page covers Python ONNX Runtime, the image's C/C++ SDK and GStreamer-based applications. Sharing a model-directory convention does not make all runtimes interchangeable: the graph, compiled artifacts, runtime and application metadata must agree. TI documents these boundaries in the [pinned runtime overview](https://github.com/TexasInstruments/edgeai-tidl-tools/blob/11_02_17_00/README.md).

!!! info "Tested software"
    Local evidence comes from the V1.1.0 development installation with TIDL `11_02_17_00`, TI ONNX Runtime 1.23.0 and the on-board Edge AI SDK. The examples use the supplied YOLOX-nano model. The current board has Python 3.13.5 and NumPy 2.2.4; these are not the x86 compiler environment. The [version map](#resource-download-version-map) records the complete target audit. The image's `2026-08-19` build field is not its GitHub release date.

##### Model directory layout {#application-development-ai-inference-apis--model-directory-layout}

The supplied application bundles follow this convention, consistent with [TI's AM62A deployment guide](https://software-dl.ti.com/processor-sdk-linux/esd/AM62AX/11_01_07_05/exports/docs/edgeai/inference_models.html#dnn-directory-structure):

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

Runtime-specific files can differ. Check the target SoC and the documented compatible software combination; a similar directory name alone does not establish compatibility. See [Set up the toolchain](#application-development-ai-toolchain).

##### Device access {#application-development-ai-inference-apis--device-access}

The local DMA-heap nodes are root-only, so these smoke tests use `sudo`. This is an installation-specific permission choice, not proof that every TIDL deployment must run as root. For a service, identify the required devices and grant controlled access. Do not use world-writable permissions or interpret a numeric `-16` as a unique permission diagnosis.

##### Python: ONNX Runtime with the TIDL execution provider {#application-development-ai-inference-apis--python-onnx-runtime-with-the-tidl-execution-provider}

Download [infer-yolox-nano.py](https://developer.inhand.com/docs/downloads/ai/infer-yolox-nano.py). It checks the TI provider, the expected static input, output shapes and finite values over three calls. Its core session setup is:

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

The I/O options follow the [TI 1.23 wrapper](https://github.com/TexasInstruments/edgeai-tidl-tools/blob/11_02_17_00/runtimes/tidl_wrapper/python/onnxrt/onnxrt_wrapper.py), which accounts for TIDL tensor changes. They do not excuse checking your own inputs and outputs. Graph optimization must remain consistent with the artifacts.

Run the complete download with `sudo python3 infer-yolox-nano.py`. This supplied model reports 329/329 offloaded nodes in one subgraph. The three completed blank-input calls below are a smoke test, not a detection-accuracy or performance result:

[![Actual Mo62A execution of the downloadable Python smoke test: full offload, three finite-output calls and normal system state afterward](images/mo62a-manual-3eaa90bd3374fda2.png)](images/mo62a-manual-3eaa90bd3374fda2.png)

Notes:

- This specific model takes NCHW `uint8` input. Read each model's `param.yaml` and tensor metadata; do not infer type, normalization or channel order from “lite” in its name.
- Keep `CPUExecutionProvider` available for supported CPU operations. It cannot execute a custom operator without an implementation.
- Separate session creation, first-call and warmed-up measurements. See [Benchmarks](#application-development-ai-benchmarks) for raw timing data.

An installed module is not a validated inference path. Do not replace the image's TI runtime with a generic ONNX Runtime wheel.

For meaningful image/video inputs rather than this blank-input smoke test, use the [new-model walkthrough](#application-development-ai-compile-your-own-model) and [zone-occupancy application](#application-development-ai-tutorial-yolo). That 8210 graph takes float32 RGB 0–255, unlike this supplied nano graph's uint8 input. Its downloadable `model.py` implements preprocessing, output decoding and bundle checks; `logic.py` and `run_video.py` add application events. Do not copy one model's tensor contract into another.

##### C/C++: the on-board Edge AI SDK {#application-development-ai-inference-apis--cc-the-on-board-edge-ai-sdk}

The image installs a C/C++ SDK so inference programs compile on the board without cross-compilation:

| Item | Location |
| --- | --- |
| Headers | `/usr/include/edgeai/` |
| Static libraries | `/usr/lib/edgeai/` |
| CMake package | `/usr/lib/cmake/EdgeAI/EdgeAIConfig.cmake` |
| TI runtime libraries | `/opt/ti/edgeai/lib/` |
| Examples and guide | `/usr/share/edgeai-cpp-examples/` (source maintained in [mo-examples](https://github.com/inhandnet/mo-examples/tree/master/products/mo62a/ai/edgeai-cpp)) |

The image-specific `find_package(EdgeAI)` configuration exposes `EdgeAI::edgeai`; additional application dependencies remain your responsibility. The supplied `hello_inference` example loads a model directory, runs inference and prints output tensors:

The installed SDK comment and older source guide still mention ONNX Runtime 1.15. That is stale documentation: the current C/C++ library's `OrtGetApiBase` reports 1.23.0, matching the Python runtime. Use the measured [version map](#resource-download-version-map), actual library resolution and model tests, not that comment, when selecting dependencies.

```bash
cpp_demo_dir=$(mktemp -d /tmp/mo62a-hello-inference.XXXXXX)
cp -a /usr/share/edgeai-cpp-examples/hello_inference/. "$cpp_demo_dir/"
cmake -S "$cpp_demo_dir" -B "$cpp_demo_dir/build"
cmake --build "$cpp_demo_dir/build" --parallel 2
sudo "$cpp_demo_dir/build/hello_inference" \
  -m /opt/model_zoo/ONR-OD-8200-yolox-nano-lite-mmdet-coco-416x416
```

The audit rebuilt this example in a new temporary directory and reran it successfully: 329/329 offloaded nodes, `dets` with 1000 `float32` elements and `labels` with 200 `int64` elements. This validates a blank-input example, not detection accuracy or every possible application.

[![Actual rebuilt Mo62A C++ example, resolved ONNX/YAML libraries, full node offload and two output tensors](images/mo62a-manual-299e004034967fdb.png)](images/mo62a-manual-299e004034967fdb.png)

Configuration emitted a CMake warning that `/opt/ti/edgeai/lib` could hide the system `libyaml-cpp.so.0.8`. `ldd` resolved the executable's YAML and ONNX libraries under that TI directory, and this run passed. The warning is not claimed fixed; inspect actual library resolution when changing the SDK or application dependencies.

The minimal linking pattern is:

```cmake
cmake_minimum_required(VERSION 3.16)
project(my_infer CXX)
set(CMAKE_CXX_STANDARD 17)
find_package(EdgeAI REQUIRED)
add_executable(my_infer main.cpp)
target_link_libraries(my_infer PRIVATE EdgeAI::edgeai)
```

The API is TI's `edgeai-dl-inferer` (`#include <ti_dl_inferer.h>`): create a `DLInferer` from the model directory, fill its input buffers, call `run()` and read the outputs. `app_edgeai` in the same directory is the complete camera-to-HDMI application, and `DEV_GUIDE.md` documents the SDK in detail.

##### GStreamer pipelines {#application-development-ai-inference-apis--gstreamer-pipelines}

The launcher and `edgeai-gst-apps` build video applications from YAML input/model/output settings. The tested Python/C++ paths combine GStreamer, inference and application-side processing. They must not be described as universally zero-copy or guaranteed fastest. [TI's sample-app guide](https://software-dl.ti.com/processor-sdk-linux/esd/AM62AX/11_01_07_05/exports/docs/edgeai/sample_apps.html) distinguishes these from OpTIFlow. [Run your first NPU demo](#getting-started-first-npu-demo) documents the actual Mo62A pipelines and development-environment changes.

##### Troubleshooting {#application-development-ai-inference-apis--troubleshooting}

| Symptom | What to check |
| --- | --- |
| `Create state function failed -1` | Read preceding target diagnostics; check versions, model integrity, operators, memory and shared-resource state. |
| Permission error | Check the named device and process identity; numeric codes alone do not establish a permissions fault. |
| `Unexpected input data type` | Match the type reported by `get_inputs()`; many models take `uint8`, not `float32`. |
| Fewer offloaded than total nodes | Inspect CPU operations and runtime support, then validate correctness and timing. |
| Slow initialization or first call | Measure initialization separately; investigate stalls instead of assuming all delays are normal. |
| Concurrent pipelines conflict | Inspect resource ownership, caps and queues; stop the other test gracefully to isolate the issue. |

##### Related pages {#application-development-ai-inference-apis--related-pages}

- [Pre-compiled models](#application-development-ai-model-hub): what is in `/opt/model_zoo`.
- [Set up the toolchain](#application-development-ai-toolchain): compiling models on a PC.
- [Known issues & error reference](#application-development-ai-known-issues).
- [mo-examples](https://github.com/inhandnet/mo-examples): the C/C++ examples, the Python smoke test and the zone-demo application scripts as versioned source.

#### Set up the toolchain {#application-development-ai-toolchain}

This is step 1 of the warehouse zone-occupancy example: install the x86 tools here, [compile a new model bundle](#application-development-ai-compile-your-own-model), then [deploy the business application](#application-development-ai-tutorial-yolo). No GPU, activation replacement or retraining is needed for the model's existing `person` class.

TI's official repository is [TexasInstruments/edgeai-tidl-tools](https://github.com/TexasInstruments/edgeai-tidl-tools), with a plural `tools`. The [AM62A model guide](https://software-dl.ti.com/processor-sdk-linux/esd/AM62AX/11_01_07_05/exports/docs/edgeai/inference_models.html#import-custom-models) places model compilation on an x86 host. The board runs the result; ordinary C/C++ application compilation on Mo62A is a different task.

##### Select a compatible combination {#application-development-ai-toolchain--select-a-compatible-combination}

!!! warning "One tested compatibility baseline"
    Treat the x86 compiler, graph, compiled artifacts, target runtime/provider libraries and C7x firmware as one deployment set. Updating one component alone can cause loading or inference failures. Matching only the ONNX Runtime version string is insufficient: the generic PyPI wheel does not contain TI's provider.

    Alignment means a tested combination, not an identical number on every component. Do not replace the board's Python or NumPy with the host versions.

| Component | Pinned baseline | Location |
| --- | --- | --- |
| TI source | `11_02_17_00`, commit `d2be7203e5680298d7f54bcbd38e299d1bc22bfd` | x86 host |
| AM62A compiler | `REL.TIDL.11.02.17.00`, commit `6f5289fd1c17cf03ff21caa842c9706a06e11fcc` | x86 host |
| Host Python / runtime | Python 3.10; TI ONNX Runtime 1.23.0 | Isolated virtual environment |
| Host data libraries | NumPy 1.23.0, ONNX 1.14.0, OpenCV 4.10.0.84 wheel | Isolated virtual environment |
| Target | V1.1.0 development installation; Python 3.13.5, TI ONNX Runtime 1.23.0, NumPy 2.2.4, OpenCV 4.10.0 | Mo62A |
| Target firmware / libraries | Selected C7x firmware and five runtime libraries matched TI's `11_02_17_00` archives | Mo62A |

The [measured version map](#resource-download-version-map) records the inventory and binary comparisons. It is not a pristine release-image manifest. TFLite 2.12.1, TVM 0.18.0 and DLR 1.13.0 are also installed on that board, but are not used by this ONNX example; their presence does not validate those paths.

The [TI compatibility table](https://github.com/TexasInstruments/edgeai-tidl-tools/blob/11_02_17_00/docs/sdk_version_compatibility_table.md) associates this patch with AM62A SDK 11.01.07.05 and corresponding target updates. Do not run TI's target updater blindly on Mo OS: it replaces libraries and firmware. Preserve the tested integration.

##### Prepare an isolated x86 environment {#application-development-ai-toolchain--prepare-an-isolated-x86-environment}

The pinned versions used below (TI repository tag, compiler release, host Python, target firmware directory) are maintained as `toolchain/versions.json` in the [mo-tools](https://github.com/inhandnet/mo-tools) repository, together with the host setup scripts under `toolchain/host-setup/`. The downloads on this page are the same files.

TI's CPU Docker recipe uses Ubuntu 22.04 and Python 3.10. This walkthrough was exercised on x86 Ubuntu 24.04.4 with a separately installed Python 3.10.20. That observation is not a claim that TI supports every OS combination. Consult the [TI Docker instructions](https://github.com/TexasInstruments/edgeai-tidl-tools/blob/11_02_17_00/scripts/docker/README.md) for its reference environment.

Provide Python 3.10 with `venv`, Git, curl, tar, a C++ runtime and TI's required host libraries (`libyaml-cpp` and GLib). On Ubuntu 22.04 an administrator can install prerequisites with:

```bash
sudo apt-get update
sudo apt-get install git curl tar libyaml-cpp-dev libglib2.0-dev python3.10-venv
```

Ubuntu 24.04's default Python is not 3.10. Do not replace its system interpreter or assume the command above provides 3.10 there: provision it separately or use the reference container. If a managed Python omits `ensurepip`, its existing pip must support `--python` to bootstrap only the new virtual environment.

Download [the complete source/input archive](https://developer.inhand.com/docs/downloads/ai/mo62a-zone-demo.tar.gz) and [its checksum](https://developer.inhand.com/docs/downloads/ai/mo62a-zone-demo.tar.gz.sha256) into one directory on the x86 host. It includes scripts, two prepared CC BY 4.0 clips, configuration, tests and attribution. It contains no TI tools or model weights.

```bash
sha256sum -c mo62a-zone-demo.tar.gz.sha256
tar -xzf mo62a-zone-demo.tar.gz
cd zone-demo
bash setup_host.sh ./host
source ./activate_host.sh ./host
python -m pip check
```

Use a new directory. Setup refuses to replace an existing `host`. It clones the official source and checks its commit, creates a virtual environment, installs the pinned TI wheel and dependencies, and downloads/checks the AM62A tool archive. It does not use sudo, modify global pip or access the board. Review [setup_host.sh](https://developer.inhand.com/docs/downloads/ai/zone-demo/setup_host.sh) and [requirements-host.txt](https://developer.inhand.com/docs/downloads/ai/zone-demo/requirements-host.txt) before running downloaded code.

[![Actual inspection of the new x86 environment: TI source, compiler version, Python, execution providers and dependency check](images/mo62a-manual-fa2342bc21d43c5d.png)](images/mo62a-manual-fa2342bc21d43c5d.png)

Activation prints runtime `1.23.0` and requires `TIDLCompilationProvider`. The expected list also contains `TIDLExecutionProvider` and `CPUExecutionProvider`. Listing a provider is an installation check, not evidence that an arbitrary graph will compile or execute.

##### Reactivate and verify the environment {#application-development-ai-toolchain--reactivate-and-verify-the-environment}

In every new x86 shell, enter the extracted `zone-demo` directory:

```bash
source ./activate_host.sh ./host
git -C host/edgeai-tidl-tools rev-parse HEAD
cat host/tidl_tools/version.txt
python --version
python -c "import onnxruntime as o; print(o.__file__); print(o.__version__); print(o.get_available_providers())"
```

The compiler must report `BRANCH=REL.TIDL.11.02.17.00` and the binary commit above. Activation sets `SOC=AM62A`, `TIDL_TOOLS_PATH` and the tool library search path. Do not install generic `onnxruntime` into this environment or install host requirements on the board.

The floating-point reference can use `--backend cpu` in this same TI environment: the application explicitly selects `CPUExecutionProvider`. Training/export packages for other models belong in a separate environment.

##### Track upstream without changing the deployment baseline {#application-development-ai-toolchain--track-upstream-without-changing-the-deployment-baseline}

These commands inspect official upstream state without switching the checked-out source or installing packages:

```bash
git -C host/edgeai-tidl-tools remote get-url origin
git -C host/edgeai-tidl-tools fetch origin
git -C host/edgeai-tidl-tools ls-remote --tags origin
git -C host/edgeai-tidl-tools describe --tags --exact-match HEAD
```

The origin should be `https://github.com/TexasInstruments/edgeai-tidl-tools.git`. Keep the tag fixed for this tutorial. Do not routinely run `git pull` and setup in a working environment. Evaluate a new release separately against its AM62A compatibility table, required target updates and regressions.

##### What compilation produces {#application-development-ai-toolchain--what-compilation-produces}

[![Conceptual workflow from matched x86 calibration and compilation through complete bundle transfer to target validation](images/mo62a-manual-78a80c6c7dff5b38.png)](images/mo62a-manual-78a80c6c7dff5b38.png)

Keep the original graph, matching detection metadata, network/I/O binaries, runtime metadata, checksums and settings together. An exit status or artifact directory is not sufficient proof of success: inspect diagnostics, compare host outputs, then validate the board using [Compile your own model](#application-development-ai-compile-your-own-model).

##### Calibration and precision {#application-development-ai-toolchain--calibration-and-precision}

The example uses 32 frames from a separate clip and three calibration iterations, with 8-bit base quantization and TI's selected 16-bit outputs. It is mixed precision, not an all-8-bit claim. The source architecture and activations are unchanged. Neither 32 frames nor full offload establishes production accuracy.

See the [quantization guide](https://github.com/TexasInstruments/edgeai-tidl-tools/blob/11_02_17_00/docs/quantization.md), [compilation options](https://github.com/TexasInstruments/edgeai-tidl-tools/blob/11_02_17_00/docs/model_compilation.md) and [AM62A operator evidence](#application-development-ai-known-issues). Do not copy tensor names or head metadata to a different graph.

##### Application builds and upgrades {#application-development-ai-toolchain--application-builds-and-upgrades}

The on-board SDK can build C/C++ applications around an already compiled model; see [Inference APIs](#application-development-ai-inference-apis). For an intentional AI-stack update:

1. Save the known-good model and image/configuration. Record compiler identities, runtime imports, resolved libraries and C7x firmware hashes.
2. Review AM62A compatibility and integrate target changes as a set. Replacing one library or wheel is not a complete update.
3. Build a separate host environment and recompile where required. Never mix a new graph with an old artifact directory.
4. Validate the original baseline, CPU reference, host simulation, target outputs, task accuracy and sustained application behavior before adopting the new set.

Version skew is one possible cause of failure, not a diagnosis established by an error message alone. Incorrect inputs, unsupported graphs and incomplete artifacts need separate checks. TI's [SDK 9.2 to 10.0 E2E case](https://e2e.ti.com/support/processors-group/processors/f/processors-forum/1407278/sk-am62a-lp-model-maker-sdk-9-2-and-10-compatible) documents one recompilation requirement, not a rule about every patch.

#### Compile your own model {#application-development-ai-compile-your-own-model}

This walkthrough compiles TI's pretrained YOLOX-tiny-lite 8210, a model not included in the tested image's demo inventory. It does not reuse the precompiled 8200/8220 artifacts. You download the original ONNX model, calibrate and compile it on x86, compare outputs and transfer your newly created bundle to Mo62A. Continue to [YOLO: deployment and quantization](#application-development-ai-tutorial-yolo) for the full-video application and business events.

First complete [Set up the toolchain](#application-development-ai-toolchain). All commands below run from the extracted `zone-demo` directory unless marked as board commands. Keep the [host compiler, runtime libraries and C7x firmware](#application-development-ai-toolchain--select-a-compatible-combination) on the documented compatibility baseline.

##### Keep architecture and weights matched {#application-development-ai-compile-your-own-model--keep-architecture-and-weights-matched}

The model is TI's already-trained Lite variant, not a renamed standard Ultralytics export. Its existing COCO `person` class needs no training for this demonstration. New business classes may require training; train the matched architecture and weights before ONNX export and TIDL compilation. Replacing an activation is not a lossless conversion or a substitute for training.

For a different network, record its source/license, training weights, exporter/version, ONNX opset, input/output contract and CPU reference. Do not reuse this example's detection metadata or selected mixed-precision tensor names. See [Known issues](#application-development-ai-known-issues) for operator evidence and validation boundaries.

##### 1. Download the exact model {#application-development-ai-compile-your-own-model--1-download-the-exact-model}

On x86:

```bash
source ./activate_host.sh ./host
python -B fetch_model.py --bundle work/bundle
python -B verify_inputs.py
```

`fetch_model.py` downloads the model and its matching `.prototxt` from TI's download server, using the [pinned model-zoo source entry](https://github.com/TexasInstruments/edgeai-modelzoo/tree/99f1bd6e434bdde9d26c3b0678ce368e69050ea3/models/vision/detection/coco/edgeai-mmdet). The filename is `yolox_tiny_lite_416x416_20220217_model.onnx`. The download path's model-zoo version `11_02_00` is not the compiler version: this specific source model is compiled here with tools `11_02_17_00`.

| Item | Exact contract |
| --- | --- |
| Source model | TI model-zoo revision `99f1bd6e434bdde9d26c3b0678ce368e69050ea3`, model ID 8210 |
| ONNX | IR 7, opset 11, original 418 nodes |
| Input | `input`, float32, NCHW `[1,3,416,416]` |
| Preprocessing | RGB values 0–255; aspect-preserving resize; top-left placement in a 416 × 416 canvas padded with 114; no division by 255 |
| Outputs | `dets[N,5]`: x1, y1, x2, y2, score; `labels[N]`: zero-based COCO class index |
| Detection metadata | Matching `.prototxt`, `meta_arch_type=6`; person index 0 |

The downloaded ONNX SHA256 is `c9d2a3fdb21bed079a74029441d83235ddd910c82f1e7b9de5a2a5998bc3eeca`; metadata SHA256 is `bd8d5558af8c982da135579cd84851f9d95382aab6f089df7a49edacb846f142`. The script checks both and refuses to replace an existing mismatched file. The [source manifest](https://developer.inhand.com/docs/downloads/ai/zone-demo/sources.json) preserves model and input provenance. Model/tool licenses are separate from the documentation license.

##### 2. Prepare separate calibration and evaluation inputs {#application-development-ai-compile-your-own-model--2-prepare-separate-calibration-and-evaluation-inputs}

The archive contains two prepared warehouse clips by domdomegg under CC BY 4.0. Both depict the same site/date: they are separate inputs, not a broad independent accuracy dataset. Keep [SOURCE.txt](https://developer.inhand.com/docs/downloads/ai/zone-demo/SOURCE.txt) with them. No third-party endorsement or real restricted area is implied.

```bash
python -B prepare_inputs.py --video inputs/calibration.mp4 \
  --count 32 --output work/calibration
python -B prepare_inputs.py --video inputs/evaluation.mp4 \
  --count 8 --output work/evaluation
python -B run_images.py --bundle work/bundle --images work/evaluation \
  --backend cpu --output work/cpu-images
```

The frame selector saves lossless PNGs and `inputs.json` with source hash, frame indices, timestamps and per-frame hashes. The CPU step runs the original floating-point graph through `CPUExecutionProvider`, saving raw NPZ tensors and decoded boxes in `results.json`.

Read the data contract before interpreting a result. The application restores coordinates using the actual resize scales; it does not apply a second sigmoid or a different NMS to these already postprocessed outputs. At score ≥0.4, the eight selected frames contain only two detected people in the CPU output, although more small/occluded people are visible. This is an important limitation, not evidence that the warehouse is empty.

##### 3. Quantize and compile on x86 {#application-development-ai-compile-your-own-model--3-quantize-and-compile-on-x86}

`compile_model.py` and `model.py` are maintained in [mo-models](https://github.com/inhandnet/mo-models/tree/master/products/mo62a/compile/zone-demo); the application-side scripts are in [mo-examples](https://github.com/inhandnet/mo-examples/tree/master/products/mo62a/ai/zone-demo). The tutorial package downloaded on this page bundles the same files.

Use a new bundle for each changed graph, calibration set or compiler configuration. The script refuses to overwrite an artifact directory.

```bash
set -o pipefail
python -B -u compile_model.py --bundle work/bundle \
  --calibration work/calibration --iterations 3 2>&1 | tee work/compile.log
python -B inspect_bundle.py --bundle work/bundle
```

Compilation takes several minutes on the tested host. Keep the full log. The recipe uses:

| Setting | Value and reason |
| --- | --- |
| Target | AM62A, tools `11_02_17_00` |
| Calibration | 32 actual frames, three iterations, quantization scale type 4 |
| Base precision | 8 bits |
| Selected 16-bit outputs | `1033,711,712,713,727,728,743,744,745`; TI's exact model configuration with only its duplicate `728` removed |
| Detection | Matching meta-architecture 6 metadata; compiler score floor 0.3, top-k 200 |
| Graph optimization | ONNX Runtime optimization disabled consistently for compilation and execution |

This is mixed precision, not an all-8-bit network. The architecture/weights are unchanged. The selection comes from [TI's exact source-model configuration](https://github.com/TexasInstruments/edgeai-modelzoo/blob/99f1bd6e434bdde9d26c3b0678ce368e69050ea3/models/vision/detection/coco/edgeai-mmdet/yolox_tiny_lite_416x416_20220217_model_config.yaml), not a guessed workaround. Do not generalize these output names to another model. Its published reference accuracy is not a Mo62A measurement or an accuracy result for this footage.

[![Inspection of the saved real compilation log showing 32 calibration frames, three iterations, completion and the retained compiler warnings](images/mo62a-manual-b42c09b7ce20db10.png)](images/mo62a-manual-b42c09b7ce20db10.png)

The tested compile completed, but emitted two `Requested output data convert layer is not added ... not optimal` warnings. They are retained in the evidence; no optimization fix is claimed. The pinned TI wrapper also reports disabled runtime I/O validation. The application checks input shape/type, bundle hashes, output shape, finiteness, labels and scores itself. Do not remove those checks.

An artifact directory or success banner alone is not acceptance. Review errors and warnings, then compare host and board outputs. On a compiler failure, stop and retain the log; do not deploy partial artifacts.

##### 4. Inspect the bundle and host outputs {#application-development-ai-compile-your-own-model--4-inspect-the-bundle-and-host-outputs}

The bundle contains `model/`, `artifacts/` and `bundle.json`. The manifest records the compiler version, precision choices, complete calibration manifest and hashes of each deployable model/artifact file. Do not move only a `.bin` file or mix it with a different ONNX graph.

```bash
python -B inspect_bundle.py --bundle work/bundle
python -B run_images.py --bundle work/bundle --images work/evaluation \
  --backend tidl --output work/host-images
python -B compare_detections.py --cpu work/cpu-images/results.json \
  --quantized work/host-images/results.json --output work/agreement.json
```

Host TIDL is emulation, not Mo62A performance. It can be much slower than the board. The graph presented to the provider reports 326/326 nodes in one TIDL subgraph after its transformations; that count is not the original 418-node ONNX count.

[![Actual bundle checksum and calibration-record inspection, followed by CPU-versus-quantized detection agreement](images/mo62a-manual-d7bd94d730036caa.png)](images/mo62a-manual-d7bd94d730036caa.png)

For the eight fixed frames, CPU and quantized person counts matched; the two box matches had IoU approximately 0.943 and 0.967 at score ≥0.4. Six frames had no detections in either output. These are agreement checks, not ground truth, recall or mAP. They do not excuse visible misses or prove production accuracy.

##### 5. Transfer and verify on Mo62A {#application-development-ai-compile-your-own-model--5-transfer-and-verify-on-mo62a}

First stop other inference applications and confirm a [known-good model](#application-development-ai-inference-apis) still works. Do not update board software for this tutorial. On the board, create a new user-owned directory:

```bash
mkdir "$HOME/mo62a-zone-demo"
```

If that directory already exists, stop and choose a new project name throughout the remaining commands; do not merge new artifacts into an older deployment. On the host, substitute your SSH username and reachable board address:

```bash
scp -r work/bundle work/evaluation work/host-images \
  model.py logic.py run_images.py run_video.py inspect_bundle.py zone.json SOURCE.txt \
  YOUR_USERNAME@BOARD_IP_ADDRESS:mo62a-zone-demo/
scp inputs/evaluation.mp4 YOUR_USERNAME@BOARD_IP_ADDRESS:mo62a-zone-demo/
```

In the board's shell:

```bash
cd "$HOME/mo62a-zone-demo"
python3 -B inspect_bundle.py --bundle bundle
python3 -c "import onnxruntime as o; print(o.__version__); print(o.get_available_providers())"
sudo python3 -B run_images.py --bundle bundle --images evaluation \
  --backend tidl --compare host-images --output results-images
```

`--compare` requires both raw output tensors to match host TIDL exactly for every transferred frame. Input and bundle hashes are checked before inference. The target test must finish, not merely create a session.

[![Saved Mo62A test-result inspection showing eight target samples compared against host TIDL outputs](images/mo62a-manual-43c358e44711b224.png)](images/mo62a-manual-43c358e44711b224.png)

If the first inference stalls or fails, stop the experiment, retain its log and verify the original baseline. Do not repeatedly reset remote processors, replace packages or reboot without a planned recovery procedure. Then continue to [the complete video application](#application-development-ai-tutorial-yolo) for events, output media and repeated-run acceptance.

##### Adapt the recipe to your own project {#application-development-ai-compile-your-own-model--adapt-the-recipe-to-your-own-project}

For new classes, train/export first and verify the floating-point graph against its framework reference. For an existing class, camera placement, input resolution and representative calibration may matter more than changing a business threshold. Never assume a model compiled for another TI SoC is suitable for AM62A.

Before production, use independently labeled, representative data to measure task accuracy before/after quantization; test missing frames, occlusion, lighting, empty scenes and long runs. The example has no certified safety function, identity tracking or automated equipment control.

TI references: [AM62A model guide](https://software-dl.ti.com/processor-sdk-linux/esd/AM62AX/11_01_07_05/exports/docs/edgeai/inference_models.html), [tag-specific compilation options](https://github.com/TexasInstruments/edgeai-tidl-tools/blob/11_02_17_00/docs/model_compilation.md), [detection metadata](https://github.com/TexasInstruments/edgeai-tidl-tools/blob/11_02_17_00/docs/od_meta_arch.md), and [E2E compilation-diagnostic example](https://e2e.ti.com/support/processors-group/processors/f/processors-forum/1423887/sk-am62a-lp-issue-with-the-network-compilation-with-edgeai-tensorlab-tidl_e_dataflow_info_null-network-compiler-returned-with-error). Forum cases explain specific failures; they are not proof that our graph or an arbitrary custom export is valid.

#### YOLO: deployment and quantization {#application-development-ai-tutorial-yolo}

Build a small, inspectable business application: detect the existing COCO `person` class, test each detection against a configurable image region, and write debounced occupancy events for a dashboard or an operator's review queue. The downloadable project includes source, configuration, two licensed input clips and tests.

This is the last stage of the continuous [x86 toolchain](#application-development-ai-toolchain) → [new model compilation and target comparison](#application-development-ai-compile-your-own-model) → board application walkthrough. It uses freshly compiled TI YOLOX-tiny-lite 8210, not the 8200/8220 models supplied with the image. No activation replacement or retraining is needed for this existing class; [architecture and trained weights stay matched](#application-development-ai-compile-your-own-model--keep-architecture-and-weights-matched).

!!! warning "Demonstration, not a safety system"
    The warehouse footage is openly licensed third-party material, not a Mo62A customer deployment or an endorsement. The outlined region is illustrative, not a real restricted area. Detection misses are visible, particularly for small or occluded people. Neither a cleared event nor an empty detection list proves that an area is safe or empty. Do not connect this example to machinery or safety interlocks.

##### 1. Finish the model acceptance steps {#application-development-ai-tutorial-yolo--1-finish-the-model-acceptance-steps}

Before continuing, complete the previous page's CPU check, 32-frame/three-iteration calibration, host TIDL check and eight-frame target comparison. The model uses 8-bit base quantization with selected 16-bit outputs; it is not an all-8-bit result.

The target comparison passed for both raw output tensors on all eight images. The provider reported one subgraph and 326/326 nodes offloaded. This describes the inference graph, not the whole application: decoding, resize/padding, coordinate restoration, zone rules, drawing and video writing still use the CPU in this implementation.

On the board, the transferred project contains:

```text
mo62a-zone-demo/
  bundle/               # original model, fresh artifacts, bundle.json
  evaluation/           # eight exact PNG inputs and their manifest
  host-images/          # x86 TIDL reference outputs
  evaluation.mp4        # new warehouse input, not the first-NPU-demo video
  model.py  logic.py  run_images.py  run_video.py
  inspect_bundle.py  zone.json  SOURCE.txt
```

Use the existing V1.1.0 development stack from the [version map](#resource-download-version-map). The [compatible combination](#application-development-ai-toolchain--select-a-compatible-combination) includes host tools, target libraries and C7x firmware. Do not install the x86 requirements on the board or replace its TI ONNX Runtime with a generic wheel. Stop other inference applications before this test.

##### 2. Check the input and configure the region {#application-development-ai-tutorial-yolo--2-check-the-input-and-configure-the-region}

In the board shell:

```bash
cd "$HOME/mo62a-zone-demo"
python3 -B inspect_bundle.py --bundle bundle
printf '%s  %s\n' \
  fba367bfad48335444a236123afde022c28dd7ed4dce9d9b1422179d295d49c5 \
  evaluation.mp4 | sha256sum -c -
cat zone.json
```

The supplied configuration is:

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

Coordinates are normalized to the image: `[0,0]` is the upper left, `[1,1]` the lower right. Vertices must follow the perimeter of a strictly convex polygon. The application uses each person box's bottom-center point, including the boundary, to decide whether that detection is inside. This is an image-space approximation, not a calibrated floor-plane position.

A continuous detection inside for 0.5 seconds emits `zone_occupied`. Once occupied, 0.5 seconds without an inside detection emits `zone_cleared`. These intervals use source-video timestamps, not the slower processing wall clock. There is no person identity or tracking: multiple people can contribute to one zone interval.

The compiler's detection floor is 0.3. The application therefore accepts thresholds from 0.3 through 1.0; lowering a JSON threshold cannot recover boxes already discarded by compiled postprocessing. Raising the threshold may reduce false detections while increasing misses. For a new input, redraw the region and validate both detections and event behavior.

##### 3. Run the full video on Mo62A {#application-development-ai-tutorial-yolo--3-run-the-full-video-on-mo62a}

The example is headless: it requires no HDMI, live camera, IMX219 initialization or display server. Use a new output directory for every run:

```bash
set -o pipefail
sudo python3 -B -u run_video.py \
  --bundle bundle --video evaluation.mp4 --config zone.json \
  --backend tidl \
  --credit 'Video: domdomegg / Wikimedia Commons / CC BY 4.0 | Illustrative ROI; no endorsement' \
  --output results-video-1 2>&1 | tee run-video-1.log
```

Keep `SOURCE.txt` with the input and any redistributed result. The program checks model/artifact integrity, writes per-frame records, saves actual event frames and prints a final summary. A successful run must report `completed: true` and all 611 frames; session creation alone is not success. Run only one inference instance at a time.

The recording below comes from this application's actual Mo62A output. It is a single video element with a poster, not a second static image layered over a recording. The MP4 was transcoded from the board's MJPEG output without changing its detections or event timing.

[![Actual Mo62A YOLOX-tiny-lite warehouse zone-occupancy output, played at source-video speed](images/mo62a-manual-24dcf730d40a0962.jpg)](https://developer.inhand.com/docs/img/application-development/ai/mo62a-zone-result.mp4)

[Download the result video](https://developer.inhand.com/docs/img/application-development/ai/mo62a-zone-result.mp4)

Playback is 30 fps because it preserves the source timeline. Processing was approximately 7.8 fps, not real-time 30 fps. The displayed inference-call milliseconds are only one part of that work.

Short animated event preview (source time 6–10 s, reduced to 8 fps):

[![A shortened animation of actual board output around the occupied and cleared events, not a live camera stream](images/mo62a-manual-0c752a04297196d9.gif)](https://developer.inhand.com/docs/img/application-development/ai/mo62a-zone-preview.gif)

##### 4. Read the business outputs {#application-development-ai-tutorial-yolo--4-read-the-business-outputs}

| Output | Purpose |
| --- | --- |
| `events.jsonl` | One JSON object per occupied/cleared transition; suitable for ingestion by another application |
| `events.csv` | The same transitions for tabular review |
| `frames.jsonl` | Every processed frame's timestamp, detected people, region membership and state |
| `summary.json` | Completion/failure, versions, input hash, settings, timings and final state |
| `annotated.avi` | Board-rendered MJPEG video, requiring no hardware encoder |
| `first-frame.jpg`, `event-0001.jpg`, `event-0002.jpg` | Actual first/event-frame evidence for this run |

Read the results on the board:

```bash
python3 -m json.tool results-video-1/summary.json
cat results-video-1/events.jsonl
cat results-video-1/events.csv
```

The repeated tests emitted `zone_occupied` at source time 7.367 s, after detection began at 6.867 s, and `zone_cleared` at 8.667 s. The recorded `occupancy_duration_s` is 1.3 s: last confirmed occupancy interval before the clear debounce, not time between emitted events. It does not measure a person's true time in a real-world zone.

[![Inspection of actual Mo62A full-video completion, processing speed and two occupancy events](images/mo62a-manual-593e89d4f6e00305.png)](images/mo62a-manual-593e89d4f6e00305.png)

The following is the actual cleared-event frame. A cleared state reflects the detector and configured rules, not proof that no person is present:

[![Actual Mo62A output at the cleared event with the illustrative region still visible and no claim of physical safety](images/mo62a-manual-5fe8b8ee82e2803f.jpg)](images/mo62a-manual-5fe8b8ee82e2803f.jpg)

For a dashboard, consume event records and attach the corresponding evidence frame for human review. Add your own delivery acknowledgement, duplicate handling, retention/access controls and health status before integration. The sample intentionally has no external alarm destination, cloud credentials or machine-control output.

End of file, decoder failure or application failure must be a separate offline/fault condition. They do not emit a synthetic cleared event. Check `completed`, the process exit status and `last_zone_state`; do not treat absence of new JSON lines as an empty area. A startup failure can exit before any summary exists, so a missing summary must also count as failure.

##### 5. Retrieve and inspect the result {#application-development-ai-tutorial-yolo--5-retrieve-and-inspect-the-result}

On your host:

```bash
scp -r YOUR_USERNAME@BOARD_IP_ADDRESS:mo62a-zone-demo/results-video-1 .
scp YOUR_USERNAME@BOARD_IP_ADDRESS:mo62a-zone-demo/SOURCE.txt .
```

Open `annotated.avi` in a compatible player. For browser playback, transcode on the host without altering the source frame rate:

```bash
ffmpeg -n -i results-video-1/annotated.avi \
  -c:v libx264 -crf 22 -pix_fmt yuv420p -movflags +faststart \
  -an results-video-1.mp4
```

Inspect both event frames and the full sequence, including misses. Use the original input and timestamps to distinguish detector behavior from a business-rule mistake. A video that merely contains boxes does not establish accuracy.

##### 6. Repeat and understand the measurements {#application-development-ai-tutorial-yolo--6-repeat-and-understand-the-measurements}

The example completed three consecutive full runs, each processing 611 frames with identical event timestamps and detections. The original installed YOLOX baseline was checked before and after; no firmware/package update or reboot was needed for these runs. This is a short repeatability test, not a multi-day endurance qualification.

The measured results and downloadable records are listed in [Performance & benchmarks](#application-development-ai-benchmarks--newly-compiled-warehouse-application). The timed region covers OpenCV decoding, preprocessing, synchronous inference, zone rules, drawing and MJPEG/file output, but excludes session creation. No power measurement or labeled accuracy evaluation was performed. Do not convert inference latency alone into application FPS.

For your deployment:

1. Use a fixed, suitable camera view and independently labeled representative data. The sample camera moves slightly, so its fixed image-space region is illustrative only.
2. Measure missed/false detections and event precision/recall under occlusion, small-object scale, empty scenes and changing light.
3. Compare floating-point and quantized outputs, then evaluate complete-model task metrics; numerical agreement alone is insufficient.
4. Test interrupted streams, restart/recovery, storage limits, concurrent workloads and sustained operation. For live cameras, use actual capture timestamps and a separately tested decode/display pipeline.
5. Train/export a matched model for classes it does not already know. This example does not detect defects, identify workers or establish PPE compliance.

##### Sources, licenses and TI guidance {#application-development-ai-tutorial-yolo--sources-licenses-and-ti-guidance}

Both clips are by domdomegg under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/):

- [Loading docks 1](https://commons.wikimedia.org/wiki/File:Amazon_warehouse_BHX4_loading_docks_1.webm), revision 929950166: evaluation/demo input; cropped to 1280 × 720 at x=0, y=300.
- [Loading docks 2](https://commons.wikimedia.org/wiki/File:Amazon_warehouse_BHX4_loading_docks_2.webm), revision 929950182: calibration input; cropped to 1280 × 720 at x=100, y=250.

Both were converted to constant 30 fps H.264 with audio removed. Result media adds model detections, an illustrative region, timestamps and attribution; the preview is shortened and rescaled. Complete URLs, original/derived hashes and modification notes are in [SOURCE.txt](https://developer.inhand.com/docs/downloads/ai/zone-demo/SOURCE.txt) and [sources.json](https://developer.inhand.com/docs/downloads/ai/zone-demo/sources.json). Preserve this attribution when sharing. Copyright permission does not automatically grant trademark, privacy or publicity rights; no affiliation, customer deployment or endorsement is claimed.

The [AM62A model guide](https://software-dl.ti.com/processor-sdk-linux/esd/AM62AX/11_01_07_05/exports/docs/edgeai/inference_models.html) describes host import and model metadata. TI's [YOLO E2E discussion](https://e2e.ti.com/support/processors-group/processors/f/processors-forum/1443278/sk-am62a-lp-how-to-run-yolov8-v11-in-this-board) discusses version-specific architecture/training requirements, not universal support for arbitrary exports. Our claims here are limited to the pinned model and measured Mo62A results.

#### Known issues & error reference {#application-development-ai-known-issues}

Separate TI's supported-operator constraints, results from a specific test suite, and failures observed locally. None should silently replace the others.

!!! info "Version scope"
    The source review uses `edgeai-tidl-tools` tag `11_02_17_00` and the AM62A SDK 11.01.07.05 guide. Local experiments used the V1.1.0 development installation with TI ONNX Runtime 1.23.0. The [version map](#resource-download-version-map) separates the actual board packages from TI's reference setup, including TFLite 2.12.1 versus 2.12.0. Earlier-SDK forum answers provide context, not proof of current Mo62A results.

##### Read the operator reports carefully {#application-development-ai-known-issues--read-the-operator-reports-carefully}

The tag's [8-bit report](https://github.com/TexasInstruments/edgeai-tidl-tools/blob/11_02_17_00/test/reports/Operator_Test_Report_AM62A_8bits.xlsx) and [16-bit report](https://github.com/TexasInstruments/edgeai-tidl-tools/blob/11_02_17_00/test/reports/Operator_Test_Report_AM62A_16bits.xlsx) identify AM62A, SDK 11.01.07.05 and TIDL tools/firmware `REL.TIDL.11.02.17.00` on their `Versions` sheets. Selected `Summary` results:

| Operator cases | 8-bit target pass / total | 16-bit target pass / total |
| --- | --- | --- |
| Relu; HardSwish (each) | 22 / 22 | 22 / 22 |
| Sigmoid | 0 / 22 | 22 / 22 |
| LeakyRelu | 0 / 32 | 32 / 32 |
| Acos, Asin, Asinh, Exp, Log, Mish (each) | 0 / 22 | 22 / 22 |
| Tan | 0 / 22 | 8 / 22 |

These are test-case counts, not permanent operator-wide verdicts:

- `Tan` does not pass all 16-bit cases.
- 8-bit `Sigmoid` also has 0/22 host passes, not “correct on the PC, fails only on the board.”
- `TargetPass` does not alone prove acceleration: 16-bit `ConvTranspose` has 2116 target passes but zero TIDL offloads.

Open `Versions` first, then compare `TIDL Offload`, `Host Inference` and `Target Inference` on the individual operator sheet. Each case records input shapes, data types and attributes. `Failed` does not, by itself, distinguish a graph-creation failure from an output-accuracy failure: the [test framework](https://github.com/TexasInstruments/edgeai-tidl-tools/blob/11_02_17_00/test/tidl_unit/README.md#evaluation-metrics) also compares numerical outputs against reference outputs. Preserve the corresponding run log before assigning a cause.

Use reports for the selected release, not a different tag's results. A newer tag can temporarily lack reports; for example, the [`11_02_21_00` report README](https://github.com/TexasInstruments/edgeai-tidl-tools/blob/11_02_21_00/test/reports/README.md) explicitly says its reports are not yet available. This is not evidence that a failed case has been fixed, and does not change this page's pinned baseline.

The same tag's [operator table](https://github.com/TexasInstruments/edgeai-tidl-tools/blob/11_02_17_00/docs/operators.md) lists Sigmoid and LeakyRelu subject to constraints. It explicitly excludes 16-bit deconvolution on AM62A. Check graph attributes, precision, offload and accuracy when a support entry and a test result appear to disagree.

##### 16-bit and YOLO conclusions {#application-development-ai-known-issues--16-bit-and-yolo-conclusions}

AM62A is not categorically limited to 8-bit inference. TI confirms up to 16-bit quantization in [this E2E answer](https://e2e.ti.com/support/processors-group/processors/f/processors-forum/1407278/sk-am62a-lp-model-maker-sdk-9-2-and-10-compatible). This does not guarantee every 16-bit graph works or constitute a new Mo62A 16-bit validation.

Do not infer that every YOLOv8/YOLO11 graph must fail from one operator report. TI's [AM62A YOLO discussion](https://e2e.ti.com/support/processors-group/processors/f/processors-forum/1443278/sk-am62a-lp-how-to-run-yolov8-v11-in-this-board) covers version-specific configurations, architecture changes, retraining and detection-head metadata. It is not blanket certification for arbitrary exports. The [local YOLO page](#application-development-ai-tutorial-yolo) validates one newly compiled TI YOLOX-tiny-lite 8210 model and an illustrative warehouse application, not arbitrary upstream exports.

###### Validate the whole model {#application-development-ai-known-issues--validate-the-whole-model}

An operator test does not validate a complete detector. Check the actual exported graph, compiler fusion, input shapes, precision, target execution and task accuracy. Selecting a 16-bit output can also change adjacent layers' precision; inspect the compiled graph and measured resource use.

Changing an activation function is not a lossless conversion. Prefer a model with matching architecture and trained weights. An architecture change requires training-framework changes and accuracy evaluation before export and compilation; editing generated TIDL binaries is not a training workflow.

##### Compiler constraints and local observations {#application-development-ai-known-issues--compiler-constraints-and-local-observations}

| Evidence | What it supports | What it does not establish |
| --- | --- | --- |
| TI: convolution padding greater than input width | This configuration is constrained on AM62A | Every graph with convolution fails |
| Local custom ResNet18 experiment | Diagnostics despite artifacts; board run did not finish | Proven root cause or permanent ResNet restriction |
| Local excluded-model manifest | Particular image entries were excluded | Entire architecture families are unsupported |
| Host success banner | One stage reported success | Correct target outputs, accuracy or stability |
| New YOLOX-tiny-lite 8210 recipe | 32-frame calibration, raw host/target agreement and three complete video runs | Labeled accuracy, arbitrary-model support or long-duration qualification |

Graph rewrites can change numerics. Retain the optimized graph with its own artifacts and revalidate outputs. Do not combine one graph with artifacts compiled from another.

[![Actual host experiment showing diagnostic errors together with artifact names; no successful deployment is claimed](images/mo62a-manual-cebab4c6a4f42321.png)](images/mo62a-manual-cebab4c6a4f42321.png)

The failed custom experiment required stopping its process and rebooting before a supplied model was rerun successfully. Its root cause remains unresolved; this is not a TI-confirmed defect.

The separate [successful 8210 compile](#application-development-ai-compile-your-own-model) retains two `Requested output data convert layer is not added ... not optimal` warnings. Host/target outputs and repeated video execution passed despite those diagnostics; no optimization fix is claimed. Do not apply either this result or the earlier failure to all models.

##### Inspect the excluded-model record {#application-development-ai-known-issues--inspect-the-excluded-model-record}

```bash
cat /opt/model_zoo/unsupported_models.txt
```

The installed file records individual TFLite/TVM exclusions, a high-latency segmentation model and an importer failure. Some reasons concern performance, not inability to execute. It is an image-maintenance record, not TI's universal compatibility list.

##### Diagnose errors in context {#application-development-ai-known-issues--diagnose-errors-in-context}

Preserve the compiler/application logs, model/artifact checksums, version manifest and target log. If installed, the remote-log utility provides firmware messages:

```bash
sudo /opt/vision_apps/vx_app_arm_remote_log.out
```

Stop viewing with Ctrl+C. See [TI's debugging guide](https://github.com/TexasInstruments/edgeai-tidl-tools/blob/11_02_17_00/docs/debugging.md) for model, layer and runtime diagnostics.

| Symptom | Checks, not a unique diagnosis |
| --- | --- |
| `Create state function failed`, `algInit failed` | Preceding target errors, compatible versions, model integrity, operator constraints, runtime memory and concurrent users |
| `algAlloc failed` | Allocation diagnostics and resource use; not automatically an unsupported operator |
| Missing symbol / `Could not load function` | Loaded library paths and ABI compatibility; retain the exact symbol/error |
| `user_data_object` type error | Object type expectations and integrated TIOVX/TIDL libraries |
| Permission denied | Named device/file and service identity; use appropriate access controls, not world-writable devices |
| Numeric return code such as `-16` | API and accompanying log; this does not uniquely mean “not root” |
| Unexpected tensor type/shape | Actual tensors, metadata and TI wrapper's I/O requirements |
| Detection metadata/prototext error | Path, format, graph/head correspondence and compiler options |
| Lower FPS or stalled pipeline | Caps, queueing, resource sharing and logs; no single scaler or signal-related cause is implied |

TI's [AM62A dataflows](https://software-dl.ti.com/processor-sdk-linux/esd/AM62AX/11_01_07_05/exports/docs/edgeai/edgeai_dataflows.html) include multiple scaler elements. “Two scaler elements always conflict” is not a valid general rule.

##### Runtime settings and recovery {#application-development-ai-known-issues--runtime-settings-and-recovery}

The pinned [ONNX wrapper](https://github.com/TexasInstruments/edgeai-tidl-tools/blob/11_02_17_00/runtimes/tidl_wrapper/python/onnxrt/onnxrt_wrapper.py) sets TI-specific I/O validation options for ONNX Runtime 1.23.0. Follow the [Python example](#application-development-ai-inference-apis), including explicit tensor checks. These options are not a general fix for unrelated errors.

Keep graph optimization consistent with artifacts. CPU fallback needs a CPU implementation; lower offload is not itself failed inference.

Stop applications gracefully to release resources. If an experiment stalls, preserve diagnostics, stop that experiment and check a known-good model. Do not reset remote processors or replace firmware as a generic fix: the shared resources may serve other applications.

In a separate [AM62A SDK 9.2 E2E case](https://e2e.ti.com/support/processors-group/processors/f/processors-forum/1451931/processor-sdk-am62a-using-the-am62a-chip-development-board-for-ai-model-development-i-encountered-a-runtime-issue-and-seek-assistance), TI explains that incomplete shutdown can leave remote resources allocated and recommends explicit cleanup in signal handling. Ctrl+C is not a guarantee of cleanup in an arbitrary program. That older case supports checking resource state; it does not establish the cause of our local ResNet18 failure.

#### Performance & benchmarks {#application-development-ai-benchmarks}

Measure the part of the application you intend to improve. A model-call latency, a video pipeline's completed-frame rate and an accuracy score answer different questions; none can replace the others.

##### Measurement scope {#application-development-ai-benchmarks--measurement-scope}

| Metric | Includes | Does not establish |
| --- | --- | --- |
| Inference-call latency | Wall-clock time around synchronous `session.run`, including runtime overhead and supported CPU fallback | Camera or video FPS, preprocessing cost, model accuracy |
| Application throughput | Completed frames from input decoding through application processing | A hardware-only NPU execution time |
| System CPU busy | Activity across all four CPU cores during the measurement interval | Power consumption or attribution to one process |
| Accuracy | Task metrics against labeled validation data | Latency or sustained throughput |

The results below come from one V1.1.0 development installation running Linux 6.12.35 and TI ONNX Runtime 1.23.0 with TIDL 11_02_17_00. They are observations, not guaranteed performance limits. The [version map](#resource-download-version-map) records the subsequent read-only stack inventory; it is not a pristine-image manifest, and it does not retroactively add unrecorded package versions to the original timing data.

##### Reproduce inference-call timing {#application-development-ai-benchmarks--reproduce-inference-call-timing}

Download [benchmark-inference.py](https://developer.inhand.com/docs/downloads/ai/benchmark-inference.py) to the board (the maintained copy and the raw result records are in the [mo-models](https://github.com/inhandnet/mo-models/tree/master/products/mo62a/benchmarks) repository). Stop other inference applications first, then run:

```bash
sudo python3 benchmark-inference.py \
  /opt/model_zoo/ONR-OD-8200-yolox-nano-lite-mmdet-coco-416x416 \
  --warmup 5 --runs 100 --output nano.json
```

Repeat with `ONR-OD-8220-yolox-s-lite-mmdet-coco-640x640` and a new output path such as `small.json`. The script refuses to overwrite an existing result.

It creates a TIDL session with graph optimization disabled, allocates correctly shaped all-zero input, warms up, and measures 100 synchronous calls with a monotonic clock. Session creation and input allocation are outside the timed region. It checks that outputs are finite, then saves every sample, the model checksum, runtime version, CPU frequency and thermal readings.

Blank input is deliberately a timing-only test. It is not representative calibration data and does not demonstrate detection accuracy. Inspect the runtime's offload report: these two tests each reported 329/329 nodes in one TIDL subgraph. Merely requesting the provider does not guarantee that an arbitrary network is fully offloaded.

| Model | Input | Mean | Median | p95 |
| --- | --- | --- | --- | --- |
| YOLOX-nano-lite (8200) | 416 × 416 | 10.900 ms | 10.902 ms | 10.980 ms |
| YOLOX-S-Lite (8220) | 640 × 640 | 40.402 ms | 40.406 ms | 40.530 ms |

[![Live Mo62A measurements of 100 inference calls after five warm-up calls for YOLOX-nano-lite and YOLOX-S-Lite](images/mo62a-manual-37b04fe5648a0ad2.png)](images/mo62a-manual-37b04fe5648a0ad2.png)

CPU frequency was 1.4 GHz at both boundaries; the sampled thermal zones ranged approximately 52–57 °C across these runs. Frequency samples at the boundaries do not prove that it never changed inside the interval. An earlier nano run averaged 10.523 ms; repeated measurements vary, so do not treat the last decimal as a product specification.

Download the complete results: [nano JSON](https://developer.inhand.com/docs/downloads/ai/benchmark-nano.json) and [small JSON](https://developer.inhand.com/docs/downloads/ai/benchmark-small.json). No screen capture occurred inside the timed loop; the terminal was captured after both commands finished.

##### Video application comparison {#application-development-ai-benchmarks--video-application-comparison}

The [first NPU demo](#getting-started-first-npu-demo--cc-and-python-same-model-same-video) separately compared the C/C++ and Python backends using the same road video, 8220 model and configuration. Each run discarded 600 completed frames, then measured 600; three runs per backend were interleaved.

| Backend | Completed-frame rate | System CPU busy | Mean inference-call time |
| --- | --- | --- | --- |
| C/C++ | 21.70 fps | 31.42% | 41.46 ms |
| Python | 17.86 fps | 31.25% | 41.51 ms |

These measurements used the development board's hardware-decoding fixes described in that tutorial. They are not a claim about an unmodified image or a general ranking of the two languages. Both backends use TIDL; preprocessing, postprocessing and scheduling differ around the runtime call.

[![Actual Mo62A HDMI output of the YOLOX-S-Lite road-video application; this separate screenshot is not the timed measurement interval](images/mo62a-manual-769d4f8b1cdbb0e6.png)](images/mo62a-manual-769d4f8b1cdbb0e6.png)

The [six-run comparison data](https://developer.inhand.com/docs/downloads/npu-demo/backend-comparison.json) records the input checksum, configuration, CPU accounting and temperatures. That experiment recorded approximately 76–85 °C, so it must not be conflated with the shorter, cooler timing runs above. No power measurement was taken.

##### Newly compiled warehouse application {#application-development-ai-benchmarks--newly-compiled-warehouse-application}

The [warehouse tutorial](#application-development-ai-tutorial-yolo) uses a newly calibrated YOLOX-tiny-lite 8210 bundle, not either supplied model above. Three consecutive offline runs processed the same 611-frame, 1280 × 720 clip with one TIDL subgraph and 326/326 nodes offloaded. There was no warm-up discard; the first call is included. These are short repeatability checks, not endurance or labeled accuracy tests.

| Run | Elapsed | Processing rate | Mean call | p95 call |
| --- | --- | --- | --- | --- |
| 1 | 77.620 s | 7.872 fps | 17.616 ms | 17.987 ms |
| 2 | 78.119 s | 7.821 fps | 17.608 ms | 17.998 ms |
| 3 | 77.451 s | 7.889 fps | 17.622 ms | 18.022 ms |

The timer covers input checksum calculation, OpenCV software decoding, preprocessing, inference, zone rules, rendering and MJPEG/file output, excluding session creation. No screen capture or large-file transfer ran during these timed loops. The source/output timeline is 30 fps; it is not the measured processing rate. The 17.6 ms call is not a hardware-only accelerator timer.

All three runs produced identical per-frame detections and states, with events at 7.367 s and 8.667 s of source time. The original 8200 baseline passed before and after, with the same boot and remote processor running. Thermal readings at those checks were approximately 54–55 °C, not continuous temperature monitoring. No power data was collected. The model visibly misses small/occluded people; output consistency is not a recall or mAP result.

Download the [three-run summaries, host/target checks and agreement record](https://developer.inhand.com/docs/downloads/ai/zone-demo-evidence.json), [all 611 first-run frame records](https://developer.inhand.com/docs/downloads/ai/zone-demo-frames.jsonl) and [event CSV](https://developer.inhand.com/docs/downloads/ai/zone-demo-events.csv). Result media and complete source/input licensing are on the tutorial page.

##### Make a fair comparison {#application-development-ai-benchmarks--make-a-fair-comparison}

Keep the board, image, model bytes, artifacts, input, resolution and threshold fixed. Record warm-up, run length, background applications, cooling, clock policy and the exact timer boundaries. Alternate test order and report individual runs as well as a summary. Avoid recording or transferring screenshots during a timed interval.

Do not convert `1000 / latency_ms` into claimed end-to-end video FPS: it ignores the rest of the pipeline. Do not compare the all-zero timing input with a published accuracy benchmark, and do not infer energy efficiency from CPU utilization.

For accuracy, use labeled data that represents the intended deployment and compare the same preprocessing, class mapping and postprocessing before and after quantization. For power, measure at a stated electrical boundary with a suitable meter and record what peripherals are included.

##### TI cross-check {#application-development-ai-benchmarks--ti-cross-check}

The [AM62A performance guide](https://software-dl.ti.com/processor-sdk-linux/esd/AM62AX/11_01_07_05/exports/docs/edgeai/measure_perf.html) describes SDK performance tools. TI's [AM62A E2E answer](https://e2e.ti.com/support/processors-group/processors/f/processors-forum/1293166/processor-sdk-am62a-measuring-ai-hardware-performance) distinguishes core/resource utilization from AI performance. These references explain measurement boundaries; they are not the source of the Mo62A numbers above.

The downloadable timing script is retained unchanged with its original JSON measurements. The separate [Python smoke test](#application-development-ai-inference-apis) follows the newer wrapper's explicit I/O-validation settings; do not silently treat two different scripts as the same benchmark configuration.

#### LLMs on CPU {#application-development-ai-llms-on-cpu}

No language model or llama.cpp release has been validated for this page. There are no measured tokens/s results, recommended model downloads or claims of C7x acceleration for an LLM.

##### What the test image contains {#application-development-ai-llms-on-cpu--what-the-test-image-contains}

The inventory below shows the existing TI vision runtime, while `llama-cli` was not found on the test board's command path. This is an observation about this installation, not proof that llama.cpp cannot be built for Mo62A.

[![Live Mo62A inventory showing no llama-cli on PATH and the system's available RAM and swap at capture time](images/mo62a-manual-442e4b3aed7bb780.png)](images/mo62a-manual-442e4b3aed7bb780.png)

Check your own system without installing anything:

```bash
command -v llama-cli
free -h
uname -m
```

`free` reports Linux-visible memory, not the board's fitted DRAM capacity. Reserved firmware memory and current applications affect what is available. The screenshot's 1.3 GiB total and 826 MiB available describe that moment, not a guaranteed budget. Swap is not equivalent to RAM for inference performance.

##### Plan an experiment {#application-development-ai-llms-on-cpu--plan-an-experiment}

The upstream [llama.cpp build guide](https://github.com/ggml-org/llama.cpp/blob/master/docs/build.md) describes its CPU build. It is an upstream starting point, not a Mo62A-tested installation recipe.

Before selecting a model, account for weights, context/KV cache, runtime buffers and the rest of the OS. Record the exact model revision, quantization, license and required memory; a compressed download size alone does not establish the running memory requirement.

| Check | Record |
| --- | --- |
| Runtime | Exact source commit and build options |
| Model | Source, revision, checksum, license and quantization |
| Memory | Available memory before loading, peak use and swap activity |
| Workload | Prompt, context size, batch/thread settings and generated-token limit |
| Timing | Model load, prompt processing and token generation separately |
| Stability | Repeated runs, temperature, frequency and out-of-memory events |

Run any first experiment locally with bounded input and output lengths. Do not expose an unauthenticated model server on the network as part of a basic smoke test. Confirm normal system operation afterward.

##### Accelerator boundary {#application-development-ai-llms-on-cpu--accelerator-boundary}

The vision examples in this section use TIDL and compiled model artifacts. That does not demonstrate that llama.cpp, a GGUF file or an arbitrary transformer graph can use the C7x accelerator. CPU inference and a TIDL model deployment are different integration paths.

The reviewed [AM62A Edge AI overview](https://software-dl.ti.com/processor-sdk-linux/esd/AM62AX/11_01_07_05/exports/docs/edgeai/sdk_overview.html) and [pinned TIDL runtime documentation](https://github.com/TexasInstruments/edgeai-tidl-tools/blob/11_02_17_00/docs/model_inference.md) describe vision/model integration, not a validated Mo62A llama.cpp recipe. In a [cross-family E2E roadmap question that includes AM62A](https://e2e.ti.com/support/processors-group/processors/f/processors-forum/1638589/am68a-inquiry-generative-ai-and-llm-vlm-support-roadmap-for-am6xa-and-tda4-5-series), TI directs the questioner to field support rather than publishing a deployment recipe. No matching answer establishing a Mo62A recipe was found in this audit. This is an evidence gap, not a claim that CPU LLM inference is impossible.

For currently verified AI functionality, start with [Pre-compiled models](#application-development-ai-model-hub) and [Inference APIs](#application-development-ai-inference-apis). A future LLM result needs the complete configuration and raw measurements above before it can be added to the benchmark table.

### Partner SDKs {#application-development-partner-sdks}

An SDK being available for Linux or Arm does not establish support for this board, image or accelerator. This page separates the verified on-board development paths from integrations that still need board-specific validation.

#### Verified development paths {#application-development-partner-sdks--verified-development-paths}

| Path | Evidence | Start here |
| --- | --- | --- |
| Python + TI ONNX Runtime | Installed TI runtime, successful compiled-model inference and measured calls | [Inference APIs](#application-development-ai-inference-apis) |
| On-board C/C++ Edge AI SDK | The supplied `hello_inference` example was built and run | [C/C++ example](#application-development-ai-inference-apis--cc-the-on-board-edge-ai-sdk) |
| GStreamer + TI vision plugins | IMX219 mmap capture through the ISP to software JPEG | [Camera & video](#application-development-camera-and-video) |
| Containerized application integration | Docker/Compose and a Node-RED editor were tested | [Partner applications](#application-deployment-partner-applications) |

Container or editor success does not prove an application's camera, accelerator or real-time integration.

#### Inspect the installed environment {#application-development-partner-sdks--inspect-the-installed-environment}

[![Live Mo62A software inventory: TI ONNX Runtime and OpenCV are present, while ros2 and Ultralytics are not found in the tested environment](images/mo62a-manual-442e4b3aed7bb780.png)](images/mo62a-manual-442e4b3aed7bb780.png)

Use module imports and executable discovery to inspect your installation:

```bash
python3 -c "import onnxruntime as o; print(o.__version__); print(o.get_available_providers())"
python3 -c "import cv2; print(cv2.__version__)"
python3 -c "import importlib.util; print(importlib.util.find_spec('ultralytics'))"
command -v ros2
```

An importable module may have been installed outside pip; missing wheel metadata alone is not proof that it is absent. Conversely, importing a package is only an installation check, not a passing inference or peripheral test.

Use the [measured version map](#resource-download-version-map) for the current V1.1.0 development stack, including board Python 3.13.5, TI ONNX Runtime 1.23.0 and TFLite 2.12.1. Third-party installers must not replace these packages merely to match a generic SDK's defaults.

#### Candidate integrations {#application-development-partner-sdks--candidate-integrations}

| Integration | Status for this documentation | Required validation |
| --- | --- | --- |
| Ultralytics | Not installed in the inspected environment; no validated custom export-to-TIDL recipe | Pin package/model/export versions, check the CPU graph, then validate quantization, offload and detection accuracy |
| Edge Impulse | No board-specific SDK deployment was validated | Export format, build target, input processing, runtime dependencies and measured target output |
| ROS 2 | No `ros2` command found on the inspected PATH; no distribution/image combination validated | Compatible OS packages or source build, middleware, pub/sub test and hardware-node behavior |
| micro-ROS | No target firmware, transport or agent/client pair validated | Supported core/RTOS, firmware loading, resource ownership and message exchange |
| llama.cpp | No `llama-cli` found; no model or speed result validated | Runtime/model revision, memory budget and repeatable CPU inference |

These are evaluation candidates, not a compatibility or partner-endorsement list. The TI YOLOX-Lite demo is not evidence that the Ultralytics Python SDK is installed or that a standard YOLO export is accelerated.

#### Keep the working runtime intact {#application-development-partner-sdks--keep-the-working-runtime-intact}

Use an isolated development environment for an SDK experiment. Do not replace the image's TI ONNX Runtime with a generic wheel just because both import as `onnxruntime`: a generic build may not provide `TIDLExecutionProvider`. Record exactly which Python environment and libraries your application uses.

For a completed integration, retain a version manifest, reproducible setup, minimal example, real board output, cleanup instructions and known limitations. Verify acceleration separately from basic CPU execution. For remote services, include authentication and network exposure in the review.

See [Works with Mo62A](#application-deployment-works-with-mo62a) for the integration directory, and [Real-time cores](#real-time-cores-overview) before assuming a microcontroller-oriented SDK can use an on-chip core.

## Real-time cores (R5F) — Mo 62A {#real-time-cores}

Besides the four Cortex-A53 cores running Linux, the AM62A SoC on Mo62A has a C7x DSP and two Cortex-R5F cores. One of them, the MCU R5F, is available for your own FreeRTOS or bare-metal firmware. Linux loads that firmware with remoteproc and exchanges messages with it over RPMsg.

This section follows the TI [MCU+ SDK for AM62Ax 11.01.00.16 user guide](https://software-dl.ti.com/mcu-plus-sdk/esd/AM62AX/11_01_00_16/exports/docs/api_guide_am62ax/index.html) and shows each step on a Mo62A running image V1.1.0:

1. [Overview](#real-time-cores-overview): which core you can use, which cores belong to the system, and the shared memory layout.
2. [SDK setup](#real-time-cores-sdk-setup): install the MCU+ SDK, compiler and SysConfig on an x86 Linux host.
3. [Build and run firmware](#real-time-cores-getting-started): rebuild the TI IPC echo firmware, load it on the MCU R5F and read its log.
4. [Linux communication (RPMsg)](#real-time-cores-rpmsg): exchange messages from a Linux program and measure the round trip.
5. [MCU console](#real-time-cores-mcu-console): your own FreeRTOS code on the MCU R5F, used from SSH or the desktop terminal.
6. [Recovery, known issues and status](#real-time-cores-examples): restore the original firmware, avoid a TI example hang, troubleshoot, and see what has been tested.

!!! info "What you need"
    An x86-64 Linux host (TI lists Ubuntu 22.04 or later), SSH or desktop access to the board, and `sudo` on the board. No JTAG probe is required for this section; CCS debugging follows the TI guide and is not covered here.

- [Overview](#real-time-cores-overview) — The Mo62A remote processors, which one is available for your firmware, and the memory layout it must use.
- [SDK setup](#real-time-cores-sdk-setup) — Install the TI MCU+ SDK 11.01.00.16, TI Arm Clang and SysConfig on an x86 Linux host for Mo62A R5F firmware.
- [Build and run firmware](#real-time-cores-getting-started) — Rebuild the TI IPC echo firmware with the MCU+ SDK, load it on the Mo62A MCU R5F from Linux and read its log.
- [Linux communication (RPMsg)](#real-time-cores-rpmsg) — Exchange messages between a Linux program and MCU R5F firmware on Mo62A with ti-rpmsg-char, and measure the round trip.
- [MCU console](#real-time-cores-mcu-console) — Add a small FreeRTOS command console to the Mo62A MCU R5F and use it from an SSH session or the desktop terminal.
- [Recovery, known issues and status](#real-time-cores-examples) — Restore the original Mo62A MCU R5F firmware, avoid the TI echo example reload hang, troubleshoot, and see what has been tested.

### Overview {#real-time-cores-overview}

AM62A combines Linux application cores with three remote processors. Linux manages two of them through the [remoteproc framework](https://docs.kernel.org/staging/remoteproc.html); the third is started by the boot loader and must keep running.

#### Which core can you use {#real-time-cores-overview--which-core-can-you-use}

| Core | Linux node | State | Role | Available for your firmware |
| --- | --- | --- | --- | --- |
| MCU R5F (`mcu-r5fss0-0`) | `79000000.r5f` | `running` | From image V1.1.3: the [MCU console](#real-time-cores-mcu-console); V1.1.2 and earlier: the TI IPC echo example | Yes; this section uses it |
| Wakeup R5F (`r5fss0-0`, DM R5) | `78000000.r5f` | `attached` | Device Manager firmware: resource and power management for the whole SoC | No |
| C7x DSP (`c75ss0-0`) | `7e000000.dsp` | `running` | AI and vision firmware (`am62a-c71_0-fw`) | No; replacing it stops the [AI runtime](#application-development-ai-overview) |

The wakeup R5F reports `attached` and firmware `unknown` because the boot loader started it before Linux. TI states that the DM R5 must be started by the boot loader and cannot be loaded from Linux or CCS. Do not stop it.

Images up to V1.1.2 boot the TI example `ipc_rpmsg_echo_linux` on the MCU R5F: its log reports `REL.MCUSDK.K3.11.01.00.03+`, and it announces the same two endpoints as the SDK source. That makes it the natural starting point for your own firmware. From image V1.1.3, `/lib/firmware/am62a-mcu-r5f0_0-fw` links to `mo62a-mcu-console.out`, the [MCU console](#real-time-cores-mcu-console) built from the same example with IPC to the DM R5F and C7x turned off; it can be restarted any number of times, which [suspend-to-idle](#system-configuration-sleep-and-wake) needs. The TI example stays in `/opt/ti/firmware/am62a-mcu-r5f0_0-fw`.

On the test board no process had a `/dev/rpmsg*` device open and no system service referred to RPMsg. With the [MCU console](#real-time-cores-mcu-console) firmware loaded instead, the C7x [AI benchmark](#application-development-ai-benchmarks) still offloaded all 329 nodes. The process `vx_app_arm_remote_log.out` from the AI stack reads remote-core log memory through `/dev/mem`; it is not an RPMsg user.

#### Inspect the processors {#real-time-cores-overview--inspect-the-processors}

List every remote processor with its hardware name, state and firmware:

```bash
for r in /sys/class/remoteproc/remoteproc*; do
  printf '%s  %-14s %-9s %s\n' "${r##*/}" "$(cat $r/name)" "$(cat $r/state)" "$(cat $r/firmware)"
done
```

Output on the test board:

```text
remoteproc0  7e000000.dsp   running   am62a-c71_0-fw
remoteproc1  79000000.r5f   running   am62a-mcu-r5f0_0-fw
remoteproc2  78000000.r5f   attached  unknown
```

Always select a core by its `name`, not by its `remoteprocN` number. The numbering follows probe order and is not guaranteed across kernels or device-tree changes. The rest of this section finds the MCU R5F like this:

```bash
MCU=$(grep -l '^79000000.r5f$' /sys/class/remoteproc/remoteproc*/name | xargs dirname)
echo "$MCU"
```

[![SSH session on Mo62A listing the three remote processors, the firmware links, the checksum of the image MCU R5F firmware and its trace log](images/mo62a-manual-a5bb6c3e82c56ac3.png)](images/mo62a-manual-a5bb6c3e82c56ac3.png)

#### Firmware files {#real-time-cores-overview--firmware-files}

Linux loads `/lib/firmware/<firmware name>` when the core starts. In the image these names are symbolic links:

```bash
ls -l /lib/firmware/am62a-*fw
sha256sum /opt/ti/firmware/am62a-mcu-r5f0_0-fw
```

```text
/lib/firmware/am62a-c71_0-fw -> /opt/ti/firmware/am62a-c71_0-fw
/lib/firmware/am62a-mcu-r5f0_0-fw -> /opt/ti/firmware/am62a-mcu-r5f0_0-fw
29228716885522642ba205e9b1256f33d08b32512699c0fbedf2bc1bfb502a4c  /opt/ti/firmware/am62a-mcu-r5f0_0-fw
```

Record this checksum before you change anything; [Recovery](#real-time-cores-examples--restore-the-original-firmware) uses it to confirm that the original file is back. The firmware prints its version to the [trace log](#real-time-cores-getting-started--read-the-firmware-log):

```text
[mcu-r5f0-0]     0.000495s : [IPC RPMSG ECHO] Version: REL.MCUSDK.K3.11.01.00.03+ (Jun 16 2025 08:51:33):
```

#### Shared memory layout {#real-time-cores-overview--shared-memory-layout}

Firmware for a remote core runs from DDR regions that Linux reserves in the device tree. The Mo62A device tree uses the same layout as the TI AM62A starter kit (`am62ax-sk`), so the SDK linker files work without changes:

| Address range | Size | Use (TI MCU+ SDK memory map) | Mo62A reserved-memory node |
| --- | --- | --- | --- |
| `0x9B800000`–`0x9B8FFFFF` | 1 MiB | IPC VRING between Linux and MCU R5F | `r5f-dma-memory@9b800000` |
| `0x9B900000`–`0x9B9003FF` | 1 KiB | Resource table read by Linux | `r5f-dma-memory@9b900000` |
| `0x9B900400`–`0x9B9FFFFF` | about 1 MiB | Trace log buffer | same node |
| `0x9BA00000`–`0x9C7FFFFF` | 14 MiB | MCU R5F code and data | same node |
| `0xA0000000`–`0xA0FFFFFF` | 16 MiB | IPC VRING between remote cores | `ipc-memories@a0000000` |

Check the reserved regions on your board:

```bash
for n in /proc/device-tree/reserved-memory/*@9b*; do
  printf '%s  ' "${n##*/}"; xxd -p "$n/reg" | tr -d '\n'; echo
done
```

```text
r5f-dma-memory@9b800000  000000009b8000000000000000100000
r5f-dma-memory@9b900000  000000009b9000000000000000f00000
```

Each value is a 64-bit start address followed by a 64-bit size. If you change the device tree, or the firmware's `linker.cmd`, keep the two in agreement: firmware linked outside its reserved region can overwrite Linux or another core's memory even if it loads.

#### Limits to keep in mind {#real-time-cores-overview--limits-to-keep-in-mind}

- Linux to R5F messages use 512-byte buffers including the 16-byte RPMsg header (at most 496 payload bytes), with 256 buffers per VRING; pass larger data through shared memory and send its offset.
- MCU-domain peripherals belong to the MCU R5F by default. Using a main-domain peripheral (GPIO, I2C, SPI, UART) from the MCU R5F requires removing it from the Linux device tree first; see [TI: accessing main domain peripherals from MCU](https://software-dl.ti.com/mcu-plus-sdk/esd/AM62AX/11_01_00_16/exports/docs/api_guide_am62ax/MAIN_DOMAIN_PERIPHERAL_FROM_MCU.html). That path has not been tested on Mo62A.
- A remote core does not make Linux deterministic. Put the time-critical loop in the R5F firmware and exchange only commands and results with Linux.

Next: [SDK setup](#real-time-cores-sdk-setup).

### SDK setup {#real-time-cores-sdk-setup}

R5F firmware is cross-compiled on an x86-64 Linux host. The board image does not contain the SDK or compiler, and nothing needs to be installed on the board for this step.

#### Versions {#real-time-cores-sdk-setup--versions}

Use the exact tool versions that the SDK release was tested with. They are listed in the SDK's [download page](https://software-dl.ti.com/mcu-plus-sdk/esd/AM62AX/11_01_00_16/exports/docs/api_guide_am62ax/SDK_DOWNLOAD_PAGE.html), its release notes, and the `imports.mak` file in the installed SDK:

| Component | Version | Installer (from ti.com) | Size |
| --- | --- | --- | --- |
| MCU+ SDK for AM62Ax | 11.01.00.16 | `mcu_plus_sdk_am62ax_11_01_00_16-linux-x64-installer.run` | 236024909 bytes |
| TI Arm Clang compiler | 4.0.1.LTS | `ti_cgt_armllvm_4.0.1.LTS_linux-x64_installer.bin` | 215898693 bytes |
| SysConfig | 1.24.0 (build 4150) | `sysconfig-1.24.0_4150-setup.run` | 168809214 bytes |

Download links:

- SDK: [MCU-PLUS-SDK-AM62A 11.01.00.16](https://dr-download.ti.com/software-development/software-development-kit-sdk/MD-b4i0McWpWx/11.01.00.16/mcu_plus_sdk_am62ax_11_01_00_16-linux-x64-installer.run)
- Compiler: [ARM-CGT-CLANG 4.0.1.LTS](https://www.ti.com/tool/download/ARM-CGT-CLANG/4.0.1.LTS)
- SysConfig: [SYSCONFIG 1.24.0.4150](https://www.ti.com/tool/download/SYSCONFIG/1.24.0.4150)

Check each download against the SHA-256 published on its ti.com page before installing. The files used for this section matched:

```text
07c2f526505c0881dd9e7b57809f8b0c98983a7b9c182180dc97c88d8724cefe  mcu_plus_sdk_am62ax_11_01_00_16-linux-x64-installer.run
a7b34001e30f60c5dba219dca45f531512ee390b0946ad862df2d291ccea395f  ti_cgt_armllvm_4.0.1.LTS_linux-x64_installer.bin
a636a502bc82ec74a7a8a136440af603d2050e3094743280bbc37a0dd5ecb8e2  sysconfig-1.24.0_4150-setup.run
```

The C7x compiler, GCC for AArch64 and Code Composer Studio are only needed for C7x/A53 targets or JTAG debugging, which this section does not use.

#### Install {#real-time-cores-sdk-setup--install}

TI expects all tools in `${HOME}/ti`; the SDK makefiles look for them there by default. On a clean Ubuntu 22.04 system, these packages are enough for everything in this section:

```bash
sudo apt install make python3 openssl patch
```

TI's full list also includes `mono-runtime`, `device-tree-compiler` and Python modules for flashing; you need those only for boot-loader images, A53 builds and UART flashing, which this section does not use.

Then run the three installers in unattended mode:

```bash
mkdir -p ~/ti
chmod +x mcu_plus_sdk_am62ax_11_01_00_16-linux-x64-installer.run \
         ti_cgt_armllvm_4.0.1.LTS_linux-x64_installer.bin \
         sysconfig-1.24.0_4150-setup.run
./mcu_plus_sdk_am62ax_11_01_00_16-linux-x64-installer.run --mode unattended --prefix ~/ti
./ti_cgt_armllvm_4.0.1.LTS_linux-x64_installer.bin --mode unattended --prefix ~/ti
./sysconfig-1.24.0_4150-setup.run --mode unattended --prefix ~/ti/sysconfig_1.24.0
```

The SDK and compiler create their own versioned folders under the prefix; SysConfig installs directly into the folder you name, which must be `sysconfig_1.24.0` for the SDK to find it:

```bash
ls ~/ti
```

```text
mcu_plus_sdk_am62ax_11_01_00_16  sysconfig_1.24.0  ti-cgt-armllvm_4.0.1.LTS
```

[![Host terminal in a clean Ubuntu 22.04 container showing the three installed TI tools, the compiler version and the versions expected by the SDK](images/mo62a-manual-789680820c9f3839.png)](images/mo62a-manual-789680820c9f3839.png)

#### Check the tool paths {#real-time-cores-sdk-setup--check-the-tool-paths}

`imports.mak` at the SDK root sets the versions and, on Linux, `TOOLS_PATH ?= $(HOME)/ti`:

```bash
cd ~/ti/mcu_plus_sdk_am62ax_11_01_00_16
grep -E '^(CGT_ARMLLVM_VERSION|SYSCONFIG_VERSION)' imports.mak
```

```text
CGT_ARMLLVM_VERSION=4.0.1.LTS
SYSCONFIG_VERSION=1.24.0
```

Install into `~/ti` as shown so that these defaults apply. Then confirm the compiler runs:

```bash
~/ti/ti-cgt-armllvm_4.0.1.LTS/bin/tiarmclang --version
```

```text
TI Arm Clang Compiler 4.0.1.LTS
Target: arm-ti-none-eabi
Thread model: posix
InstalledDir: /home/dev/ti/ti-cgt-armllvm_4.0.1.LTS/bin
```

This whole page, from the installers to the builds on the next pages, was repeated in a fresh Ubuntu 22.04 container with only the four packages above. The host used for the screenshots runs Ubuntu 24.04.

#### Where things are in the SDK {#real-time-cores-sdk-setup--where-things-are-in-the-sdk}

| Path | Contents |
| --- | --- |
| `examples/drivers/ipc/ipc_rpmsg_echo_linux/` | The Linux echo example that the image runs on the MCU R5F |
| `examples/hello_world/am62ax-sk/mcu-r5fss0-0_freertos/` | Minimal FreeRTOS project; prints to a UART and has no Linux resource table |
| `source/kernel/dpl/` | Driver Porting Layer: tasks, clocks, semaphores, debug log |
| `source/drivers/ipc_rpmsg/`, `source/drivers/ipc_notify/` | RPMsg and IPC notify drivers |
| `docs/api_guide_am62ax/` | Offline copy of the TI user guide |

Each example has one folder per core and OS, for example `am62ax-sk/mcu-r5fss0-0_freertos/ti-arm-clang/`. Use the `mcu-r5fss0-0` folders; `r5fss0-0` is the wakeup (DM) R5F.

Next: [Build and run firmware](#real-time-cores-getting-started).

### Build and run firmware {#real-time-cores-getting-started}

This page rebuilds the TI example `ipc_rpmsg_echo_linux`, which images up to V1.1.2 boot by default and from which the V1.1.3 default firmware is built, and loads your build on the MCU R5F. When the log shows your build time, the whole tool chain, from compiler to remoteproc, is working. The [MCU console](#real-time-cores-mcu-console) then adds your own code.

The example is the reference for Linux interworking in the TI guide ([IPC RP Message Linux Echo](https://software-dl.ti.com/mcu-plus-sdk/esd/AM62AX/11_01_00_16/exports/docs/api_guide_am62ax/EXAMPLES_DRIVERS_IPC_RPMESSAGE_LINUX_ECHO.html)). On start-up it waits for Linux, announces two endpoints, and echoes every message it receives:

| Endpoint | Service name announced to Linux | Used by |
| --- | --- | --- |
| 13 | `ti.ipc4.ping-pong` | Linux kernel test driver |
| 14 | `rpmsg_chrdev` | Linux user space through `/dev/rpmsg*` |

It also implements TI's [graceful shutdown](https://software-dl.ti.com/mcu-plus-sdk/esd/AM62AX/11_01_00_16/exports/docs/api_guide_am62ax/GRACEFUL_REMOTECORE_SHUTDOWN.html): when Linux stops the core, the firmware closes its drivers, acknowledges, and halts. Keep that code in your own firmware.

#### Build on the host {#real-time-cores-getting-started--build-on-the-host}

Build the MCU R5F FreeRTOS project with the SDK makefile:

```bash
cd ~/ti/mcu_plus_sdk_am62ax_11_01_00_16
make -s -C examples/drivers/ipc/ipc_rpmsg_echo_linux/am62ax-sk/mcu-r5fss0-0_freertos/ti-arm-clang \
     all PROFILE=release
```

The last lines of the build output:

```text
Linking: am62ax:mcu-r5fss0-0:freertos:ti-arm-clang ipc_rpmsg_echo_linux.release.out Done !!!
Boot image: am62ax:mcu-r5fss0-0:freertos:ti-arm-clang .../ipc_rpmsg_echo_linux.release.appimage Done !!!
Boot image: am62ax:mcu-r5fss0-0:freertos:ti-arm-clang .../ipc_rpmsg_echo_linux.release.appimage.hs_fs Done !!!
```

SysConfig also prints `The device AM62A7-Q1 has been automatically selected`; the SDK examples name that part number, and the warning does not affect the build.

The `ti-arm-clang` folder now holds several images. For Linux, use `ipc_rpmsg_echo.mcu-r5f0_0.release.strip.out`, a 54 KB ELF file without debug sections:

| File | Size | Use |
| --- | --- | --- |
| `ipc_rpmsg_echo.mcu-r5f0_0.release.strip.out` | 54164 bytes | Load from Linux (this page) |
| `ipc_rpmsg_echo_linux.release.out` | about 515 KB, depends on the install path | Same program with symbols, for CCS debugging |
| `*.appimage`, `*.rprc` |  | TI secondary boot loader flows; not used with Linux |

[![Host build of the TI ipc_rpmsg_echo_linux example for the MCU R5F, ending with the strip.out and .out firmware files](images/mo62a-manual-0f70903b5a82e9ec.png)](images/mo62a-manual-0f70903b5a82e9ec.png)

`PROFILE=debug` also works and keeps assertions and symbols for CCS debugging. Building an example does not rebuild the SDK libraries; run `make -s libs PROFILE=release` first only if you change library sources.

#### Copy the firmware to the board {#real-time-cores-getting-started--copy-the-firmware-to-the-board}

Install the new image under its own name, so the image's default file stays untouched:

```bash
scp examples/drivers/ipc/ipc_rpmsg_echo_linux/am62ax-sk/mcu-r5fss0-0_freertos/ti-arm-clang/ipc_rpmsg_echo.mcu-r5f0_0.release.strip.out \
    YOUR_USERNAME@BOARD_HOSTNAME.local:/tmp/
```

On the board:

```bash
sudo install -m 0644 /tmp/ipc_rpmsg_echo.mcu-r5f0_0.release.strip.out /lib/firmware/mo62a-mcu-r5f-echo.out
```

#### Load it on the MCU R5F {#real-time-cores-getting-started--load-it-on-the-mcu-r5f}

A firmware name can only be changed while the core is stopped. Select the core by name, then stop, switch and start it:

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

`sudo dmesg` shows the core stopping, the new image booting, and the two endpoints that the firmware announces:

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

[![SSH session on Mo62A stopping the MCU R5F, loading the rebuilt echo firmware, the kernel log of the boot and the firmware trace with the new build time](images/mo62a-manual-a4094605520931d9.png)](images/mo62a-manual-a4094605520931d9.png)

!!! danger "Reload the TI echo example only a few times per boot"
    The unmodified TI example synchronizes with the DM R5F and C7x every time it starts. On Mo62A image V1.1.0 the fifth start of the MCU R5F after a board boot hung in that step in all three of our tests, twice with the stock firmware and once with a modified build. Linux then cannot stop the core and the board must be rebooted. Use it to check your tool chain, then base your own firmware on the [MCU console](#real-time-cores-mcu-console), which removes this synchronization. Details are in [Known issues](#real-time-cores-examples--the-ti-echo-example-hangs-after-repeated-reloads).

The `firmware` value written here lasts until the next reboot; the board then boots the image default again. To make your firmware the default, see [Make the change persistent](#real-time-cores-getting-started--make-the-change-persistent).

!!! warning "warning"
    Only operate on `79000000.r5f`. Stopping `78000000.r5f` (Device Manager) or `7e000000.dsp` (C7x, used by AI) disrupts system services; see [Overview](#real-time-cores-overview--which-core-can-you-use).

#### Read the firmware log {#real-time-cores-getting-started--read-the-firmware-log}

`DebugP_log()` output from the firmware goes to a ring buffer in shared memory that Linux exposes through debugfs. Reading it needs root:

```bash
sudo cat /sys/kernel/debug/remoteproc/${MCU##*/}/trace0
```

```text
[mcu-r5f0-0]     0.000495s : [IPC RPMSG ECHO] Version: REL.MCUSDK.K3.11.01.00.16+ (Oct 21 2026 13:46:57):
[mcu-r5f0-0]     0.006041s : [IPC RPMSG ECHO] Remote Core waiting for messages at end point 13 ... !!!
[mcu-r5f0-0]     0.011011s : [IPC RPMSG ECHO] Remote Core waiting for messages at end point 14 ... !!!
```

The first line shows the SDK version and the time of your build, so you can tell your image from the shipped one (`11.01.00.03`, `Jun 16 2025 08:51:33`). The two "waiting for messages" lines mean the firmware reached its receive loop. The buffer is about 1 MiB and wraps; it is a development aid, not a persistent log. Do not log from interrupt handlers (TI: log calls there have no effect) or on every message in a time-critical path.

#### Confirm that Linux can talk to it {#real-time-cores-getting-started--confirm-that-linux-can-talk-to-it}

When the firmware announces its endpoints, Linux creates RPMsg channels for it. Find the ones that belong to the MCU R5F:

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

Then run the message test from [Linux communication](#real-time-cores-rpmsg--measure-the-round-trip). With this build it passed 1000/1000 messages, median round trip 38.0 µs.

#### Make the change persistent {#real-time-cores-getting-started--make-the-change-persistent}

At boot, Linux starts the MCU R5F with `/lib/firmware/am62a-mcu-r5f0_0-fw`. From image V1.1.3 this link points to `mo62a-mcu-console.out`, the [MCU console](#real-time-cores-mcu-console); on V1.1.2 and earlier it points to `/opt/ti/firmware/am62a-mcu-r5f0_0-fw`. To boot your firmware by default, point the link at your file. This example uses the MCU console firmware, which is suitable for repeated reloads and is already the default from V1.1.3:

```bash
sudo ln -sfn /lib/firmware/mo62a-mcu-console.out /lib/firmware/am62a-mcu-r5f0_0-fw
sudo reboot
```

After the reboot `sudo dmesg` shows the size of your image, and the firmware answers:

```text
remoteproc remoteproc1: Booting fw image am62a-mcu-r5f0_0-fw, size 59316
```

```text
$ sudo mcu-console version
Mo62A MCU console, REL.MCUSDK.K3.11.01.00.16+, built Oct 21 2026 13:52:25, 800000000 Hz
```

Leave `/opt/ti/firmware/am62a-mcu-r5f0_0-fw` itself unchanged, so that [restoring](#real-time-cores-examples--restore-the-original-firmware) only resets the link. Both directions were tested with a reboot. Image updates may replace these links.

### Linux communication (RPMsg) {#real-time-cores-rpmsg}

RPMsg carries messages between Linux and a remote core over shared-memory buffers (VRINGs) and a hardware mailbox interrupt. It defines addressing, not your payload: the two sides agree on an endpoint number and a message format. In TI's terms the R5F endpoint is a server port and the Linux program a client ([IPC guide](https://software-dl.ti.com/mcu-plus-sdk/esd/AM62AX/11_01_00_16/exports/docs/api_guide_am62ax/IPC_GUIDE.html)).

!!! info "Tested"
    Everything on this page was run on Mo62A image V1.1.0 against the TI `ipc_rpmsg_echo_linux` firmware on endpoint 14: the copy shipped in the image, and the rebuild from [Build and run firmware](#real-time-cores-getting-started), which is what the screenshot shows.

#### How Linux user space reaches the R5F {#real-time-cores-rpmsg--how-linux-user-space-reaches-the-r5f}

| Layer | On Mo62A |
| --- | --- |
| Kernel | `rpmsg_char` driver creates `/dev/rpmsg_ctrlN` per core and a `/dev/rpmsgN` per endpoint you open |
| Library | TI `ti-rpmsg-char` 0.6.9: `/opt/ti/edgeai/lib/libti_rpmsg_char.so` (headers are not installed) |
| Firmware | Announces `rpmsg_chrdev` on endpoint 14 and replies on the sender's endpoint |

The library finds the right control device for a core, creates a local endpoint, and gives you a file descriptor that you `write()` to and `read()` from. Each message is at most 512 bytes in total, including the RPMsg header, so keep payloads at or below 496 bytes.

Device nodes are root-only on the image. Run the programs below with `sudo` rather than relaxing the permissions on `/dev/rpmsg*`.

#### Get the library headers {#real-time-cores-rpmsg--get-the-library-headers}

The library in the image matches TI tag `0.6.9`. Fetch the same source on the board (or copy it from a host) to get `ti_rpmsg_char.h`, `rproc_id.h` and the example program:

```bash
git clone --branch 0.6.9 --depth 1 https://git.ti.com/git/rpmsg/ti-rpmsg-char.git
cd ti-rpmsg-char
```

`rproc_id.h` names the cores. On AM62A the MCU R5F is `R5F_MCU0_0` (`0`) and the C7x is `DSP_C71_0` (`8`).

#### Exchange messages {#real-time-cores-rpmsg--exchange-messages}

Build TI's example on the board with the preinstalled GCC and run it against the MCU R5F:

```bash
gcc -O2 -Iinclude examples/rpmsg_char_simple.c -o rpmsg_char_simple \
    -L/opt/ti/edgeai/lib -lti_rpmsg_char -Wl,-rpath,/opt/ti/edgeai/lib -lpthread
sudo ./rpmsg_char_simple -r 0 -n 10
```

[![SSH session on Mo62A listing the MCU R5F RPMsg channels, a passing rpmsg_char_simple run and 1000 matched messages from rpmsg_echo_latency](images/mo62a-manual-676a801bc3f9d54c.png)](images/mo62a-manual-676a801bc3f9d54c.png)

```text
Sending message #9: hello there 9!
Received message #9: round trip delay(usecs) = 35160
hello there 9!

Communicated 10 messages successfully on rpmsg-char-0-3288

TEST STATUS: PASSED
```

`-p` selects the remote endpoint (default 14) and `-n` the message count.

!!! note "note"
    The delay printed by `rpmsg_char_simple` is the difference of the `tv_nsec` fields only. It is in nanoseconds despite the `usecs` label, and is wrong whenever the second changes between send and receive. The line above therefore means about 35 µs. Use the program in the next section for measurements.

#### Measure the round trip {#real-time-cores-rpmsg--measure-the-round-trip}

[`rpmsg_echo_latency.c`](https://developer.inhand.com/docs/downloads/real-time-cores/rpmsg_echo_latency.c) sends numbered messages, waits for each reply with a 1 s timeout, checks that the reply matches, and reports the distribution of full `CLOCK_MONOTONIC` round-trip times. Build it in the `ti-rpmsg-char` folder:

```bash
gcc -O2 -Wall -Iinclude rpmsg_echo_latency.c -o rpmsg_echo_latency \
    -L/opt/ti/edgeai/lib -lti_rpmsg_char -Wl,-rpath,/opt/ti/edgeai/lib
sudo ./rpmsg_echo_latency 0 1000      # rproc id, message count [, endpoint]
```

Result on the test board with Linux otherwise idle:

```text
rproc 0, remote port 14, local port 1025, 1000 messages
round trip us: min 29.2 median 33.5 avg 34.7 p99 59.7 max 124.5
RESULT: PASS 1000/1000 replies matched
```

Longer runs of 10000 messages, idle and with all four Cortex-A53 cores kept busy by four shell loops (`timeout 60 sh -c 'while :; do :; done' &`, four times):

| Linux load | Messages matched | Median | p99 | Max |
| --- | --- | --- | --- | --- |
| Idle | 10000/10000 | 37.9 µs | 100.9 µs | 1988.4 µs |
| 4 busy loops | 10000/10000 | 35.1 µs | 485.6 µs | 6306.1 µs |

This is the time from a Linux `write()` to the matching `read()`, including two kernel crossings and Linux scheduling. It is not the R5F's response time: the median hardly changes under load, while the tail grows with Linux scheduling. Ordinary-priority loops already raise the maximum to several milliseconds. Design the protocol so that the R5F never waits on Linux inside a time-critical loop.

A wrong endpoint fails cleanly instead of hanging:

```text
$ sudo ./rpmsg_echo_latency 0 3 99
cannot open rproc 0 port 99
```

#### Find which core owns an endpoint {#real-time-cores-rpmsg--find-which-core-owns-an-endpoint}

`/dev/rpmsgN` numbers are assigned in creation order. Resolve the owner through sysfs instead of assuming a number:

```bash
for e in /sys/class/rpmsg/rpmsg[0-9]*; do
  printf '%s  %s\n' "${e##*/}" "$(readlink -f "$e/device")"
done
```

A path containing `79000000.r5f` belongs to the MCU R5F; `78000000.r5f` and `7e000000.dsp` belong to the Device Manager and the C7x. The C7x also answers on endpoint 14 (`-r 8`), but its firmware serves the AI stack; do not use it as a test target while AI applications run.

#### Designing your own protocol {#real-time-cores-rpmsg--designing-your-own-protocol}

- Fix the endpoint number and announce it from the firmware with `RPMessage_announce()` after `RPMessage_waitForLinuxReady()`.
- Put a command ID and a length or version field at the start of every payload; reply on the sender's endpoint with a status.
- Use a timeout on every Linux read, as `rpmsg_echo_latency.c` does with `poll()`, and handle the core being restarted: the endpoint disappears and must be reopened.
- For data larger than one message, place it in a shared buffer agreed between both sides and send only its offset.

The [MCU console](#real-time-cores-mcu-console) applies this to a small text-command protocol on endpoint 15.

### MCU console {#real-time-cores-mcu-console}

The MCU console is a minimal example of your own code on the MCU R5F: a FreeRTOS task that answers text commands, and a Linux command, `mcu-console`, to type them. Use it from an SSH session or from a terminal on the Mo62A desktop.

From image V1.1.3 the MCU R5F boots this firmware by default (`/lib/firmware/mo62a-mcu-console.out`). The image does not include the Linux command; install `mcu-console` as shown in [Try it without building](#real-time-cores-mcu-console--try-it-without-building).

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

#### Use the console {#real-time-cores-mcu-console--use-the-console}

The console needs the console firmware on the MCU R5F; [Try it without building](#real-time-cores-mcu-console--try-it-without-building) installs it. Then use whichever access method you prefer.

##### SSH {#real-time-cores-mcu-console--ssh}

Connect from your computer as described in [First boot](#getting-started-first-boot--ssh), then run `sudo mcu-console`. The commands and replies below were recorded over SSH:

[![SSH session on Mo62A using mcu-console interactively and with a single command against the MCU R5F console firmware](images/mo62a-manual-8d5c35241e2d4f34.png)](images/mo62a-manual-8d5c35241e2d4f34.png)

##### Local desktop {#real-time-cores-mcu-console--local-desktop}

On the HDMI desktop, open a terminal from the Applications menu and run the same commands:

[![Mo62A XFCE desktop on HDMI with a local terminal running mcu-console against the MCU R5F console firmware](images/mo62a-manual-9dba4bf486ba98ef.png)](images/mo62a-manual-9dba4bf486ba98ef.png)

#### Commands {#real-time-cores-mcu-console--commands}

| Command | Reply |
| --- | --- |
| `help` | List of commands |
| `version` | SDK version, build date and time, R5F clock |
| `uptime` | Time since the firmware started |
| `load` | Total R5F CPU load measured by FreeRTOS |
| `tasks` | FreeRTOS tasks with state, priority and unused stack in bytes |
| `echo <text>` | Returns `<text>` |

Anything else returns `unknown command '<name>', try help`. Each reply fits in one RPMsg message, at most 496 bytes.

#### How it works {#real-time-cores-mcu-console--how-it-works}

The console is added to the TI `ipc_rpmsg_echo_linux` example rather than replacing it, so the echo endpoints and TI's graceful shutdown keep working:

| Side | Part | Role |
| --- | --- | --- |
| R5F | `mo62a_console.c` | Creates endpoint 15, announces it to Linux as `rpmsg_chrdev`, and runs a task that reads one command, builds the reply and sends it back |
| R5F | `ipc_rpmsg_echo.c` | Unchanged TI code plus one call to `mo62a_console_start()` after Linux is ready |
| R5F | `example.syscfg` | IPC with the DM R5F and the C7x set to `NONE`, so the firmware talks to Linux only; see [Known issues](#real-time-cores-examples--the-ti-echo-example-hangs-after-repeated-reloads) |
| Linux | kernel `rpmsg_char` | Creates a `/dev/rpmsgN` device for the announced endpoint |
| Linux | `mcu-console` | Python script: finds the device of endpoint 15 on `79000000.r5f`, writes the command, waits up to 1 s for the reply |

The console task waits for messages with a 100 ms timeout so that it notices when Linux stops the core, and then exits. No library or compiler is needed on the board.

#### Try it without building {#real-time-cores-mcu-console--try-it-without-building}

Download the prebuilt firmware and the Linux command. The firmware was built from the source below with the [SDK setup](#real-time-cores-sdk-setup) tool versions.

- [mo62a-mcu-console.out](https://developer.inhand.com/docs/downloads/real-time-cores/mo62a-mcu-console.out) (59316 bytes) and its [SHA-256](https://developer.inhand.com/docs/downloads/real-time-cores/mo62a-mcu-console.out.sha256)
- [mcu-console.py](https://developer.inhand.com/docs/downloads/real-time-cores/mcu-console.py), installed on the board as `mcu-console`

Copy the firmware, its checksum file and the Python client to the board. Keep a serial console available and follow the [reload limits](#real-time-cores-examples) before changing firmware. The subshell below stops on any failure without closing your login shell:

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

The kernel log shows the extra channel for endpoint 15 (`0xf`):

```text
remoteproc remoteproc1: Booting fw image mo62a-mcu-console.out, size 59316
remoteproc remoteproc1: remote processor 79000000.r5f is now up
virtio_rpmsg_bus virtio0: creating channel ti.ipc4.ping-pong addr 0xd
virtio_rpmsg_bus virtio0: creating channel rpmsg_chrdev addr 0xe
virtio_rpmsg_bus virtio0: creating channel rpmsg_chrdev addr 0xf
```

and the firmware log reports the console:

```text
[mcu-r5f0-0]     0.017495s : [MO62A CONSOLE] ready at end point 15
```

Run single commands from scripts by passing them as arguments:

```bash
sudo mcu-console load
sudo mcu-console echo hello from Linux
```

```text
cpu load 0.03 %
hello from Linux
```

#### Build it yourself {#real-time-cores-mcu-console--build-it-yourself}

Get [mo62a_mcu_console.diff](https://developer.inhand.com/docs/downloads/real-time-cores/mo62a_mcu_console.diff) (it also contains [mo62a_console.c](https://developer.inhand.com/docs/downloads/real-time-cores/mo62a_console.c)). On the host, copy the TI example and apply it:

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

The patch adds `mo62a_console.c` to the makefile, renames the output to `mo62a_mcu_console`, adds two lines to `ipc_rpmsg_echo.c`, and disables IPC with the DM R5F and C7x in `example.syscfg`. The firmware for Linux is `ipc_rpmsg_echo.mcu-r5f0_0.release.strip.out` in the `ti-arm-clang` folder; copy it to the board as `mo62a-mcu-console.out` and load it as above. Your build has a different build time and therefore a different checksum.

[![Host terminal copying the TI example, applying the MCU console patch and building the firmware](images/mo62a-manual-a5cd6eca13ccf2c6.png)](images/mo62a-manual-a5cd6eca13ccf2c6.png)

#### Add a command {#real-time-cores-mcu-console--add-a-command}

Commands are matched in `console_execute()`. To add one, compare the command word and write the reply into `out`:

```c
else if (strcmp(line, "ticks") == 0)
{
    snprintf(out, size, "%u ticks", (unsigned)ClockP_getTicks());
}
```

Use the SDK's Driver Porting Layer (`ClockP`, `TaskP`, `SemaphoreP`) or FreeRTOS calls that the SDK configuration enables. For example, `xPortGetFreeHeapSize()` does not link: the SDK builds FreeRTOS with `heap_3`, which uses the C library allocator.

Rebuild, copy and reload the firmware. Keep each reply under 496 bytes, and keep slow work out of the console task if your firmware also has time-critical tasks: give those a higher priority than the console (`CONSOLE_TASK_PRI` is 8).

#### Tested on Mo62A {#real-time-cores-mcu-console--tested-on-mo62a}

- All six commands, interactive mode and single-command mode, over SSH and in a terminal on the Mo62A desktop.
- Without `sudo` the command stops with `/dev/rpmsg5: permission denied, run with sudo`.
- The TI echo endpoint 14 keeps working: 1000/1000 messages matched with [`rpmsg_echo_latency`](#real-time-cores-rpmsg--measure-the-round-trip) while the console firmware ran.
- 30 consecutive stop, load and start cycles of the console firmware: 30/30 reached the receive loop and passed an echo test.
- `echo stop` completes in about 0.1 s and the state becomes `offline`; `mcu-console` then reports `MCU console not found`. After `echo start` the console answers again.
- With the console firmware on the MCU R5F, the C7x AI [benchmark](#application-development-ai-benchmarks) still offloaded 329/329 nodes, median 10.84 ms over 100 runs.

To return to the image firmware, follow [Restore the original firmware](#real-time-cores-examples--restore-the-original-firmware).

### Recovery, known issues and status {#real-time-cores-examples}

#### Restore the original firmware {#real-time-cores-examples--restore-the-original-firmware}

The default firmware depends on the image: from V1.1.3 it is `/lib/firmware/mo62a-mcu-console.out` ([MCU console](#real-time-cores-mcu-console)), on V1.1.2 and earlier the TI echo example in `/opt/ti/firmware/am62a-mcu-r5f0_0-fw`. Both stay in place unless you overwrite them. To go back:

##### 1. Reset the boot link {#real-time-cores-examples--1-reset-the-boot-link}

If you changed the boot link, point it back. Image V1.1.3 and later:

```bash
sudo ln -sfn mo62a-mcu-console.out /lib/firmware/am62a-mcu-r5f0_0-fw
```

Image V1.1.2 and earlier:

```bash
sudo ln -sfn /opt/ti/firmware/am62a-mcu-r5f0_0-fw /lib/firmware/am62a-mcu-r5f0_0-fw
```

##### 2. Load the original firmware {#real-time-cores-examples--2-load-the-original-firmware}

Load it now without rebooting, or reboot and let the core start from the link:

```bash
MCU=$(grep -l '^79000000.r5f$' /sys/class/remoteproc/remoteproc*/name | xargs dirname)
echo stop | sudo tee "$MCU/state"
echo -n am62a-mcu-r5f0_0-fw | sudo tee "$MCU/firmware"
echo start | sudo tee "$MCU/state"
```

##### 3. Confirm the file and the running version {#real-time-cores-examples--3-confirm-the-file-and-the-running-version}

```bash
sha256sum "$(readlink -f /lib/firmware/am62a-mcu-r5f0_0-fw)"
sudo head -1 /sys/kernel/debug/remoteproc/${MCU##*/}/trace0
```

```text
29228716885522642ba205e9b1256f33d08b32512699c0fbedf2bc1bfb502a4c  /opt/ti/firmware/am62a-mcu-r5f0_0-fw
[mcu-r5f0-0]     0.000502s : [IPC RPMSG ECHO] Version: REL.MCUSDK.K3.11.01.00.03+ (Jun 16 2025 08:51:33):
```

The checksum above is the one recorded on image V1.1.0 in [Overview](#real-time-cores-overview--firmware-files). On image V1.1.3 the link resolves to `/usr/lib/firmware/mo62a-mcu-console.out` with SHA-256 `b74622b86f0a237ae103791df5d7f20f0d6a45ee2ca46127b83b2aa9f18ea693`. Files you installed, such as `/lib/firmware/mo62a-mcu-console.out` and `/usr/local/bin/mcu-console`, can stay or be removed with `sudo rm`.

#### Known issues {#real-time-cores-examples--known-issues}

##### The TI echo example hangs after repeated reloads {#real-time-cores-examples--the-ti-echo-example-hangs-after-repeated-reloads}

Symptom: After the MCU R5F has been started several times since the board booted, a new start shows only the first line in the trace log:

```text
[mcu-r5f0-0]     0.000487s : [IPC RPMSG ECHO] Version: REL.MCUSDK.K3.11.01.00.03+ (Jun 16 2025 08:51:33):
```

The RPMsg channels appear but no message is answered, and the next `echo stop` fails after 5 s:

```text
platform 79000000.r5f: k3_r5_rproc_stop: timeout waiting for rproc completion event
remoteproc remoteproc1: can't stop rproc: -16
```

Reproduced over SSH with the stock image firmware and [reload-cycle.sh](https://developer.inhand.com/docs/downloads/real-time-cores/reload-cycle.sh): the fourth reload, the fifth start since boot, does not reach the receive loop, and the core can no longer be stopped:

[![SSH session on Mo62A: the stock MCU R5F firmware hangs on the fourth reload, echo stop fails with Device or resource busy, the kernel reports can't stop rproc -16 and the trace has only the version line](images/mo62a-manual-bd3e433119f363b6.png)](images/mo62a-manual-bd3e433119f363b6.png)

Observed behavior and working diagnosis: in three tests, twice with the stock firmware and once with a modified build, the fifth start after a board boot hung; the board boot itself counts as the first start. At start-up, `ipc_rpmsg_echo_linux` calls `IpcNotify_syncAll()`, which sends a sync message through a hardware mailbox to every RTOS core enabled in its SysConfig, here the DM R5F and the C7x. `IpcNotify_sendMsg()` waits for free space in the mailbox FIFO in a loop, and it runs in the highest-priority task (31), so the receive tasks (priority 8) and the shutdown handling cannot run while it waits. The fixed count of successful starts suggests that the other cores do not read the sync messages of a restarted MCU R5F, so the FIFO fills up. We did not read the mailbox registers to confirm this, but removing the sync, as described below, made the problem disappear.

Recovery: The R5F remoteproc driver in this kernel stops the core only after the firmware acknowledges a shutdown request; it has no forced stop. Reboot the board.

Avoidance: A firmware that talks only to Linux does not need the sync. Set IPC with the other RTOS cores to `NONE` in the example's `example.syscfg` (SysConfig: TI DRIVERS, IPC):

```text
ipc.r5fss0_0              = "NONE";
ipc.c75ss0_0              = "NONE";
```

The [MCU console](#real-time-cores-mcu-console) does this. It then passed 30 consecutive stop, load and start cycles, and the C7x AI benchmark was unaffected. Image V1.1.3 boots the MCU console by default for this reason: [suspend-to-idle](#system-configuration-sleep-and-wake) stops and restarts the MCU R5F in every cycle, so with the TI example loaded it is refused from the fifth cycle after a board boot. If your firmware really needs IPC with the C7x or DM R5F, it must also handle repeated starts on both sides; that case has not been tested on Mo62A.

The test script is [reload-cycle.sh](https://developer.inhand.com/docs/downloads/real-time-cores/reload-cycle.sh). Put it next to the `rpmsg_echo_latency` program from [Linux communication](#real-time-cores-rpmsg--measure-the-round-trip) and run `sudo bash reload-cycle.sh <firmware name> <cycles>`; it loads the firmware repeatedly, waits for the "end point 14" log line, and runs an echo test each time. Expect to reboot if you run it with the unmodified TI example.

##### Other observations {#real-time-cores-examples--other-observations}

- The delay printed by TI's `rpmsg_char_simple` example is in nanoseconds although it is labelled `usecs`, and ignores the seconds field. See [Linux communication](#real-time-cores-rpmsg--exchange-messages).
- SysConfig warns `The device AM62A7-Q1 has been automatically selected` for the SDK examples. The builds are unaffected.
- `xPortGetFreeHeapSize()` does not link, because the SDK builds FreeRTOS with `heap_3`.

#### Troubleshooting {#real-time-cores-examples--troubleshooting}

| Observation | Check |
| --- | --- |
| `echo stop` returns `Device or resource busy` | `sudo dmesg` for `timeout waiting for rproc completion event`: the firmware no longer responds, reboot. See the known issue above |
| `can't change firmware while running` | Stop the core first; the state must be `offline` |
| `echo start` fails with `No such file or directory`, the core stays `offline` | `sudo dmesg` shows `Direct firmware load for <name> failed with error -2`: the name written to `firmware` must be a file in `/lib/firmware` |
| Trace stops after the version line | The firmware is blocked before its tasks run; for the TI example see the known issue above |
| `mcu-console` reports `MCU console not found` | The console firmware is not running, or the core is stopped: `cat $MCU/state $MCU/firmware` |
| `permission denied` on `/dev/rpmsg*` or `trace0` | Use `sudo`; the device nodes and debugfs are root-only |
| Reply missing within the timeout | The endpoint number or the firmware protocol does not match; check the channel list in `/sys/bus/rpmsg/devices` |

#### What has been tested {#real-time-cores-examples--what-has-been-tested}

All results are from one Mo62A running image V1.1.0 (Linux 6.12.35 PREEMPT_RT), with MCU+ SDK 11.01.00.16, TI Arm Clang 4.0.1.LTS and SysConfig 1.24.0.

| Item | Result |
| --- | --- |
| SDK, compiler and SysConfig installation | Installer checksums matched ti.com; repeated from scratch in a clean Ubuntu 22.04 container |
| Build of the TI echo example and the MCU console | Built on Ubuntu 24.04 and in the clean container |
| Loading firmware from Linux, trace log, kernel log | Tested with the TI echo build and the MCU console |
| Linux user-space messaging | `rpmsg_char_simple` passed; 1000/1000 messages in `rpmsg_echo_latency` |
| MCU console commands, single and interactive | Tested |
| Repeated reloads | TI echo example: hangs on the fifth start after boot (3 of 3 tests). MCU console: 30/30 |
| Graceful stop and restart | Tested with the MCU console |
| Firmware at boot through the link, and restoring it | Tested with a reboot in each direction |
| C7x AI benchmark while custom firmware runs on the MCU R5F | 329/329 nodes offloaded, results unchanged |

Not covered here: JTAG debugging with CCS, low-power modes, using main-domain peripherals or pins from the MCU R5F, the wakeup (DM) R5F, firmware for the C7x, timing guarantees of R5F tasks, and real-time control applications such as motors or CAN. For those, follow the [TI MCU+ SDK user guide](https://software-dl.ti.com/mcu-plus-sdk/esd/AM62AX/11_01_00_16/exports/docs/api_guide_am62ax/index.html) and validate on your hardware.

## Hardware development — Mo 62A {#hardware-development}

Start with the specifications, identify the connectors, then check power, cooling and mechanical fit for your target board. Published ratings, design references and recorded tests are identified separately on each page.

### Hardware guides {#hardware-development--hardware-guides}

| Guide | What you will find |
| --- | --- |
| [Overview & specifications](#hardware-development-overview) | Product specifications, configuration and validation scope |
| [Hardware interfaces](#hardware-development-hardware-interfaces) | Connector map, electrical requirements and expansion signals |
| [Power & thermal](#hardware-development-power-and-thermal) | Supply ratings, measured workloads, cooling and sensor readings |
| [Mechanical](#hardware-development-mechanical) | 2D drawings, STEP model, dimensions and enclosure clearance |
| [Schematics](#hardware-development-schematics) | Circuit files, sheet index and source/revision notes |
| [Hardware revisions](#hardware-development-hardware-revisions) | PCB/assembly identification and document versions |

### Hardware files {#hardware-development--hardware-files}

Use [Resource download](#resource-download) for the datasheet, schematics, component placement, mechanical drawing (2D), mechanical drawing (DXF), 3D model (STEP) and 40-pin header pinout. Keep each file's version and SHA-256 checksum with your design records.

### Overview & specifications {#hardware-development-overview}

Mo62A is built on the TI AM62A vision processor. The table below distinguishes product specifications from the selected system image; hardware ratings are not application benchmark results. See [AI benchmarks](#application-development-ai-benchmarks) for measured inference times and [Real-time cores](#real-time-cores-overview) for the actual remote-processor ownership.

[![Mo 62A board — component-side top view](images/mo62a-manual-20492a81ce59449c.png)](https://developer.inhand.com/docs/img/boards/mo-62a.png)

#### Specifications {#hardware-development-overview--specifications}

##### Hardware {#hardware-development-overview--hardware}

| Parameter | Specification |
| --- | --- |
| Processor | TI AM62A74, 4 × Arm Cortex-A53 up to 1.4 GHz; MCU Cortex-R5F + Device Manager Cortex-R5F (reserved) |
| AI accelerator | C7x DSP + MMA, 2 TOPS |
| ISP / vision | On-chip ISP + VPAC (RGB-IR, WDR, LDC) |
| Memory | LPDDR4, 2 / 4 GB (2 GB default); models MO62A-2G / MO62A-4G |
| Storage | microSD card |
| Ethernet | 1 × Gigabit Ethernet |
| USB | 4 × USB 2.0 Type-A |
| Display | 1 × micro HDMI |
| Camera | 1 × 4-lane MIPI CSI-2, 22-pin / 0.5 mm FPC; verify cable pinout and contact orientation |
| Audio | 3.5 mm jack; PCM via 40-pin header |
| Expansion | 40-pin header: GPIO / I²C / SPI / UART / PWM / PCM, 3.3 V logic |
| Debug | 1 × TTL UART console (115200 8N1) |
| Fan | 1 × 4-pin fan header |
| Button | 1 × Power button (S1, PMIC input; behaviour depends on software configuration) |
| LEDs | PWR, USER |
| RTC | External RTC and battery connector; battery retention not tested |

##### Wireless {#hardware-development-overview--wireless}

| Parameter | Specification |
| --- | --- |
| Wi-Fi | Wi-Fi 5 (802.11ac), dual-band |
| Bluetooth | BLE 4.2 |
| Antenna | On-board snap-on antenna |

##### Power & mechanical {#hardware-development-overview--power--mechanical}

| Parameter | Specification |
| --- | --- |
| Power input | USB Type-C, 5 V / 5 A |
| Power consumption | 25 W maximum rating (not measured workload power) |
| Dimensions / weight | 85 × 56 mm, 47 g |
| Cooling | Active fan (optional); 4-pin fan connector |
| Operating temperature | 0 – 50 °C |
| Storage temperature | -20 – 70 °C |

##### Software {#hardware-development-overview--software}

| Parameter | Specification |
| --- | --- |
| Operating system | Debian (trixie), Linux 6.12.35; image V1.1.3 |
| AI runtime | TI TIDL with ONNX Runtime / TFLite |
| Development | Python, C/C++, OpenCV, GStreamer, NumPy, apt |
| Security | SoC security capabilities; board secure-boot provisioning not validated |

#### Design reference and validation scope {#hardware-development-overview--design-reference-and-validation-scope}

Use [Schematics](#hardware-development-schematics--preview-and-connector-references) for the system block diagram and circuit sources, and [Hardware interfaces](#hardware-development-hardware-interfaces--connector-map) for connector locations. Design diagrams are not checklists of enabled or validated features: the board has no on-board PoE PD/power converter, and the tested system boots from microSD rather than the optional eMMC block in the older schematic.

| Area | Evidence available | Boundary |
| --- | --- | --- |
| Linux system | [First boot](#getting-started-first-boot) and [system information](#mo-os-using-mo-os) | Results apply to the documented image and development board |
| AI inference | [Python/C++ APIs](#application-development-ai-inference-apis), sample models and measured runs | An accelerator TOPS rating is not model FPS |
| Camera | [IMX219 JPEG capture](#application-development-camera-and-video) | CPU JPEG encode after TI ISP; hardware encode not qualified |
| Expansion | [GPIO, UART5 and PWM loopbacks](#application-development-gpio-and-peripherals) | No blanket HAT, SPI or external I²C certification |
| Power and cooling | Product ratings and [six measured workloads](#hardware-development-power-and-thermal) | Manual meter readings and sensor logs, not absolute maximum power or environmental qualification |
| MCU R5F / FreeRTOS | [MCU console](#real-time-cores-mcu-console), RPMsg, 30 reload cycles and AI coexistence | Validated example on the MCU R5F; DM R5F remains reserved for system management |
| Secure boot | SoC/SDK capabilities and [provisioning guidance](#low-level-development-secure-boot) | Board key provisioning has not been validated |

Memory capacity is an ordered hardware option: 2 GB (default) or 4 GB, as listed in Datasheet V1.5. Confirm the purchased SKU and use `free -h` to inspect memory visible to Linux; reservations mean this is not a direct reading of fitted DRAM capacity.

#### Integration references {#hardware-development-overview--integration-references}

- [Hardware interfaces](#hardware-development-hardware-interfaces): physical pins, voltage, Linux mapping and connector-reference discrepancies.
- [Power & thermal](#hardware-development-power-and-thermal): supply ratings, measured workloads and live sensor readings.
- [Mechanical](#hardware-development-mechanical): downloadable assembly STEP, checksum verification, CAD views and the limits of nominal dimensions.
- [Schematics](#hardware-development-schematics) and [hardware revisions](#hardware-development-hardware-revisions): verified downloads and identification limits.
- [Compare the boards](https://developer.inhand.com/hardware/#compare): product-level comparison; verify the target board's own tested workflows before migration.

#### Downloads {#hardware-development-overview--downloads}

| Document | Version | Download |
| --- | --- | --- |
| Datasheet | V1.5 | [PDF](https://developer.inhand.com/docs/downloads/hardware/mo62a/Mo62A_datasheet_V1.5-20261026.pdf) |

Verify downloads against [SHA-256 checksums](https://developer.inhand.com/docs/downloads/hardware/mo62a/SHA256SUMS.txt).

See [Resource download](#resource-download) for all hardware files and [OS images](https://developer.inhand.com/software/#os-images) for system images.

### Hardware interfaces {#hardware-development-hardware-interfaces}

Start with the connector map, check the electrical requirements, then use the [40-pin table](#hardware-development-hardware-interfaces--expansion-header) to find the signal and Linux GPIO line. For runnable GPIO, UART and PWM examples, continue with [GPIO & peripherals](#application-development-gpio-and-peripherals).

!!! warning "Disconnect power before wiring"
    Header signals use 3.3 V logic. Do not apply 5 V to a GPIO, connect two outputs together, or assume that a mechanically compatible HAT has compatible signals and software. Locate physical pin 1 on your board before connecting anything.

<a id="hardware-development-hardware-interfaces--locate-the-board-features"></a>

#### Connector map {#hardware-development-hardware-interfaces--connector-map}

The component-side reference below uses the standard Mo62A product image, with the 40-pin header along the top edge and USB/Ethernet on the right. Numbers run clockwise from J6 at the top. They are location markers, not electrical pin numbers. The image retains its original perspective; it is not an orthographic drawing or a dimensional reference.

[![Mo62A standard component-side image with large aligned location markers 01 to 14 running clockwise from the 40-pin header; electrical pin numbering is shown separately in the J6 section](images/mo62a-manual-186e8b70c1973060.svg)](https://developer.inhand.com/docs/img/hardware-development/mo62a-connectors-numbered.svg)

| Marker | Connector or control | Purpose and next check |
| --- | --- | --- |
| 01 | J6 — 40-pin expansion | 3.3 V signals plus separate power/ground pins; see [J6 orientation and pin assignments](#hardware-development-hardware-interfaces--expansion-header) |
| 02 | J1 — fan | 4-pin fan connector; match the pinout and cable below |
| 03 | USB Type-A | Four USB 2.0 ports in two stacked pairs; shared upstream link and power budget |
| 04 | Ethernet | Gigabit RJ45; PoE conversion is not built into the board |
| 05 | J5 — transformer taps | Requires a matching external PoE PD/converter; not a regulated 5 V output |
| 06 | JP1 — CSI camera | 22-pin, 0.5 mm FPC; verify cable pinout and contact orientation |
| 07 | 3.5 mm audio | On-board analogue audio connection |
| 08 | J4 — debug UART | 3.3 V TTL console, not RS-232; 115200 8N1 |
| 09 | micro HDMI | Display output; use a matching cable |
| 10 | J2 — RTC battery | 2-pin backup-battery connector; verify battery type and polarity |
| 11 | USB-C — power input | 5 V supply; see [Power & thermal](#hardware-development-power-and-thermal) |
| 12 | Status indicator | Linux exposes red/green LED devices; see [Controls and board identification](#hardware-development-hardware-interfaces--controls-and-board-identification) |
| 13 | S1 — power button | PMIC power-button input; behaviour depends on the configured software |
| 14 | CON1 — antenna | Shared Wi-Fi/BLE antenna connection |

Open the image to enlarge it. Check the connector shape, silkscreen and pin-1 mark on your own board before connecting anything. J5 is a transformer-tap header, not a 5 V supply; see [Other connectors](#hardware-development-hardware-interfaces--other-connectors).

##### Other connectors {#hardware-development-hardware-interfaces--other-connectors}

| Interface | Board connection | Integration note |
| --- | --- | --- |
| Power | USB Type-C, 5 V | See [Power & thermal](#hardware-development-power-and-thermal) |
| Ethernet | Gigabit RJ45, DP83867 PHY | Transformer centre taps are brought out on J5 for an external PoE PD/converter |
| PoE header J5 | 2 × 2, 2.54 mm, next to the RJ45 | Transformer taps: 1 `TR1_TAP`, 2 `TR0_TAP`, 3 `TR3_TAP`, 4 `TR2_TAP` (schematic sheet 18). These are not GPIO or a regulated 5 V output |
| USB | Four USB 2.0 Type-A ports through a hub | Share the upstream link and power budget |
| Display | micro HDMI through SiI9022A | Use the tested [display setup](#mo-os-display-and-audio) |
| Audio | 3.5 mm jack with TLV320AIC3106 | Distinct from an optional header audio HAT |
| Antenna | CON1, U.FL-style RF connector | Shared Wi-Fi/BLE antenna; follow the [connection guide](#mo-os-network--shared-wi-fi-and-ble-antenna) |

!!! warning "J5 is not a 5 V power header"
    J5 requires a matching external PoE powered-device (PD) and power-conversion board. Its regulated 5 V output and ground connect to the corresponding J6 power and ground pins; never wire J5 directly to the 5 V rail or GPIO. Confirm the add-on's pinout, polarity, PoE class, output rating, protection and mechanical clearance. Four pins alone do not establish compatibility, and USB-C and HAT power must not be connected as competing supplies.

InHand reports a successful PoE HAT power-up, but this review did not reproduce it or record a specific HAT model, IEEE PoE class or delivered power. This is not a qualification of arbitrary PoE HATs; obtain the approved accessory details before integration.

<a id="hardware-development-hardware-interfaces--camera-fan-and-debug-uart"></a>

#### Camera and display {#hardware-development-hardware-interfaces--camera-and-display}

The CSI camera connector JP1 is a 22-pin, 0.5 mm FPC connector. MIPI CSI-2 support alone does not establish FPC pinout or cable compatibility; verify the wiring and contact orientation. The tested sensor is IMX219. Disconnect power before handling the ribbon and use the [camera connection guide and JPEG capture test](#application-development-camera-and-video).

Display uses micro HDMI. See [Display & audio](#mo-os-display-and-audio) for software configuration.

<a id="hardware-development-hardware-interfaces--40-pin-header-j6"></a>

#### Expansion header {#hardware-development-hardware-interfaces--expansion-header}

The published [schematic](#hardware-development-schematics), sheet 17, identifies the expansion header as J6 and the fan connector as J1. The older SDK README calls them J9 and J6 respectively. This page follows the schematic references; also check the `USER EXPN` marking, connector shape and pin-1 indication on your actual board. Do not select a connector by a conflicting reference alone.

##### Confirm the physical orientation {#hardware-development-hardware-interfaces--confirm-the-physical-orientation}

Orient the component side as in the [connector map](#hardware-development-hardware-interfaces--connector-map), with J6 along the top edge and USB/Ethernet on the right. This separate diagram shows physical pin numbers, not the map's location markers:

[![J6 physical numbering viewed from the component side: outer row 2 to 40, inner row 1 to 39; pins 1 and 2 are the leftmost column, pins 39 and 40 the rightmost](images/mo62a-manual-1cac651cbf7530d0.svg)](https://developer.inhand.com/docs/img/hardware-development/mo62a-j6-orientation.svg)

| Position in this view | Physical numbering | How to read it |
| --- | --- | --- |
| Upper row, toward the outside edge | 2, 4, 6, …, 40 | Left to right |
| Lower row, toward the board centre | 1, 3, 5, …, 39 | Left to right |
| Leftmost column | 2 above 1 | Pin 1 is below pin 2 |
| Rightmost column | 40 above 39 | Pin 39 is below pin 40 |

These directions apply to the component side only. Turning the board over reverses the apparent left/right orientation. Disconnect power and confirm the actual pin-1 marking before attaching jumpers or a HAT.

##### Signal reference {#hardware-development-hardware-interfaces--signal-reference}

Use physical pin numbers when wiring and SoC controller names when programming. A BCM-style HAT label such as `GPIO17` is not Linux GPIO line 17 on Mo62A. The table applies to the tested `microSD-default` configuration: pins 27/28 remain reserved for camera I²C, and power/ground pins are not GPIO. A peripheral overlay takes ownership of its associated signal pins.

For a compact standalone lookup, [open the logical pin map](https://developer.inhand.com/docs/img/hardware-development/mo62a-40pin-reference.svg). It shows the same pin assignments, not the physical viewing direction. A printable [40-pin pinout PDF](https://developer.inhand.com/docs/downloads/hardware/mo62a/Mo62A_pinout_V1.1-20261028.pdf) combines this table with the orientation diagram.

| Physical pin | Power or SoC signal | GPIO chip / offset | Alternate function |
| --- | --- | --- | --- |
| 1 | 3.3 V | — | Power |
| 2 | 5 V | — | Power |
| 3 | `MCU_GPIO0_20` | `gpiochip0` / 20 | WKUP_I2C0 SDA |
| 4 | 5 V | — | Power |
| 5 | `MCU_GPIO0_19` | `gpiochip0` / 19 | WKUP_I2C0 SCL |
| 6 | GND | — | Ground |
| 7 | `GPIO0_39` | `gpiochip1` / 39 | GPIO |
| 8 | `GPIO1_25` | `gpiochip2` / 25 | UART5 TX |
| 9 | GND | — | Ground |
| 10 | `GPIO1_24` | `gpiochip2` / 24 | UART5 RX |
| 11 | `GPIO1_23` | `gpiochip2` / 23 | GPIO |
| 12 | `GPIO1_0` | `gpiochip2` / 0 | MCASP2 ACLKX |
| 13 | `GPIO0_42` | `gpiochip1` / 42 | GPIO |
| 14 | GND | — | Ground |
| 15 | `GPIO1_22` | `gpiochip2` / 22 | GPIO |
| 16 | `GPIO0_38` | `gpiochip1` / 38 | GPIO |
| 17 | 3.3 V | — | Power |
| 18 | `GPIO0_40` | `gpiochip1` / 40 | GPIO |
| 19 | `GPIO1_18` | `gpiochip2` / 18 | SPI0 MOSI |
| 20 | GND | — | Ground |
| 21 | `GPIO1_19` | `gpiochip2` / 19 | SPI0 MISO |
| 22 | `GPIO0_14` | `gpiochip1` / 14 | GPIO |
| 23 | `GPIO1_17` | `gpiochip2` / 17 | SPI0 CLK |
| 24 | `GPIO1_15` | `gpiochip2` / 15 | SPI0 CS0 |
| 25 | GND | — | Ground |
| 26 | `GPIO1_16` | `gpiochip2` / 16 | SPI0 CS1 |
| 27 | I2C2 SDA | Reserved | Camera bus |
| 28 | I2C2 SCL | Reserved | Camera bus |
| 29 | `GPIO0_36` | `gpiochip1` / 36 | GPIO |
| 30 | GND | — | Ground |
| 31 | `GPIO0_33` | `gpiochip1` / 33 | GPIO |
| 32 | `GPIO1_14` | `gpiochip2` / 14 | EHRPWM0 B |
| 33 | `GPIO1_13` | `gpiochip2` / 13 | EHRPWM0 A |
| 34 | GND | — | Ground |
| 35 | `GPIO0_91` | `gpiochip1` / 91 | MCASP2 AFSX |
| 36 | `GPIO1_9` | `gpiochip2` / 9 | EHRPWM1 A; controller shared with fan |
| 37 | `GPIO0_41` | `gpiochip1` / 41 | GPIO |
| 38 | `GPIO1_5` | `gpiochip2` / 5 | MCASP2 AXR0 |
| 39 | GND | — | Ground |
| 40 | `GPIO1_2` | `gpiochip2` / 2 | MCASP2 AXR1 |

##### Linux names and observed state {#hardware-development-hardware-interfaces--linux-names-and-observed-state}

On the tested image, `gpiochip0` is `4201000.gpio` (MCU GPIO0), `gpiochip1` is `600000.gpio` (main GPIO0), and `gpiochip2` is `601000.gpio` (main GPIO1). Confirm the names on another image instead of assuming chip indices are stable.

```bash
bootcfg show
sudo gpiodetect
sudo gpioinfo -c gpiochip2
```

[![Live Mo62A inspection showing the default boot entry, GPIO controller names, three RTC devices and ttyS2 console configuration](images/mo62a-manual-59e1fdbaf898c8ca.png)](https://developer.inhand.com/docs/img/hardware-development/mo62a-interfaces.png)

For driven GPIO, edge monitoring and cleanup, use the tested [GPIO & peripherals](#application-development-gpio-and-peripherals) procedures. In libgpiod v2, `gpioset --hold-period=2s` specifies a minimum hold period; it does not by itself mean that the process exits after two seconds. A GPIO output is held while the request remains open.

#### Fan, debug UART and RTC {#hardware-development-hardware-interfaces--fan-debug-uart-and-rtc}

The small fan, debug and battery connectors are separate interfaces, not interchangeable power sockets:

| Connector | Schematic pin assignment | Before connecting |
| --- | --- | --- |
| J1 fan, SH1.0-4p | 1: 5 V; 2: PWM; 3: GND; 4: tachometer | Use a matching fan and cable; do not rely on wire colours |
| J4 debug, SH1.0-3p | 1: board RX; 2: GND; 3: board TX | 3.3 V TTL USB-UART; 115200 baud, 8N1 |
| J2 RTC battery, SH1.0-2p | 1: GND; 2: VBAT | Verify approved battery type and plug polarity |

The debug UART is `ttyS2`, not the header's UART5 `/dev/ttyS3`. Cross adapter TX to board RX and adapter RX to board TX, and connect ground. Do not connect an RS-232 voltage interface or use the adapter's power wire to power the board. See [First boot](#getting-started-first-boot--serial-console).

J2 is a battery connector, not a CR1220 coin-cell holder. The schematic labels the external RTC as PCF85263ATL; Linux reports the compatible driver name `pcf85363`. Driver naming alone does not establish a board revision. Battery retention was not tested in this review.

#### Controls and board identification {#hardware-development-hardware-interfaces--controls-and-board-identification}

- **S1:** the SDK documents a power-button connection to the PMIC's `NPWRON` input, consistent with the power-button label in Datasheet V1.5. A short-press/long-press behaviour test was not performed for this page; do not infer an unconditional reset action.
- **Indicator:** Linux exposes `/sys/class/leds/red` and `/sys/class/leds/green`. Read `brightness` and `trigger` for the software state; those values alone do not verify the observed colour or every boot/shutdown indication. See [First boot](#getting-started-first-boot) for the documented startup sequence.
- **Board identity:** the reference image shows a model/revision silkscreen below J6. Record your own marking and assembly label; the image does not identify your board revision. See [Hardware revisions](#hardware-development-hardware-revisions).

<a id="hardware-development-hardware-interfaces--select-a-peripheral-function"></a>

#### Software configuration {#hardware-development-hardware-interfaces--software-configuration}

Choose a supplied entry with `bootcfg`; changing the default reboots the board. Confirm the live device-tree status after reboot. Do not enable the audio overlay with the GPIO/PWM loopback jumpers still attached.

| Function | Physical pins | Boot entry | Verification boundary |
| --- | --- | --- | --- |
| GPIO | Unreserved signal pins | `microSD-default` | Three pairs tested in both directions |
| UART5 | 8 TX, 10 RX | `microSD-uart5` | `/dev/ttyS3`; 115200 8N1 loopback passed |
| EHRPWM0 | 33 A, 32 B | `microSD-ehrpwm0` | Pin 33 measured at 50 Hz / 25%; pin 32 not measured |
| WKUP_I2C0 | 3 SDA, 5 SCL | `microSD-i2c0` | No external I²C peripheral tested in this review |
| SPI0 | 19, 21, 23, 24, 26 | `microSD-spi0` | No SPI loopback tested in this review |
| MCASP2 audio | 12, 35, 38, 40; 3/5 control | `microSD-audio` | Requires the matching WM8960 hardware and driver |

The combined `exp-periph` overlay is present in the SDK but is not a supplied `microSD-periph` boot entry in the tested image. Follow [Device tree overlays](#system-configuration-device-tree-overlays) for the supported entries, pin conflicts and recovery.

Resolve PWM controllers through `/sys/class/pwm/pwmchip*/device`: EHRPWM0 is `23000000.pwm`; the fan uses `23010000.pwm`. Do not hard-code `pwmchip0`. Header pin 36 shares the fan's EHRPWM1 controller, so it is not an independent, already-tested PWM output.

#### Downloads {#hardware-development-hardware-interfaces--downloads}

| Document | Version | Download |
| --- | --- | --- |
| Component placement | V1.1 | [PDF](https://developer.inhand.com/docs/downloads/hardware/mo62a/Mo62A_component_placement_V1.1-20260504.pdf) |
| 40-pin header pinout | V1.1 | [PDF](https://developer.inhand.com/docs/downloads/hardware/mo62a/Mo62A_pinout_V1.1-20261028.pdf) |

Verify downloads against [SHA-256 checksums](https://developer.inhand.com/docs/downloads/hardware/mo62a/SHA256SUMS.txt).

<a id="hardware-development-hardware-interfaces--sources-and-checks"></a>

#### Sources and validation scope {#hardware-development-hardware-interfaces--sources-and-validation-scope}

The physical-pin mapping was cross-checked against the [SDK README](https://github.com/inhandnet/Mo62A#7-hardware-reference), the per-pad device-tree definitions, the individual overlays and the published schematics. The diagram's logical mapping was checked for all 40 pins. Only the GPIO, UART5 and pin-33 PWM loopbacks linked above are electrical tests; the remaining entries are design references.

Inspect J6, J1, J4 and J2 in the [original sheet 17 preview](#hardware-development-schematics--connector-circuits-sheet-17), or download the full PDF from that page. The annotated product image identifies locations; it does not replace circuit pin assignments.

### Power & thermal {#hardware-development-power-and-thermal}

<a id="hardware-development-power-and-thermal--power-supply-and-measurement-boundary"></a>

#### Supply requirements {#hardware-development-power-and-thermal--supply-requirements}

These are published product ratings from page 5 of the English Mo62A Datasheet V1.5 in the [InHand Resource Center](https://www.inhand.com/en/resources-center/#/IndustrialDigitalization/AISingleBoardComputer/MO62A), not measurements from the documentation test bench.

| Item | Published value | Interpretation |
| --- | --- | --- |
| Input | USB Type-C, 5 V | Use a suitable 5 V supply and cable |
| Supply rating | 5 V / 5 A | Check the adapter's 5 V output rating, not just its total wattage |
| Maximum consumption | 25 W | Published rating, not the measured draw of the workloads below |
| Operating temperature | 0–50 °C | Product operating range; not the same quantity as an internal SoC sensor reading |

Include USB devices, camera, fan and any HAT when sizing the supply. J6 pins 2/4 are connected to the 5 V rail; they are not a separate power budget. Do not connect competing power supplies through the header and USB-C. The board has no on-board PoE PD/power converter: J5 exposes transformer taps, not regulated 5 V. PoE operation requires a matching external PD/converter and its approved 5 V/ground connection to J6; see [Hardware interfaces](#hardware-development-hardware-interfaces--other-connectors).

For an intermittent reset, first test with the recommended supply and a suitable short cable, remove nonessential peripherals after shutting down, and collect the serial boot log. Voltage-drop and power-consumption tests require external measurement equipment. The workload observations below do not replace the recommended supply or its peripheral-power budget.

#### Measured workload power and temperature {#hardware-development-power-and-thermal--measured-workload-power-and-temperature}

On October 22, 2026, one Mo62A development installation was observed from idle through dual-camera AI with additional CPU load. The highest reported workload reading was 8.07 W. Use these results as application-planning examples, not guaranteed figures for every board, image or peripheral combination.

**Measurement limits.** Power values are manually read USB-meter display values, not time-averaged power or captured electrical peaks. Temperature values come from three on-chip sensors sampled at approximately 1 Hz; they are not ambient temperatures. No exact timestamp was supplied for the meter readings, so a power value and a temperature maximum in the same row are not necessarily simultaneous. These short runs do not establish thermal equilibrium, sustained operation in an enclosure, a minimum supply rating or absolute maximum board consumption.

<a id="hardware-development-power-and-thermal--test-environment-and-electrical-boundary"></a>

##### Measurement setup {#hardware-development-power-and-thermal--measurement-setup}

The meter was in series with the USB-C supply. Readings include the board and connected peripherals powered downstream of that meter. They exclude the monitor's separate power supply; this is not bare-board, SoC-only or NPU-only power.

| Item | Recorded condition |
| --- | --- |
| System | Mo62A V1.1.0 development installation; Debian 13, Linux 6.12.35; not a pristine-image qualification |
| CPU | Four Cortex-A53 cores; performance governor; observed frequency 1.4 GHz |
| AI application | Installed C++ `app_edgeai`, ONNX Runtime 1.23.0 with TIDL EP; GStreamer 1.26.2. No package or firmware changes during testing |
| Cameras | UGREEN Camera 4K over USB; Sony IMX219 over CSI. USB active from P2; CSI active only in P5 and its separate short preflight |
| Other connections | USB keyboard, mouse and flash drive; Ethernet; 3.5 mm headphones; debug UART; Micro HDMI; RTC battery; microSD; 40-pin loopback board; powered fan. Wi-Fi remained connected |
| Back-power checks | UART connected only to TX, RX and GND; the loopback board had no independent power source |
| Peripheral activity | No flash-drive workload, network throughput stress, audio playback or GPIO drive test was added |
| Cooling | Fan running under the existing control policy; PWM was not fixed. Fan model, heatsink details, enclosure configuration and ambient temperature were not recorded |
| Meter | Screen-only USB power meter, read by the operator. Model, accuracy, sampling rate and calibration were not recorded; no meter photograph or recording accompanies these values |
| Board identification | The tested board's fitted-memory SKU and PCB marking were not recorded in this measurement session |

<a id="hardware-development-power-and-thermal--what-each-workload-tests"></a>

##### Workloads {#hardware-development-power-and-thermal--workloads}

P0–P2 kept the HDMI login screen visible. P3–P5 temporarily stopped the login-screen service and used KMS direct display for the application. All listed connections remained in place; the exact time when the CSI module was connected was not separately recorded.

| Case | Purpose | Workload | AI model |
| --- | --- | --- | --- |
| P0 | Establish an idle reference with peripherals attached | Cameras not capturing; HDMI login screen; fan and network active | None |
| P1 | Isolate a CPU-intensive workload for comparison | Four pinned workers repeatedly compute SHA-256 over a 1 MiB buffer each; login screen remains visible | None |
| P2 | Measure capture and software-decode overhead | USB MJPEG 1280 × 720 at 30 fps → software JPEG decode → discard; no live camera display | None |
| P3 | Represent a complete single-camera vision application | USB MJPEG 1280 × 720, negotiated 60 fps → decode → preprocess → inference → detection boxes/classes → KMS display | YOLOX-S-Lite 8220, 640 × 640, COCO |
| P4 | Observe competition from simultaneous CPU work | Same single-camera application as P3, plus four pinned SHA-256 workers at normal priority | Same 8220 model and artifacts |
| P5 | Observe combined camera, ISP, AI, display and CPU load | USB plus IMX219 RAW8 1920 × 1080 through TI ISP; two detection streams, KMS mosaic and four pinned workers at low priority (`nice 19`) | Two streams share one 8220 model instance and its artifacts |

P3–P5 used `ONR-OD-8220-yolox-s-lite-mmdet-coco-640x640` with a detection threshold of 0.4. Each launch reported one TIDL subgraph and 329/329 offloaded model nodes. The ONNX SHA-256 is included in the downloadable record; no model was trained or recompiled for this test.

The display canvas was 1920 × 1080. P3/P4 used one 1280 × 720 application view; P5 used two 960 × 540 views. P5's CSI configuration targeted 30 fps, but independent CSI capture FPS was not measured. USB 60 fps in P3–P5 is the device-reported negotiated interval, not the rate of completed inference frames. P2 was explicitly constrained to 30 fps and decoded at approximately 30 fps.

<a id="hardware-development-power-and-thermal--meter-readings-and-observed-temperature"></a>

##### Meter readings and temperatures {#hardware-development-power-and-thermal--meter-readings-and-temperatures}

The final column is the highest sample across all three thermal zones during each recorded run, rounded to two decimals. It is not a temperature rise above ambient, a chip temperature rating, or the temperature at the instant of the meter reading.

| Case | Voltage (V) | Current (A) | Power (W) | Highest sensor (°C) |
| --- | --- | --- | --- | --- |
| P0 | 5.097 | 0.840 | 4.28 | 55.87 |
| P1 | 5.101 | 1.060 | 5.406 | 63.11 |
| P2 | 5.1 | 1.01 | 5.16 | 56.52 |
| P3 | 5.1 | 1.37 | 6.99 | 66.24 |
| P4 | 5.10 | 1.44 | 7.344 | 68.50 |
| P5 | 5.11 | 1.58 | 8.07 | 69.72 |

Preserve the reported display precision: watts were not recalculated to replace the meter reading. P4 uses the operator's corrected reading. P5's 8.07 W is the highest of the six reported workload values, not a separately captured maximum within its run. No instantaneous-peak or average-power claim is made.

| Case | Telemetry samples | Last sample after workload start (s) | Recorded temperature range (°C) |
| --- | --- | --- | --- |
| P0 | 300 | 300.003 | 52.151–55.867 |
| P1 | 194 | 197.723 | 55.216–63.114 |
| P2 | 203 | 204.504 | 53.470–56.517 |
| P3 | 265 | 269.978 | 54.781–66.235 |
| P4 | 234 | 247.155 | 57.810–68.495 |
| P5 | 287 | 300.319 | 55.433–69.717 |

These times describe the logged observation window, not a common five-minute duration or cleanup time. P1 logging ended before normal supervisor completion; its workers were subsequently stopped and their exit verified. P3/P4 ended after the readings were obtained; P5 ran to its approximately 300-second limit. P0's meter reading was reported after its idle telemetry window. The other meter readings were reported in response to the corresponding workload request, without an exact observation time.

[![Six recorded Mo62A temperature traces, with elapsed time reset for each workload; each trace shows the hottest of three on-chip sensors at each sample, without smoothing or extrapolation](images/mo62a-manual-46f52fb951d17096.svg)](https://developer.inhand.com/docs/img/hardware-development/mo62a-power-temperature-20261022.svg)

This chart is plotted from recorded telemetry, not an instrument photograph. Each trace starts at its own workload start; the runs were sequential, with different starting temperatures and variable fan speeds. Lines end at the last recorded sample. No curve was smoothed or extrapolated, and there is no synchronized power curve.

Download the [measurement record and all temperature/CPU/fan samples (JSON)](https://developer.inhand.com/docs/downloads/hardware/mo62a-power-temperature-20261022.json). It contains the manually reported V/A/W values separately from the software telemetry, per-run sample counts, exact temperature extrema, model identity, AI summaries and the measurement limitations. Private connection details and raw terminal sessions are not included.

<a id="hardware-development-power-and-thermal--ai-load-and-useful-application-throughput"></a>

##### CPU, DSP and throughput {#hardware-development-power-and-thermal--cpu-dsp-and-throughput}

The following averages exclude the first 60 seconds of each AI workload. CPU busy is across all four cores; C7x load comes from a single TI performance collector. No independent accelerator utilization counter was available, so these values do not establish that the NPU was fully saturated.

| Case | CPU busy | C7x mean | Application throughput |
| --- | --- | --- | --- |
| P3 | 45.11% | 82.08% | Single stream: approximately 20.64 fps |
| P4 | 100% on each core | 64.48% | Single stream: approximately 15.99 fps |
| P5 | 100% on each core | 84.48% | USB: approximately 10.17 fps; CSI: approximately 10.17 fps; combined: approximately 20.34 fps |

Application throughput counts frames that completed postprocessing and were submitted to the output pipeline. It is not monitor refresh rate, glass-to-glass latency or a hardware-only inference timer. P5 uses per-stream counters because the application's global timing intervals overlap across its two inference threads. See [Performance & benchmarks](#application-development-ai-benchmarks) for the distinction from inference-call timing.

P4 drew 0.354 W more than P3 while application throughput fell by about 22.5%: filling the CPUs did not keep the accelerator equally busy. P5 drew 0.726 W more than P4 and maintained higher C7x load with both cameras active and low-priority CPU workers. P5 also changes the input mix, ISP activity and display-view sizes; this is not a controlled measurement of the effect of priority alone or of one component's power.

Both P5 processing counters continued to advance. A separate operator confirmation or recording of moving images and visible detection boxes was not supplied; these power/load results are not visual acceptance, model-accuracy or industrial-inspection qualification.

<a id="hardware-development-power-and-thermal--limits-and-safe-interpretation"></a>

##### Completion and limits {#hardware-development-power-and-thermal--completion-and-limits}

Runs were limited to approximately 300 seconds, with an 80 °C sensor cutoff and a fan-operation guard. P5 additionally checked that both streams continued processing. No run reached that temperature cutoff. The cutoff was a conservative test guard, not a new operating-temperature specification.

At the end of P5, the AI application and CPU workers exited, the login screen returned, cameras were released, and the board returned to idle without a reboot or remote-processor reset. Temporary camera formats and controls were restored; the CSI driver retained a color-space-request flag. The persistent CSI configuration was unchanged.

For a product-level maximum-power or thermal claim, also specify the final enclosure, cooling, ambient temperature, supply/cable, peripheral budget, board variant and repeatable scene; run to thermal equilibrium and measure startup/transient peaks with suitable instrumentation. The 4.28–8.07 W observations here do not cover all interface combinations or replace the published supply requirements.

#### Low-power states {#hardware-development-power-and-thermal--low-power-states}

On December 10, 2026, the supply power of one Mo62A was read idle and in suspend-to-idle on V1.1.3 release candidate images, with the MCU R5F running the MCU console firmware, the V1.1.3 default. According to the operator the connections were the same as for the workload measurements above; the kernel did not detect the CSI camera during these readings. Each sleep was started with `rtcwake` and ended by the external RTC alarm, and the meter was read while the board slept. The values are meter display readings; power is calculated as voltage × current.

| State | Voltage (V) | Current (A) | Power (W, V × I) |
| --- | --- | --- | --- |
| Idle, no workload | 5.1 | 0.7 | about 3.6 |
| Suspend-to-idle (`rtcwake -m freeze`) | 5.115 | 0.349 | 1.785 |

The idle value is one reading; suspend-to-idle was read three times, with identical results. From V1.1.3, `rtcwake -m mem` selects suspend-to-idle as well.

- The idle reading has two significant figures (current read to 0.1 A). It is lower than P0 above (4.28 W on V1.1.0 with the performance governor); the two were taken with different images and settings and are not a like-for-like comparison.
- Deep Sleep was also read on those release candidates: 5.126 V, 0.055 A, 0.282 W. Released images do not offer Deep Sleep, because the camera and AI pipelines stop working after it; see [Why not Deep Sleep](#system-configuration-sleep-and-wake--why-not-deep-sleep).
- Power while entering or leaving sleep, and the average over a complete sleep and wake cycle, were not measured.

How to put the board to sleep and what changes after wake-up: [Sleep, wake-up & watchdog](#system-configuration-sleep-and-wake).

#### Cooling and the fan connector {#hardware-development-power-and-thermal--cooling-and-the-fan-connector}

Use cooling appropriate to the workload and enclosure. Keep airflow unobstructed and check operation with the final workload, rather than assuming one temperature sample proves sustained thermal performance.

The schematics identify the 5 V PWM fan connector as J1, SH1.0-4p: pin 1 is 5 V, pin 2 PWM, pin 3 GND and pin 4 tachometer. The older README calls this connector J6; check the actual connector and cable against the schematic.

Locate J1 in the [connector map](#hardware-development-hardware-interfaces--connector-map) and consult the [original fan circuit on sheet 17](#hardware-development-schematics--connector-circuits-sheet-17) before choosing a cable.

Do not write raw PWM sysfs values to experiment with cooling. The fan uses EHRPWM1 at `23010000.pwm`; header pin 36 also has an EHRPWM1 alternate function. Controller indices can change when another overlay is enabled. The [header PWM test](#application-development-gpio-and-peripherals) uses EHRPWM0 at `23000000.pwm`, not the fan controller.

#### Read temperature and fan state {#hardware-development-power-and-thermal--read-temperature-and-fan-state}

The following commands only read existing attributes. Discover names each time rather than assuming `hwmon3` or `pwmchip0` is stable:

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

[![Live read-only Mo62A inspection: three sensors at about 52 to 53 degrees C, pwmfan at 9990 RPM with raw PWM 109, fan controller at 23010000.pwm and active desktop](images/mo62a-manual-cbc3f032da7fdd97.png)](https://developer.inhand.com/docs/img/hardware-development/mo62a-thermal.png)

In this capture, the three thermal readings were 51709, 52371 and 53250 millidegrees Celsius; `fan1_input` was 9990 RPM and `pwm1` was 109. This earlier read-only capture is separate from P0–P5. These are one-time observations, not a thermal qualification, a fan calibration, or a power reading. `pwm1` is a raw control value, not RPM or degrees Celsius.

For reproducible evaluation, record image version, ambient temperature, enclosure, heatsink/fan, workload, duration, CPU frequency and all thermal zones. The [AI benchmark page](#application-development-ai-benchmarks) records temperatures at its run boundaries but does not claim long-duration thermal stability.

### Mechanical {#hardware-development-mechanical}

Use the 2D drawings for dimensions and the STEP assembly for component and connector clearance. Match each file to your PCB and assembly revision before designing an enclosure.

<a id="hardware-development-mechanical--download-the-assembly-step-model"></a>

#### Downloads {#hardware-development-mechanical--downloads}

| Document | Version | Download |
| --- | --- | --- |
| Mechanical drawing (2D) | V1.0 | [PDF](https://developer.inhand.com/docs/downloads/hardware/mo62a/Mo62A_mechanical_drawing_V1.0-20260409.pdf) |
| Mechanical drawing (DXF) | V1.1 | [DXF (ZIP)](https://developer.inhand.com/docs/downloads/hardware/mo62a/Mo62A_2d_dxf_V1.1-20260504.zip) |
| 3D model (STEP) | V1.1 | [STEP (ZIP)](https://developer.inhand.com/docs/downloads/hardware/mo62a/Mo62A_3d_model_V1.1-20261030.stp.zip) |
| Component placement | V1.1 | [PDF](https://developer.inhand.com/docs/downloads/hardware/mo62a/Mo62A_component_placement_V1.1-20260504.pdf) |
| Datasheet | V1.5 | [PDF](https://developer.inhand.com/docs/downloads/hardware/mo62a/Mo62A_datasheet_V1.5-20261026.pdf) |

Verify downloads against [SHA-256 checksums](https://developer.inhand.com/docs/downloads/hardware/mo62a/SHA256SUMS.txt).

The DXF ZIP contains top and bottom PCB layouts in millimetres (DXF R12): outline, pads, silkscreen, reference designators and drill holes. The STEP ZIP is 24.1 MiB and extracts to the 158.1 MiB `Mo_62A_P_MB_V11.stp`.

<a id="hardware-development-mechanical--published-dimensions"></a>

#### Dimensions and mounting {#hardware-development-mechanical--dimensions-and-mounting}

The English [Mo62A Datasheet V1.5](https://developer.inhand.com/docs/downloads/hardware/mo62a/Mo62A_datasheet_V1.5-20261026.pdf), gives the nominal dimensions on page 3 and mass on page 5. The values below are source references, not measurements taken from the STEP model or a physical sample.

!!! warning "Reference only, not a production drawing"
    The source explicitly states that all dimensions are approximate, for reference only, and must not be used for manufacturing. Dimensions can change without notice. This page does not replace a revision-controlled mechanical drawing with tolerances.

| Item | Value | Source / use |
| --- | --- | --- |
| Board outline | 85 × 56 mm | Initial space planning only |
| Mass | 47 g | Product specification; accessories are separate |
| Mounting-hole centres | 58 × 49 mm in the supplied 2D mechanical drawing | Confirm against the actual revision and a toleranced drawing |
| Hole diameter | 2.5 mm in the supplied 2D mechanical drawing | Do not infer an approved screw size or tightening torque |
| Connector positions and selected dimensions | Reference front, side and interface views on page 3 | Not a complete height or keep-out specification; confirm against the revision-matched mechanical package |

#### Assembly model and previews {#hardware-development-mechanical--assembly-model-and-previews}

The V1.1 assembly model was supplied on October 30, 2026 as `Mo_62A_P_MB_V11.stp`. Its STEP header records a Creo export timestamp of October 30, 2026 and retains the internal identifier `0_MO_62A_MB_PCBA_V1_ASM`. The published version follows the supplied V1.1 model, not that internal name. The STEP file is packaged without modifying its contents.

!!! warning "Confirm the assembly revision before designing around it"
    The downloadable model is a nominal assembly reference, not a toleranced manufacturing drawing. It does not establish an approved enclosure fit, fastening specification, keep-out volume or production release. Confirm the board revision and fitted components with InHand, and check a physical sample before enclosure tooling. A model's `V1` identifier must not be assumed to mean the same revision as a schematic filename.

    The supplied V1.1 file imported successfully in OpenCascade and passed its whole-model topology validity check. The download retains the supplied geometry without automatic repair. Check the import in your own CAD application before editing or Boolean operations; this software check does not validate physical clearances or enclosure fit.

<a id="hardware-development-mechanical--1-download-and-check-the-files"></a>

##### Verify and open the model {#hardware-development-mechanical--verify-and-open-the-model}

Save the ZIP and `SHA256SUMS.txt` in a new directory, then run on a Linux workstation:

```bash
unzip Mo62A_3d_model_V1.1-20261030.stp.zip
sha256sum -c SHA256SUMS.txt --ignore-missing
```

Both the ZIP and the extracted STEP file must report `OK`. On Windows, use `Get-FileHash -Algorithm SHA256` and compare each result with the downloaded checksum file. Keep the checksum with your enclosure project so the exact reference is identifiable.

<a id="hardware-development-mechanical--2-import-and-inspect-the-assembly"></a>

##### CAD previews {#hardware-development-mechanical--cad-previews}

Open the extracted `.stp` file in a STEP-capable CAD application and check that the unit is millimetres. The file was successfully imported with OpenCascade for the views below. These are projections of the supplied geometry, not photographs or drawings reconstructed from a product image.

[![Isometric projection rendered directly from the supplied Mo62A assembly STEP model, showing the board, headers and connector bodies](images/mo62a-manual-c742c7454a50b3c8.png)](https://developer.inhand.com/docs/img/hardware-development/mo62a-step-isometric.png)

[![Top projection of the same Mo62A assembly STEP model for nominal component-placement reference, without manufacturing tolerances](images/mo62a-manual-b1dc43f298c37254.png)](https://developer.inhand.com/docs/img/hardware-development/mo62a-step-top.png)

In the file's coordinate system, the full assembly has an axis-aligned bounding box of approximately **89.28 × 58.00 × 21.66 mm** (X × Y × Z). This includes the modelled component and connector protrusions: it is not the 85 × 56 mm PCB outline, a recommended enclosure's internal dimensions, or a measured physical-board result. Add space for mating plugs, cable bends, mounting tolerances and the accessories fitted to your product.

#### Enclosure and cable clearance {#hardware-development-mechanical--enclosure-and-cable-clearance}

Use the [interface map](#hardware-development-hardware-interfaces--connector-map) to identify connectors and the STEP views above for nominal component placement. A similar board footprint does not guarantee that a case made for another 85 × 56 mm board fits. Check all of the following on the board revision and accessories you will actually ship:

- micro HDMI, stacked USB and Ethernet plug bodies, cable bends and strain relief.
- USB-C power plug, microSD insertion/removal and access to controls.
- Camera FPC entry, latch access, bend space and correct contact orientation.
- Header/HAT height, underside clearance and safe separation from conductive parts.
- Heatsink, fan, airflow path, antenna and RF-cable clearance.
- Mounting points, insulating spacers and mechanical load from external cables.

See [Hardware interfaces](#hardware-development-hardware-interfaces) for connector identification and [Power & thermal](#hardware-development-power-and-thermal) for cooling considerations.

<a id="hardware-development-mechanical--production-drawings-and-validation-limits"></a>

#### Integration limits {#hardware-development-mechanical--integration-limits}

The supplied STEP, 2D PDF and DXF downloads are available above. A toleranced production drawing has not been verified. No case-fit or mounting-load test was performed for this page. The model does not remove the source datasheet's reference-only restriction on its dimension drawing.

Before enclosure tooling, request the mechanical package for the exact PCB/assembly revision, including connector envelopes, keep-outs, mounting tolerances and approved fasteners. Include the board's silkscreen and ordered SKU; a schematic filename alone is not sufficient revision identification. See [Hardware revisions](#hardware-development-hardware-revisions).

#### Related resources {#hardware-development-mechanical--related-resources}

- [Hardware interfaces](#hardware-development-hardware-interfaces): connector and cable identification.
- [Power & thermal](#hardware-development-power-and-thermal): supply and cooling requirements.
- [Hardware revisions](#hardware-development-hardware-revisions): PCB, assembly and file identifiers.
- [Resource download](#resource-download): all hardware files and checksums.

### Schematics {#hardware-development-schematics}

Use this page to understand how the hardware modules connect and where to find their circuits. The descriptions refer to the V1.1 schematic below, not a complete as-built BOM or a list of tested functions. For physical wiring, use [Hardware interfaces](#hardware-development-hardware-interfaces); for measured behaviour, follow the linked application guides.

<a id="hardware-development-schematics--download-the-published-files"></a>

#### Downloads {#hardware-development-schematics--downloads}

| Document | Version | Download |
| --- | --- | --- |
| Schematics | V1.1 | [PDF](https://developer.inhand.com/docs/downloads/hardware/mo62a/Mo62A_schematic_V1.1-20260504.pdf) |
| Component placement | V1.1 | [PDF](https://developer.inhand.com/docs/downloads/hardware/mo62a/Mo62A_component_placement_V1.1-20260504.pdf) |

Verify downloads against [SHA-256 checksums](https://developer.inhand.com/docs/downloads/hardware/mo62a/SHA256SUMS.txt).

<a id="hardware-development-schematics--find-a-module-in-the-schematic"></a>

#### Sheet index {#hardware-development-schematics--sheet-index}

The sheet numbers below are the numbers printed in the schematic title blocks. In the V1.1 PDF, viewer pages 7 and 8 contain sheets 8 and 7 respectively. Use the sheet title as well as the PDF page counter when locating a circuit.

| Module | Schematic sheets | What to follow |
| --- | --- | --- |
| Power input and sequencing | 2, 4–7 | USB-C input, switched rails, PMIC outputs and SoC supplies |
| Processor, clocks, reset and boot | 9–14 | Multiplexed SoC pads, reset chain, boot straps and clock connections |
| LPDDR4 and microSD | 8, 14–15 | DDR data/power, MMC1 data bus, card detect and card power switching |
| I²C control and EEPROM | 3, 13, 17 | Control buses, addresses, pull-ups and write protection |
| Wi-Fi and Bluetooth | 14, 16 | SDIO, UART, module enables and antenna |
| Ethernet and PoE taps | 9, 18 | RGMII, PHY control, RJ45 magnetics and J5 |
| USB | 4, 19 | USB0 to Type-C, USB1 to hub, four downstream ports and VBUS switching |
| CSI camera | 20 | Four data-lane pairs, clock pair, I²C and camera control |
| Display and analogue audio | 9–10, 21–22 | Parallel display bus, HDMI bridge, McASP paths and audio codec |
| Expansion, cooling, RTC and debug | 17 | J6, fan PWM/tach, battery backup and console buffer |

#### Circuit reference {#hardware-development-schematics--circuit-reference}

##### Preview and connector references {#hardware-development-schematics--preview-and-connector-references}

The following English reference is redrawn from sheet 1 of the V1.1 PDF. It translates the Chinese labels and retains the source connections; it is not an unmodified schematic or an as-built component list:

[![English reference diagram redrawn from the V1.1-named Mo62A schematic sheet 1; use the original PDF for circuit design](images/mo62a-manual-09306d0d6a50f450.svg)](https://developer.inhand.com/docs/img/hardware-development/mo62a-block-v11-en.svg)

The source diagram's `RJ45+PoE` label refers to the PoE header J5 on sheet 18, which connects the RJ45 transformer taps to an external PoE PD/converter; the board itself has no PoE power circuit.

Source sheets can disagree: for example, the block diagram names EEPROM `M24M02E`, while sheet 17 of the V1.1 file labels it `BL24C02F`. This page preserves that discrepancy rather than choosing an unverified fitted part; obtain the revision-matched BOM for component selection.

###### Connector circuits (sheet 17) {#hardware-development-schematics--connector-circuits-sheet-17}

Sheet 17 provides the expansion, fan, debug and RTC circuits:

[![Unmodified sheet 17 of the V1.1 PDF, with J6 expansion, J1 fan, J4 debug and J2 battery references](images/mo62a-manual-54e448a603d87467.png)](https://developer.inhand.com/docs/img/hardware-development/mo62a-connectors-v11.png)

Use the original PDF for detailed inspection; the previews are not editable design sources. See [Hardware interfaces](#hardware-development-hardware-interfaces) for the pin mapping and the older README's conflicting connector references.

##### Power input and sequencing {#hardware-development-schematics--power-input-and-sequencing}

The USB-C 5 V input feeds the board's power-distribution circuits. Sheet 2 gives the high-level rail map; sheets 4–7 contain the input, regulator/load-switch, TPS6593 PMIC and SoC power circuits. The design separates the system 3.3 V rail from switched expansion supplies, while the PMIC supplies the core, DDR and I/O domains.

For an integration change, trace a load back through its switch/regulator to the input instead of treating every connector as an independent supply. The current annotations in the power block diagram are design references, not measured board consumption or a replacement for the published 5 V / 5 A input rating. External-load limits also depend on the fitted protection, supply and cable; this guide does not qualify a new power path.

S1 connects to the PMIC power-button/enable input. The PMIC and SoC reset nets are distinct from the software interpretation of a button press. Consult [Power & thermal](#hardware-development-power-and-thermal) for ratings and read-only sensors, and [controls](#hardware-development-hardware-interfaces--controls-and-board-identification) for the unverified button/indicator behaviour.

##### Processor, clocks, reset and boot {#hardware-development-schematics--processor-clocks-reset-and-boot}

The AM62A processor contains the Linux application cores, MCU and Device Manager R5F cores, and the C7x DSP with its Matrix Multiply Accelerator (MMA). These are internal SoC blocks, not separate board connectors. Sheets 9–14 show the external pad groups and their routing. A pad's schematic name may describe one alternate function; the active device tree determines which function Linux uses.

Sheet 11 records the resistor-selected boot configuration. Sheets 12–13 include clock/reset-related connections, and sheet 14 collects the MMC interfaces. Follow cross-sheet net labels such as `RESETSTATz` and the peripheral-specific reset nets to distinguish a shared reset source from a device reset controlled by GPIO. Do not bridge test points or change strap resistors to select a software feature.

The documented board boots from microSD. A silicon boot-mode list or an unconnected MMC0 pad group does not prove that another boot device is fitted or qualified. Use [Storage & boot](#system-configuration-storage-and-boot) for the supported image workflow and [Real-time cores](#real-time-cores-overview) for processor ownership.

##### LPDDR4 and microSD {#hardware-development-schematics--lpddr4-and-microsd}

Sheet 8 contains the 32-bit LPDDR4 interface, address/control signals and decoupling. The exact memory device and boot-loader DDR configuration must match the purchased assembly. The 2 GB and 4 GB product options do not establish which part is fitted to an individual board, and no default capacity is implied here.

Sheets 14–15 route MMC1 to the microSD connector, including card detect, signal protection and controlled card/I/O power. MMC2 is used by the wireless module; it is not another removable-storage slot. The older schematic's optional eMMC block must not be treated as proof of an installed eMMC device.

Keep memory capacity, boot-loader training data and hardware revision as separate identifiers. `free -h` reports memory available to Linux after reservations, not the DRAM part number or PCB revision. See [Hardware revisions](#hardware-development-hardware-revisions) before choosing revision-dependent files.

##### I²C control and EEPROM {#hardware-development-schematics--ic-control-and-eeprom}

The V1.1 I²C tree on sheet 3 and the detailed circuits identify the following routes. These are SoC bus names, not guaranteed Linux `/dev/i2c-N` numbers or evidence that every device has been probed:

| SoC bus | Connection in the V1.1 drawings | Integration note |
| --- | --- | --- |
| `SoC_I2C0` | TPS6593 PMIC; PCF85263 RTC; BL24C02 EEPROM | PMIC configuration and EEPROM writes are not general-purpose discovery operations |
| `SoC_I2C1` | TLV320AIC3106 audio codec; SiI9022A HDMI bridge | Shared control bus for on-board devices |
| `SoC_I2C2` | CSI camera; J6 pins 27/28 | Reserved camera bus in the documented pin configuration |
| `WKUP_I2C0` | J6 pins 3/5 | Requires the appropriate peripheral overlay; use 3.3 V-compatible hardware |

Sheet 17 labels the EEPROM `BL24C02F` at 7-bit address `0x50`, with a write-protect connection. Sheet 1 instead names `M24M02E`, and the older SDK README places the EEPROM on `SoC_I2C1`, unlike the V1.1 sheets 3/17. Do not use those older descriptions as an automatic bus-selection or fitted-part rule. Obtain the revision-matched schematic/BOM and check the active device tree before adding a driver; this guide does not establish an EEPROM data format or a PCB-revision value stored there.

##### Wi-Fi and Bluetooth {#hardware-development-schematics--wi-fi-and-bluetooth}

Sheet 16 shows the `FG6221ASRC-0L` wireless module. Its Wi-Fi data path is the MMC2/SDIO connection from sheet 14; Bluetooth uses UART6 with flow-control signals. Separate enable/interrupt nets and the module supplies are part of the design, so an antenna connection alone is not sufficient software bring-up.

CON1 provides the shared Wi-Fi/BLE antenna connection. Antenna type, placement and RF clearance matter when adding an enclosure. See [Network](#mo-os-network--shared-wi-fi-and-ble-antenna) for the documented setup; a module part number is not evidence of final-product radio approval. Certification and regulatory information is published under [Compliance](#compliance) when it becomes available.

##### Ethernet and PoE taps {#hardware-development-schematics--ethernet-and-poe-taps}

The SoC's RGMII1 interface on sheet 9 connects to the DP83867 PHY on sheet 18. The same sheet includes the management/control, reset and clock connections, the RJ45 magnetics and the Ethernet transformer taps brought to J5.

J5 is not connected as a regulated 5 V output or as GPIO. Power over Ethernet requires an external matching powered-device circuit and DC/DC conversion, with its approved output connected to the board's power rails. The `RJ45+PoE` block label does not identify a supported IEEE class, HAT model or delivered power. See the [J5 integration precautions](#hardware-development-hardware-interfaces--other-connectors) before selecting an add-on.

##### USB hub and Type-C connection {#hardware-development-schematics--usb-hub-and-type-c-connection}

Sheet 19 routes SoC USB1 to the USB2514 hub, which supplies the four USB 2.0 Type-A data ports. They share one upstream USB 2.0 link; they are not four independent host-controller links. The downstream VBUS switch and overcurrent connections are also shown there, so device power and data bandwidth must be budgeted separately.

USB0 is routed to the Type-C connector through sheets 19 and 4. That circuit connection alone does not establish a tested device/gadget or recovery workflow, nor USB Power Delivery voltage negotiation. The documented input is 5 V; do not infer a supported higher input voltage from the Type-C connector shape.

##### CSI camera path {#hardware-development-schematics--csi-camera-path}

Sheet 20 routes CSI0 to the 22-pin, 0.5 mm JP1 FPC connector: four differential data-lane pairs, a differential clock pair, the I²C control path and camera-control/power connections. A four-lane receiver does not mean every sensor uses four lanes or that every 22-pin ribbon has the same wiring.

Sensor compatibility also depends on the driver, device tree, supported modes and ISP configuration. The validated guide uses IMX219; see [Camera & video](#application-development-camera-and-video). Check the FPC pinout and contact orientation before applying power rather than selecting a cable only by pitch and pin count.

##### Display and analogue audio {#hardware-development-schematics--display-and-analogue-audio}

Sheet 22 connects the SoC parallel display output to the SiI9022A RGB-to-HDMI transmitter and then micro HDMI. Its control/reset path and McASP0 audio connection are separate from the pixel-data bus. The schematic describes the path; supported display modes depend on the driver and connected display.

Sheet 21 uses the TLV320AIC3106 codec for the board's analogue audio jack. It has an McASP1 digital-audio connection and `SoC_I2C1` control. This is distinct from HDMI audio on McASP0 and an optional header audio HAT on McASP2. Use [Display & audio](#mo-os-display-and-audio) to select the correct Linux output instead of assuming all three paths are one sound device.

##### Expansion, cooling, RTC and debug {#hardware-development-schematics--expansion-cooling-rtc-and-debug}

The [sheet 17 preview](#hardware-development-schematics--connector-circuits-sheet-17) collects several otherwise independent circuits:

| Circuit | Signal path | What it means for integration |
| --- | --- | --- |
| J6 expansion | Multiplexed SoC GPIO/peripheral pads plus power and ground | Use physical pin numbers; confirm the overlay and conflicts in [Hardware interfaces](#hardware-development-hardware-interfaces--expansion-header) |
| J1 fan | EHRPWM1 control through the fan interface; tachometer return to a timer input | Not the EHRPWM0 output tested on J6 pin 33; J6 pin 36 shares the EHRPWM1 controller |
| RTC and J2 battery | PCF85263 RTC, crystal and backup supply | Battery polarity/type and retention need their own verification; Linux may report the compatible `pcf85363` driver name |
| J4 debug | Buffered SoC UART0 to 3.3 V console RX/TX and ground | Not RS-232 and not a claim of galvanic isolation; the documented console is `ttyS2`, separate from header UART5 |

The older README disagrees on some connector names and fan signal assignments. Follow the reviewed sheet 17 references, the pin table and live device-tree mapping together, and validate any change on the exact board revision. Do not infer a completed electrical test merely because a net is drawn.

<a id="hardware-development-schematics--repository-and-download-checks"></a>

#### Verify downloads {#hardware-development-schematics--verify-downloads}

The mo-docs repository stores hardware downloads under `hardware/products/mo62a/files/` with Git LFS. Install Git LFS before cloning, or run `git lfs pull` afterwards, then check the files:

```bash
cd hardware/products/mo62a/files
sha256sum -c SHA256SUMS.txt --ignore-missing
```

A short text file beginning with `version https://git-lfs.github.com/spec/v1` is an LFS pointer, not a PDF; run `git lfs pull` or use the website downloads.

<a id="hardware-development-schematics--revision-caveat"></a>

#### Source and revision notes {#hardware-development-schematics--source-and-revision-notes}

The first-sheet title block of this file says `V1.1` dated October 27, 2026, while the filename date is May 4, 2026. Compare the title block with the marking on your board, and see [Hardware revisions](#hardware-development-hardware-revisions) for what can and cannot be identified.

### Hardware revisions {#hardware-development-hardware-revisions}

<a id="hardware-development-hardware-revisions--identify-the-board-not-just-the-software"></a>

#### Board identification {#hardware-development-hardware-revisions--board-identification}

Use the markings on your own board and its order/assembly records to identify the hardware. Then confirm which schematic and mechanical package apply. A schematic filename, a Linux model string or the appearance of a connector is not enough to select a hardware revision.

##### 1. Read the physical markings {#hardware-development-hardware-revisions--1-read-the-physical-markings}

Disconnect all power before handling the board. Use the [connector map](#hardware-development-hardware-interfaces--connector-map) to orient the component side: J6 is along the top edge, with USB and Ethernet on the right. The reference board's model/revision silkscreen is below J6.

Copy the full marking, including punctuation and any adjacent date. The standard product image shows `Mo_62A_P_MB_V1.0` and `2026-02-04`; these are examples from that image, not the identity of every shipped board or a verified manufacturing date. Check both sides of your own board for additional assembly or serial labels, without removing components or peeling labels.

##### 2. Keep the identifiers separate {#hardware-development-hardware-revisions--2-keep-the-identifiers-separate}

| Identifier | Where to obtain it | What it establishes |
| --- | --- | --- |
| PCB model/revision marking | Silkscreen on the actual board | The printed PCB identifier; not a complete fitted-component list |
| Date or other adjacent marking | Copy exactly from the actual board | A traceable marking; its meaning needs confirmation if undocumented |
| Assembly/BOM revision and serial or lot | Assembly label or supplier record, if available | The assembled configuration when matched to the supplier's records |
| Ordered SKU and memory option | Order confirmation or supplied product label | The purchased option; 2 GB and 4 GB are not PCB revision numbers |
| Schematic filename and SHA-256 | Downloaded PDF and [published checksums](#hardware-development-schematics--downloads) | The exact design document you reviewed, not proof it matches the assembly |
| Firmware and Linux versions | Image release, `/etc/os-release` and `uname -r` | Software configuration, not physical hardware identity |

`free -h` reports memory available to Linux after reservations. The device-tree model is supplied by software, and an RTC driver name can cover compatible parts. None of these alone identifies the PCB or fitted BOM.

##### 3. Match the design files {#hardware-development-hardware-revisions--3-match-the-design-files}

Compare the identifiers below with the exact PDF you downloaded. If a filename, title block or board marking disagrees, keep the original identifiers and ask InHand for the matching schematic/BOM and any engineering change notice. Do not silently rename a revision or assume that the newer-looking filename applies to your board.

<a id="hardware-development-hardware-revisions--published-schematic-identifiers"></a>

#### Published documents {#hardware-development-hardware-revisions--published-documents}

| Document | Version / filename date | Interpretation |
| --- | --- | --- |
| Datasheet | V1.5 / 2026-10-26 | Product document revision |
| Mechanical drawing (2D) | V1.0 / 2026-04-09 | File identifier; confirm the PCB/assembly match |
| 3D model (STEP) | V1.1 / supplied 2026-10-30 | Updated assembly model; confirm the physical PCB/assembly match |
| Schematics | V1.1 / 2026-05-04 | File identifier; confirm the PCB/assembly match |
| Component placement | V1.1 / 2026-05-04 | File identifier; confirm the PCB/assembly match |
| Mechanical drawing (DXF) | V1.1 / 2026-05-04 | File identifier; confirm the PCB/assembly match |
| 40-pin header pinout | V1.1 / 2026-10-28 | Pinout document revision; check its stated source |

##### Schematic title-block discrepancy {#hardware-development-hardware-revisions--schematic-title-block-discrepancy}

One schematic is published, on [Schematics](#hardware-development-schematics), with its size and SHA-256 hash. Earlier schematic files are withdrawn. The first-sheet title-block fields are transcribed here so they can be compared without reading cropped screenshots:

| File | First-sheet title block | Interpretation |
| --- | --- | --- |
| `Mo62A_schematic_V1.1-20260504.pdf` | V1.1; October 27, 2026 | The title-block date and the filename date (May 4, 2026) differ; use the filename and hash to identify the file |

This is a document identifier, not an approved board-revision comparison or release chronology. The [module descriptions and circuit references](#hardware-development-schematics--sheet-index) explain the drawings without treating their labels as an as-built BOM.

##### Can software read the hardware revision? {#hardware-development-hardware-revisions--can-software-read-the-hardware-revision}

The V1.1 schematic includes `HW_REV0`, `HW_REV1` and `HW_REV2` strap nets on sheet 9. The reviewed public material does not establish a validated mapping from their values to the complete PCB/assembly revision. Their presence is not enough to publish a reliable revision-decoding command.

Likewise, the EEPROM circuit does not establish an identification-record format or guarantee that a revision has been programmed. Do not probe undocumented straps, change pin multiplexing or write the EEPROM to identify the board. Use the physical and supplier records above unless a revision-matched identification procedure is provided.

<a id="hardware-development-hardware-revisions--what-is-not-established"></a>

#### Change history and limitations {#hardware-development-hardware-revisions--change-history-and-limitations}

No authoritative engineering change notice, assembly/BOM change list or revision-to-serial mapping was found in the reviewed public material. Consequently, this page does not claim that the published schematic matches every shipped board, or that accessories and images are interchangeable across all revisions.

The V1.1 PDF has local change annotations on some sheets, but those annotations are not a complete release history. Connector references also conflict with the older SDK README: the schematic identifies the expansion header as J6 and the fan as J1. Use [Hardware interfaces](#hardware-development-hardware-interfaces) and verify the actual connector and pin 1.

<a id="hardware-development-hardware-revisions--record-a-board-for-integration-or-support"></a>

#### Support record {#hardware-development-hardware-revisions--support-record}

Attach a clear photograph of your own PCB marking and relevant assembly label when requesting revision-dependent advice. Use this template; leave unavailable fields as `not recorded` instead of guessing. Share serial/lot identifiers through the appropriate support channel rather than putting them in public issue screenshots.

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

#### Integration checklist {#hardware-development-hardware-revisions--integration-checklist}

1. Record the physical board and assembly identification.
2. Keep the exact schematic file and its hash, not just a moving branch URL.
3. Ask InHand to confirm the matching schematic/BOM, engineering changes and any required software or accessory restrictions.
4. Revalidate the affected interface, power or mechanical fit on the target revision.

For enclosure manufacture, also obtain the toleranced mechanical package. The public [dimensions and STEP reference](#hardware-development-mechanical) explicitly exclude production use; a successful CAD import does not establish that the model matches every assembly.

## Compliance — Mo 62A {#compliance}

Certification and regulatory information for the Mo 62A.

- [Certifications](#compliance-certifications)
- [Declarations & test reports](#compliance-declarations)
- [Integration notes](#compliance-integration-notes)
- [Regulatory & safety information](#compliance-regulatory-and-safety)

### Certifications {#compliance-certifications}

The following certification work is in progress for Mo 62A. An in-progress item is not a certificate or an approval number. Download links will appear when documents are available.

| Certification | Status | Documents |
| --- | --- | --- |
| CE (EU) | In progress | Pending |
| FCC (US) | In progress | Pending |
| IC (Canada, ISED) | In progress | Pending |
| EN 18031 (EU RED cybersecurity) | In progress | Pending |
| RoHS | In progress | Pending |

See the [series certification overview](https://developer.inhand.com/hardware/#certifications) for both boards. Contact [InHand](https://developer.inhand.com/contact/) for certification documents required by your product or destination market.

### Declarations & test reports {#compliance-declarations}

#### What is available now {#compliance-declarations--what-is-available-now}

No declarations or test reports are published for the Mo 62A on this site at the moment. Documents that are not published here are not available for download.

This page does not state certificates, certification results or issue dates for materials that have not been published.

#### Requesting documents {#compliance-declarations--requesting-documents}

If you need a declaration or a test report for your project, [contact InHand](https://developer.inhand.com/contact/) and describe which document and market you need it for.

### Integration notes {#compliance-integration-notes}

When the Mo 62A is built into a complete product, the compliance scope changes. This page explains what applies to the board and what the integrator is responsible for.

#### Scope of the board {#compliance-integration-notes--scope-of-the-board}

The Mo 62A is supplied as a single-board computer for integration into customer equipment. Any declarations or test results that exist for the board cover the board in its supplied form. They do not automatically cover the finished product.

#### Integrator responsibilities {#compliance-integration-notes--integrator-responsibilities}

As the integrator, you are responsible for:

- Determining which regulations and standards apply to your finished product in each target market.
- Assessing EMC and safety for the complete assembly, including your enclosure, wiring, power supply and connected peripherals.
- Maintaining your own product documentation, records and declarations for the finished product.

#### Questions {#compliance-integration-notes--questions}

For questions about a specific integration, [contact InHand](https://developer.inhand.com/contact/) with a description of your product and your target markets.

### Regulatory & safety information {#compliance-regulatory-and-safety}

This page lists the safety and regulatory rules for the Mo 62A. Read it before you power the board or connect anything to it.

#### Power supply {#compliance-regulatory-and-safety--power-supply}

Power the board through the USB-C port at 5 V / 5 A. The maximum rating is 25 W. This is the rated input, not a measured power consumption. For published supply ratings and measured workload power, see [Power & thermal](#hardware-development-power-and-thermal).

!!! warning "warning"
    Pins 2 and 4 of the 40-pin header carry 5 V from the same USB-C supply. They are not a separate power input. Do not power the board from the header and USB-C at the same time.

    J5 is a tap of the Ethernet magnetics. It is not a 5 V output. Do not use it to power anything.

#### Operating environment {#compliance-regulatory-and-safety--operating-environment}

The operating temperature range is 0 to 50 °C. The chip's internal temperature reading is not the ambient temperature. Keep the board in an enclosure that stays within this range.

#### Signal levels {#compliance-regulatory-and-safety--signal-levels}

All signals on the 40-pin header are 3.3 V. Do not connect 5 V signals to the header.

Power the board off before you change wiring, plug in an FPC cable, or attach a HAT.

#### Electrostatic discharge {#compliance-regulatory-and-safety--electrostatic-discharge}

The board is sensitive to electrostatic discharge. Handle it as follows:

1. Hold the board by the edges.
2. Wear a grounded wrist strap.
3. Work on an antistatic mat.

#### Heat {#compliance-regulatory-and-safety--heat}

The heatsink and the chip can get hot during operation. The highest chip temperature recorded in the measured workloads on the [Power & thermal](#hardware-development-power-and-thermal) page was 69.72 °C. That value is the highest sensor reading recorded in those load measurements, not a temperature limit.

!!! warning "warning"
    Touching the heatsink or the chip can burn your skin. Wait for the board to cool down after you power it off before you touch them.

#### Battery {#compliance-regulatory-and-safety--battery}

J2 connects the RTC backup battery. Pin 1 is GND and pin 2 is VBAT, as listed on the [Hardware interfaces](#hardware-development-hardware-interfaces) page. The RTC battery in the accessory list is a CR2032 with a 50 mm lead and a 2-pin, 1.0 mm plug. The battery is an optional accessory.

Check the polarity before you plug the battery in.

!!! warning "warning"
    The backup battery is a lithium cell. Do not charge it, short-circuit it, heat it, or take it apart. Keep it out of the reach of children.

#### Radio {#compliance-regulatory-and-safety--radio}

The board has Wi-Fi 5 and Bluetooth on an FG6221ASRC-0L module. The antenna connector is CON1.

Do not transmit for long periods without an antenna connected to CON1. For how to attach the antenna to CON1, see [Network](#mo-os-network).

Wireless certification is in progress. No FCC ID or other radio approval number is available yet.

#### Certification status {#compliance-regulatory-and-safety--certification-status}

Certification for CE, FCC, IC, EN 18031 and RoHS is in progress. None of these approvals is finished yet. Check the current progress on the [Certifications](#compliance-certifications) page.

#### Disposal {#compliance-regulatory-and-safety--disposal}

Do not throw the board into household waste. Follow your local electronic waste rules when you dispose of it.

#### Related pages {#compliance-regulatory-and-safety--related-pages}

- [Power & thermal](#hardware-development-power-and-thermal) — supply ratings and measured power and temperature
- [Hardware interfaces](#hardware-development-hardware-interfaces) — connector map and pin assignments, including J2
- [Certifications](#compliance-certifications) — current certification status

## Low-level development — Mo 62A {#low-level-development}

Use this section for source-build preparation, serial-console access and read-only low-level inspection. The pages distinguish checked source/CLI behaviour from an unperformed fresh-image build, and OP-TEE initialization from validated production secure boot.

Yocto support and production provisioning still need board-specific validation. Internal factory tools are separated from the customer diagnostics linked here; no OTP, EEPROM identity or destructive storage operation is part of the documentation tests.

- [Build from source](#low-level-development-build-from-source) — Mo62A SDK preparation, real build targets, offline image assembly and the limits of the current build verification.
- [Serial console](#low-level-development-serial-console) — Mo62A J4 debug UART wiring, host terminal setup, read-only console checks and troubleshooting.
- [Secure boot & OP-TEE](#low-level-development-secure-boot) — Mo62A read-only OP-TEE evidence, secure-boot validation boundaries and prerequisites for controlled provisioning.
- [Yocto BSP](#low-level-development-yocto) — Distinguish the Mo62A Debian image workflow from TI's Yocto SDK and identify the work needed for a validated Mo62A Yocto BSP.
- [Factory test and customer checks](#low-level-development-factory-test) — Separate Mo62A internal production tooling from safe customer diagnostics and the documented functional tests.

### Build from source {#low-level-development-build-from-source}

#### Scope and prerequisites {#low-level-development-build-from-source--scope-and-prerequisites}

The SDK contains board-specific U-Boot and Linux sources, TI cross-compilers, firmware, a Debian root filesystem archive and image-assembly scripts. Its base is TI Processor SDK Linux RT EdgeAI AM62A 11.01.07.05; the documented runtime also contains later TI AI component updates. Use the [version map](#resource-download-version-map), not one SDK number, to identify the complete software set.

That version map describes the current development board, not the contents of every rootfs archive or new build. The board's selected C7x firmware and five target libraries match TI's `11_02_17_00` AM62A patch, while its Python is 3.13.5 and TFLite is 2.12.1. Audit the actual output image and booted target after building; the SDK folder name or `--version V1.1.0` does not prove that integration was reproduced.

This review verified the Makefile targets, both compiler executables, flash-tool help and non-destructive CLI tests. A fresh full SDK build, image assembly and boot of that newly built image were not performed in this documentation pass. The commands below describe the inspected source workflow, not a newly certified reproducible build.

Use a dedicated x86-64 Linux build checkout. The SDK setup script identifies Ubuntu 22.04 LTS as its verified host; using another distribution requires validation. Allow space for Git LFS objects, extracted root filesystems, build outputs and images. The root filesystem's compressed download size is not its required disk space.

```bash
git clone https://github.com/inhandnet/Mo62A.git mo62a-sdk
cd mo62a-sdk
git lfs pull
git status --short
git rev-parse HEAD
```

Keep the source revision with your build record. Do not build over unrelated work or run cleanup commands in a checkout containing changes you need. LFS pointer text is not a rootfs archive, toolchain or firmware binary.

#### Prepare the host deliberately {#low-level-development-build-from-source--prepare-the-host-deliberately}

Read `setup.sh` and `bin/setup-package-install.sh` before running them. Setup can install packages, add the user to `dialout`, edit `~/.bashrc` and create or repoint an `/opt` SDK symlink. It is not a read-only environment check. An existing SDK at that path may be used by another project.

```bash
./setup.sh
export TI_SDK_PATH="$PWD"

linux-devkit/sysroots/x86_64-arago-linux/usr/bin/aarch64-oe-linux/aarch64-oe-linux-gcc --version
k3r5-devkit/sysroots/x86_64-arago-linux/usr/bin/arm-oe-eabi/arm-oe-eabi-gcc --version
```

Both compilers reported GCC 13.4.0 during inspection. The explicit export affects the current shell; executing `./setup.sh` cannot export variables back into its parent shell. Re-login if group membership changed.

The toolchain ELF interpreter expects `/opt/ti-processor-sdk-linux-rt-edgeai-am62a-evm-11.01.07.05`. A missing interpreter can produce “No such file” even when the compiler file exists. Check the intended SDK symlink and LFS objects before replacing the compiler.

#### Build and stage the actual targets {#low-level-development-build-from-source--build-and-stage-the-actual-targets}

| Target | Inspected behaviour | Output location |
| --- | --- | --- |
| `make u-boot` | Prepares development signing inputs and builds R5 SPL plus A53 U-Boot | `board-support/u-boot-build/` |
| `make linux-dtbs` | Applies board configuration and builds selected device trees/overlays | Kernel source tree |
| `make linux` | Depends on device trees and U-Boot; builds kernel, modules and FIT-related outputs | Kernel tree and `board-support/built-images/` |
| `make u-boot_stage` | Copies already-built boot artifacts | `board-support/built-images/` |
| `make linux_stage` | Stages device trees and U-Boot through dependencies, then kernel images | `board-support/built-images/` |

There is no `all_stage` target in the reviewed Makefiles, despite an older README reference. The actual check below returned “No rule to make target 'all_stage'”; no build was started.

[![Actual SDK target inspection, failed lookup of the nonexistent all_stage target, GCC 13.4.0 toolchain versions and board platform settings](images/mo62a-manual-f299d5bb9b9daa42.png)](images/mo62a-manual-f299d5bb9b9daa42.png)

For the combined kernel/U-Boot workflow, use the existing targets in your dedicated checkout:

```bash
make linux MAKE_JOBS=8
make linux_stage
```

Choose a job count appropriate to the host. Staging is a copy step, not a substitute for a successful build. Keep kernel configuration, `Image`, modules, DTBs/overlays and bootloader artifacts from the same build. The flash tool installs modules from the kernel build tree, so a staged `Image` alone is insufficient.

Do not use development/example signing keys as production secrets or infer secure-boot enforcement from a signed filename. See [Secure boot & OP-TEE](#low-level-development-secure-boot). This page does not provision keys or change OTP state.

#### Assemble an offline image {#low-level-development-build-from-source--assemble-an-offline-image}

Inspect the actual tool interface before use:

```bash
bash bin/mo-62a-flash.sh --help
```

[![Actual flash-tool help excerpt showing offline image options and the no-write dry-run flag](images/mo62a-manual-2eb0a762e122ed2a.png)](images/mo62a-manual-2eb0a762e122ed2a.png)

Use an actual rootfs archive and a fresh output directory. This example uses the repository's documented base archive; confirm it exists and is not a Git LFS pointer:

```bash
bash bin/mo-62a-flash.sh --image \
  --rootfs filesystem/debian-13.5-edgeai-base-arm64.tar.xz \
  --version V1.1.0 \
  --output-dir /path/to/new-output \
  --dry-run
```

Replace `/path/to/new-output` with your intended directory. The version is local image metadata; it does not make a custom image an official release. `--dry-run` checks arguments, rootfs presence and output collisions. It does not validate archive contents, build dependencies, free space or bootability.

After reviewing the plan and prerequisites, image creation uses the same arguments without `--dry-run`, under `sudo`. That operation creates and mounts a loop-backed disk image, installs modules/apps/drivers/overlays, and compresses the result. It requires working AArch64 emulation/binfmt for applicable chroot builds. It does not select a physical SD card or publish a Release.

Do not reuse an output directory from a failed or concurrent build. Diagnose the processes, mounts and output lock before retrying; do not delete an unknown lock or clear a shared workspace. Use a separate source checkout for concurrent builds.

Direct SD-card writing is a separate, destructive interactive mode. For normal installation, prefer the published image and [Install Mo OS](#getting-started-install-os). Do not run a raw-device write command until the target device has been positively identified.

#### Verification and acceptance {#low-level-development-build-from-source--verification-and-acceptance}

The CLI regression tests operate on temporary fixtures and mock privileged/build operations:

```bash
python3 -B -m unittest discover -s tests -p 'test_flash_cli.py' -v
```

[![Actual non-destructive flash CLI test summary; these tests do not build an image or write a physical SD card](images/mo62a-manual-6b9aaed2d3c3ad8a.png)](images/mo62a-manual-6b9aaed2d3c3ad8a.png)

Before distributing a custom image, verify its partition layout, checksums, boot log, kernel/modules, hardware interfaces, account setup, application runtime and recovery path on a spare card. Record the exact source revision and rootfs hash. A successful mocked CLI test or image archive creation is not a successful board boot.

For further source detail, see the [SDK README](https://github.com/inhandnet/Mo62A#2-environment-setup). Where older prose conflicts with inspected targets or the running image, use the specific corrections and evidence above.

### Serial console {#low-level-development-serial-console}

#### Connect the debug UART {#low-level-development-serial-console--connect-the-debug-uart}

Use a 3.3 V USB-to-TTL adapter on J4, the three-pin SH1.0 debug connector. This is not the 40-pin header UART5. Shut down and disconnect board power before wiring; locate the connector and physical pin 1 on the actual board.

| J4 pin | Board signal | USB-UART adapter connection |
| --- | --- | --- |
| 1 | UART0 RX | Adapter TX |
| 2 | GND | Adapter GND |
| 3 | UART0 TX | Adapter RX |

Leave the adapter's power wire disconnected and power Mo62A through its normal supply. Do not use an RS-232-level interface or a 5 V signal output. Wire colours are not a pinout.

The J4 circuit is on the right-hand side of the [original schematic sheet 17](#hardware-development-schematics--connector-circuits-sheet-17); the [connector table](#hardware-development-hardware-interfaces--connector-map) gives its board position.

#### Open a host terminal {#low-level-development-serial-console--open-a-host-terminal}

Select the adapter's actual device, preferably its stable `/dev/serial/by-id/` path when available. The example `/dev/ttyUSB0` is not guaranteed on every host.

```bash
ls -l /dev/serial/by-id/
minicom -s
```

In **Serial port setup**, select the device and set 115200 baud, 8 data bits, no parity, 1 stop bit, and both hardware and software flow control off. Save the configuration, then open the terminal, for example:

```bash
minicom -D /dev/ttyUSB0 -b 115200
```

The command selects a device and baud rate; confirm the other settings in minicom rather than assuming a previous profile is correct. On hosts that restrict serial devices, use the appropriate group membership and re-login; do not make the device world-writable.

Open the terminal before powering on to capture the boot sequence. Avoid typing while collecting an uninterrupted boot log. The current source has changed autoboot/menu behaviour, so do not assume an older interactive menu or countdown is present. For normal overlay selection from a running system, use [Device tree overlays](#system-configuration-device-tree-overlays).

#### Confirm Linux console state {#low-level-development-serial-console--confirm-linux-console-state}

From an existing local or SSH session, the following checks do not consume serial input or change its settings:

```bash
tr ' ' '\n' < /proc/cmdline | grep '^console='
systemctl is-active [email protected]
```

[![Live read-only system capture showing the default boot entry, console=ttyS2,115200n8 and an active serial-getty](images/mo62a-manual-ae0caaa24fd5c163.png)](images/mo62a-manual-ae0caaa24fd5c163.png)

The tested image reported `console=ttyS2,115200n8` and an active getty. This capture was obtained over SSH and is not a newly recorded USB-UART boot trace or electrical loopback test. The [UART5 loopback](#application-development-gpio-and-peripherals) uses a different UART and does not validate J4.

#### Troubleshooting and log sharing {#low-level-development-serial-console--troubleshooting-and-log-sharing}

| Symptom | Check |
| --- | --- |
| No output at all | Correct host adapter, common ground, crossed TX/RX, J4 pin numbering and board supply |
| Garbled characters | 115200 8N1, 3.3 V signalling, stable power and cable quality |
| Output appears but input does not work | Adapter TX to board RX, flow control disabled and no competing serial application |
| Linux boots but no login prompt | Confirm the `ttyS2` console argument and `[email protected]` state |
| Host permission denied | Adapter-device ownership and group access; re-login after group changes |

Keep raw logs private until reviewed. Remove account names if needed, passwords, tokens, network identifiers and confidential application output before attaching a log to a public issue. Never record a password-entry session for documentation.

### Secure boot & OP-TEE {#low-level-development-secure-boot}

#### What has actually been checked {#low-level-development-secure-boot--what-has-actually-been-checked}

The tested board exposes OP-TEE device nodes and an initialized kernel driver. This does not establish the board's security lifecycle, enrolled keys, authenticated boot policy or protection of an application secret.

| Item | Observation in this review | What it does not prove |
| --- | --- | --- |
| OP-TEE driver | Kernel log reports revision 4.6 and an initialized driver | Customer-key secure boot is enforced |
| TEE nodes | `/dev/tee0` and `/dev/teepriv0` exist and are root-only | A particular trusted application passes its tests |
| User-space helper | No `tee-supplicant` process was running at the observation time | All OP-TEE services or secure storage are operational |
| Customer keys / OTP | Not inspected or programmed | Production provisioning or recovery has been qualified |
| Secure-boot negative tests | Not performed | An altered or unauthorized image is rejected |

[![Actual read-only Mo62A capture showing OP-TEE 4.6 initialization, root-only TEE devices and no running tee-supplicant process](images/mo62a-manual-0462a0a4132b33b2.png)](images/mo62a-manual-0462a0a4132b33b2.png)

The [OP-TEE client documentation](https://optee.readthedocs.io/en/latest/building/gits/optee_client.html) describes `tee-supplicant` as a normal-world helper for services such as filesystem access. Its absence in this capture is a boundary of the tested environment, not a claim that the kernel driver failed to initialize. No trusted-application, secure-storage or key-isolation test was run.

#### Read-only inspection {#low-level-development-secure-boot--read-only-inspection}

These commands inspect existing state; they do not enroll keys, replace firmware or invoke a trusted application:

```bash
sudo ls -l /dev/tee*
ls /sys/bus/tee/devices
sudo dmesg | grep -i -E 'optee|op-tee'
pgrep -x tee-supplicant
```

`pgrep` returns a nonzero status when no process matches. Do not change device permissions to `0666` or start an unknown helper merely to make a screenshot look successful. Keep full boot logs private until reviewed for sensitive data.

#### Provisioning is a separate, controlled operation {#low-level-development-secure-boot--provisioning-is-a-separate-controlled-operation}

!!! danger "Do not experiment with OTP on a working board"
    OTP/keywriter operations can make permanent security-state changes and can leave a device unable to boot if the keys, configuration or procedure are wrong. This guide intentionally provides no fuse-programming command. No OTP write, lifecycle transition, key revocation or bootloader replacement was performed for this documentation.

Before any production provisioning, obtain a Mo62A-specific procedure confirmed for the exact SoC/security variant and board revision. It must cover key ownership, protected key storage, authorized signing, backup/recovery, programming supply requirements, verification and failure handling. Use a designated test unit and explicit authorization for irreversible steps.

The SDK includes multiple boot image variants. A filename containing `hs`, `hs-fs` or a signature is not, by itself, proof of the installed device's lifecycle or enrolled customer key. Do not select or replace `tiboot3.bin` from the filename alone.

Development/example keys and keys present in shared source packages must not be treated as confidential production roots. Never put a production private key, device secret or provisioning credential into a repository, screenshot, issue, log archive or Release.

#### Match the reference versions {#low-level-development-secure-boot--match-the-reference-versions}

The public repository contains an [AM62Ax OTP Keywriter guide](https://github.com/inhandnet/Mo62A/blob/master/doc/Secureboot/AM62AX_OTP_Keywriter_User_Guide_11.01.00.pdf). Its filename ends in `11.01.00`, but the document cover identifies itself as v11.01.09, exported August 14, 2025:

[![Original public AM62Ax OTP Keywriter guide cover identifying v11.01.09, despite the repository filename ending in 11.01.00](images/mo62a-manual-e4d0cd208d956994.png)](images/mo62a-manual-e4d0cd208d956994.png)

Verify the document, installer, MCU+ SDK, SoC revision and board-specific programming requirements as a set before using any provisioning tool. An AM62Ax evaluation-board procedure is not automatically a validated Mo62A production procedure. TI's [AM62Ax secure-boot reference](https://software-dl.ti.com/mcu-plus-sdk/esd/AM62AX/latest/exports/docs/api_guide_am62ax/SECURE_BOOT.html) explains the platform concepts; use version-matched guidance for implementation.

The reviewed PDF is 1,432,367 bytes with SHA-256:

```text
3fcd6cf09c34f0e7e684cbf232f47a7f409d2e738504c6a7c4146be19b9d3c7f
```

#### Acceptance still required {#low-level-development-secure-boot--acceptance-still-required}

A production security review must define and verify the intended boot chain, authorized-image acceptance, altered-image rejection, update/rollback policy, key custody and recovery path. Those outcomes remain unverified here. See [Users & security](#mo-os-users-and-security) for normal Linux hardening and [Security](https://developer.inhand.com/docs/security/) for shared security guidance.

### Yocto BSP {#low-level-development-yocto}

#### Current support boundary {#low-level-development-yocto--current-support-boundary}

The documented Mo OS image is Debian-based. No validated Mo62A-specific Yocto layer set, BitBake machine configuration, build manifest and boot-tested image were established in this review. Do not treat the SDK's `YOCTO_MACHINE=am62axx-evm` setting as a complete Mo62A Yocto BSP.

The [software and resource capture](#mo-os-using-mo-os--identify-the-software-and-resources) in Using Mo OS shows the Debian-based environment that this site documents.

#### Why Yocto names appear in the SDK {#low-level-development-yocto--why-yocto-names-appear-in-the-sdk}

The TI SDK includes OpenEmbedded/Arago-derived toolchains, sysroots, manifests and firmware. Its `Rules.make` retains `am62axx-evm` as a platform-related build variable, while the U-Boot board defconfigs are Mo62A-specific. The [SDK target inspection](#low-level-development-build-from-source--build-and-stage-the-actual-targets) in Build from source shows both settings; it is a source inspection, not a BitBake build result.

TI's [Processor SDK 11.01.07.05 Yocto build guide](https://software-dl.ti.com/processor-sdk-linux/esd/AM62AX/11_01_07_05/exports/docs/linux/Overview_Building_the_SDK.html) describes its upstream layer setup and `am62axx-evm` image build. That target is the TI platform reference, not a demonstrated drop-in image for Mo62A.

#### Work needed for a Mo62A port {#low-level-development-yocto--work-needed-for-a-mo62a-port}

| Area | Mo62A-specific work to verify |
| --- | --- |
| Layer and revision manifest | Pin all layers, patches, licenses and source revisions |
| Machine definition | DRAM options, boot medium, device trees, bootloader variants and image layout |
| Kernel / U-Boot | Carry the actual board configuration, overlays and interface fixes |
| Firmware / AI userspace | Match C7x/R5 firmware, TIDL libraries, runtimes and model artifacts |
| Image contents | Drivers, network, desktop or headless services, users and update policy |
| Production workflow | Reproducible builds, SBOM/license review, signing, updates and recovery |
| Hardware acceptance | Boot and interface tests on the intended board revision and peripherals |

This is a porting checklist, not a completed port. No `MACHINE=mo62a` command is provided because a matching verified machine definition was not found. Do not flash an evaluation-board image to a production card as a compatibility test.

For the currently documented source workflow, use [Build from source](#low-level-development-build-from-source), which assembles the Debian base archive with Mo62A boot files, modules and overlays. If you need Yocto for production, request the supported layer/machine package and its validation record from InHand before choosing a build plan.

### Factory test and customer checks {#low-level-development-factory-test}

#### Production tooling is not a customer self-test package {#low-level-development-factory-test--production-tooling-is-not-a-customer-self-test-package}

The SDK's factory interface reference describes production-line tooling and states that the factory software is not intended for customer distribution. This page does not provide that package, an installation recipe, EEPROM identity commands or a production acceptance certificate.

Factory functions can alter serial/MAC/model data, change peripheral ownership, stop services or require dedicated fixtures. Do not run them on a deployed board or reuse another unit's identity. Manufacturing operators should use the authorized procedure, assigned unit data and controlled test environment supplied for their production line.

#### Start with read-only customer checks {#low-level-development-factory-test--start-with-read-only-customer-checks}

These commands inspect the running system without repartitioning storage, changing EEPROM identity or taking control of a peripheral:

```bash
uname -r
getconf LONG_BIT
nproc
bootcfg show
lsblk -o NAME,SIZE,TYPE,FSTYPE
lsusb
systemctl is-active lightdm
```

[![Actual customer-check capture showing kernel 6.12.35, a 64-bit system with four CPUs, the default boot entry, three microSD partitions, USB devices and an active desktop](images/mo62a-manual-dcfb605800350f0f.png)](images/mo62a-manual-dcfb605800350f0f.png)

The capture confirms enumeration and service state on the documented development board. It does not prove storage endurance, USB throughput, all connector contacts, environmental reliability or factory acceptance. A headless image may intentionally have no active desktop service.

#### Run only the relevant functional test {#low-level-development-factory-test--run-only-the-relevant-functional-test}

| Area | Documented procedure | Boundary |
| --- | --- | --- |
| Boot and storage | [First boot](#getting-started-first-boot) and [Storage & boot](#system-configuration-storage-and-boot) | Read layout; do not run a destructive disk test |
| Network | [Network](#mo-os-network) | Use a known network; review identifiers before sharing logs |
| Display/audio | [Display & audio](#mo-os-display-and-audio) | Requires the appropriate display or audio connection |
| Camera | [Camera & video](#application-development-camera-and-video) | Tested IMX219 JPEG pipeline; review captured images for privacy |
| GPIO / UART / PWM | [GPIO & peripherals](#application-development-gpio-and-peripherals) | Only the documented jumpers and boot entries; restore resources afterward |
| AI | [Benchmarks](#application-development-ai-benchmarks) | Tested models and timing method; not an accuracy or power qualification |
| Cooling | [Power & thermal](#hardware-development-power-and-thermal) | Read sensor/fan state; do not disable cooling for an unattended test |

For example, the documented GPIO procedure exercised three pairs in both directions; its [recorded result](#application-development-gpio-and-peripherals--gpio-python-loopback) is a customer-procedure capture, not a complete production-line test.

Disconnect power before changing wiring and read the procedure's prerequisites. A test that needs an unconnected fixture should be recorded as not run, not passed. In this review, the three GPIO pairs, UART5 and pin-33 PWM passed; external I²C and SPI, RTC battery retention and the J4 debug electrical loopback were not tested.

#### Report a failure safely {#low-level-development-factory-test--report-a-failure-safely}

Record image/source version, board revision, exact wiring, peripherals, expected result, actual result and whether it reproduces after a normal restart. Use logs and images from the failing test, not an unrelated successful example.

Keep factory identities, credentials, customer data and unreviewed camera frames out of public tickets and screenshots. Share any requested serial-number or manufacturing information only through the agreed private support channel. These checks help diagnosis; they do not replace a controlled production test specification.

## Other systems — Mo 62A {#other-systems}

The pages below distinguish image-writing tools, alternative operating systems and cloud-management integrations. MoOS is the tested baseline used in these guides; neither an Armbian OS image nor a Torizon deployment has been validated on Mo62A here.

- [Armbian](#other-systems-armbian) — Distinguish the Armbian image-writing tool from an Armbian operating system.
- [Torizon](#other-systems-torizon) — Torizon OS and cloud integration status for Mo62A.

### Armbian {#other-systems-armbian}

#### Current validation status {#other-systems-armbian--current-validation-status}

Armbian Imager has been used to write the Mo62A MoOS image. An Armbian operating-system image has not been boot-tested on Mo62A in this documentation validation. These are separate claims: the name of the writing tool does not identify the operating system on the card.

| Item | What is established | What is not established |
| --- | --- | --- |
| Armbian Imager | The local/custom-image workflow is documented for writing MoOS | Inclusion of Mo62A in an Armbian OS support list |
| MoOS | A Debian-based Mo62A system with the board's boot files, kernel and TI components | An Armbian distribution or a generic ARM64 image |
| Armbian OS | Upstream documentation is available | A verified Mo62A image, board configuration or peripheral test result |

#### Write MoOS with Armbian Imager {#other-systems-armbian--write-moos-with-armbian-imager}

Use [Install the OS](#getting-started-install-os) for the complete tested procedure and the Mo62A image download. Select the downloaded MoOS file as a custom image, confirm the removable card by capacity and device identity, and wait for writing and verification to finish. Writing erases the selected card; back up its contents first.

[![Real Armbian Imager custom-image entry point used in the MoOS installation guide](images/mo62a-manual-af32bb451f3ab2bf.png)](images/mo62a-manual-af32bb451f3ab2bf.png)

Existing installation capture: the **Use Custom Image** entry point in Armbian Imager. This is not an Armbian OS boot test.

Upstream documents support for local/custom images and write verification in [Writing the image](https://docs.armbian.com/getting-started/writing-the-image/). Those tool features do not supply the Mo62A-specific bootloader or drivers.

#### Identify the running system {#other-systems-armbian--identify-the-running-system}

On an existing board, inspect its identity without changing storage:

```bash
cat /etc/os-release
uname -r
tr -d '\0' < /proc/device-tree/model
printf '\n'
```

[![Mo62A terminal displaying the MoOS system and kernel identity](images/mo62a-manual-9b8d199baa69d1ec.png)](images/mo62a-manual-9b8d199baa69d1ec.png)

Real MoOS system inspection from the MoOS guide, not evidence of Armbian OS compatibility.

#### Before evaluating an Armbian OS image {#other-systems-armbian--before-evaluating-an-armbian-os-image}

Obtain a release that explicitly identifies Mo62A, its board revision and its maintainer. Record the image URL, checksum, bootloader, kernel and device tree. A similarly named TI development board or a generic ARM64 root filesystem is not a substitute for this information.

Use a separate test card and retain a known-working MoOS card. Validation would need to cover cold boot and recovery, storage, Ethernet, wireless, display, camera, GPIO and the TI inference stack separately. No Mo62A Armbian image or installation command is supplied here because that validation has not been completed.

### Torizon {#other-systems-torizon}

#### Current validation status {#other-systems-torizon--current-validation-status}

Torizon OS has not been installed or boot-tested on Mo62A in this documentation validation. Torizon Connector, device enrollment, remote access and OTA have not been tested either. The existing MoOS Docker tests do not establish any of these results.

| Path | Upstream reference | Mo62A validation |
| --- | --- | --- |
| Torizon OS image | Board-specific images and supported hardware | No verified Mo62A image or boot result |
| Torizon Connector | Integration with an existing Debian/Ubuntu environment | Installation and cloud enrollment not tested |
| Containers on MoOS | The board's existing Docker installation | Local Docker and Compose examples passed; not a Torizon test |

#### OS support and cloud integration are different {#other-systems-torizon--os-support-and-cloud-integration-are-different}

Toradex's [TI hardware support page](https://developer.toradex.com/torizon/torizoncore/supported-hardware/supported-hardware-ti/) lists specific TI evaluation boards and BeagleY AI. That list is not a Mo62A support statement; matching a processor family alone is insufficient.

Toradex also documents [Torizon Connector for Debian and Ubuntu](https://developer.toradex.com/torizon/torizon-platform/torizon-connector/). This is a separate integration path involving installation and device provisioning. It should not be presented as replacing MoOS with a verified Torizon OS image or as proof of OS update and rollback support.

[![Actual Mo62A MoOS system identity used as the existing-system baseline](images/mo62a-manual-9b8d199baa69d1ec.png)](images/mo62a-manual-9b8d199baa69d1ec.png)

Existing MoOS baseline. No Torizon software or cloud provisioning is demonstrated by this capture.

#### What has been tested locally {#other-systems-torizon--what-has-been-tested-locally}

The [Containers guide](#application-deployment-containers) records Docker versions, an ARM64 hello-world container and a Compose web service on MoOS. Use that guide when the requirement is local application deployment without introducing a cloud-management service.

[![Real Docker hello-world result on Mo62A running MoOS](images/mo62a-manual-0373e4a9c27eae1b.png)](images/mo62a-manual-0373e4a9c27eae1b.png)

Successful Docker execution on MoOS. It is not a Torizon certification, enrollment or OTA result.

#### Requirements for a separate evaluation {#other-systems-torizon--requirements-for-a-separate-evaluation}

Before installing an agent or enrolling a device, agree on the service account, device ownership, network access, credential storage, data handling and removal procedure. Review the upstream installer before executing it with administrator privileges. Do not copy provisioning tokens into documentation or screenshots.

Keep a recoverable MoOS image and an independent access path. An evaluation record should distinguish application updates from operating-system updates, then exercise network loss, restart, update failure, rollback and removal. Camera and NPU access inside containers require their own tests against the host's driver/runtime versions.

No installation, account creation or fleet enrollment was performed for this page. Follow the upstream [supported hardware documentation](https://developer.toradex.com/torizon/torizoncore/supported-hardware/) to confirm an appropriate integration path with its maintainer.

## Accessories {#accessories}

Find power, cooling, camera, storage and display accessories in [Supported accessories](#accessories-supported-accessories). The list distinguishes tested selections from items still being prepared. Check each accessory's board compatibility and connector pinout before connecting it.

See [Hardware interfaces](#hardware-development-hardware-interfaces) for the board connections.

### Supported accessories {#accessories-supported-accessories}

The following selections are maintained by InHand. **Tested** means engineering has reported the selected item compatible; it does not establish every operating mode, performance rating, certification or retail availability. **Selected** means chosen for the board without a recorded compatibility test.

| Accessory | Specification | Status |
| --- | --- | --- |
| USB-C power supply | 5 V / 5 A; interchangeable CN / US / EU / UK AC plugs | Tested |
| microSD card | SanDisk 32 GB, Class 10 / U1 / A1 | Tested |
| Cooling fan | 3007 speed-controlled blower, silver type A; 5 V PWM, 4-pin | Tested |
| Wi-Fi antenna | External Wi-Fi antenna, 55 mm lead, U.FL | Selected |
| RTC battery | CR2032, 2-pin 1.0 mm connector, 50 mm lead | Tested |
| TTL debug cable | USB to 3.3 V TTL UART, 1 m | Tested |
| micro HDMI cable | micro HDMI to HDMI, 1 m | Tested |
| Camera module | Waveshare IMX219-160, 160° field of view; matching FPC cable required | Tested |

The power adapter uses interchangeable AC plugs; select the plug for the destination country. Its USB-C output must provide **5 V / 5 A**. A higher total USB-PD wattage alone does not establish that output.

The same active cooler is selected for Mo 62A and Mo 68A. Allow airflow around it and check the fan connector's pin order. The RTC battery also needs the correct connector polarity.

The camera entry identifies the selected module, not a guarantee for every IMX219 board, lens or cable. Check the FPC width, contact orientation and board configuration. Mo 62A uses micro HDMI; select a cable with the matching connector.

Purchase availability is listed in the [InHand store](https://inhandgo.com/).

### 40-pin HAT compatibility {#accessories-hat-compatibility}

The Mo 62A has a 40-pin expansion header, J6. All header signals are 3.3 V. This page explains which HATs fit the board, which pins to check, and how to turn on a header function.

#### What fits {#accessories-hat-compatibility--what-fits}

The board measures 85 × 56 mm. The mounting holes are 58 × 49 mm apart and 2.5 mm in diameter, according to the supplied 2D drawing.

If you design your own HAT or enclosure, check the drawings against your own board revision before you start. Downloads and revision notes are on the [Mechanical](#hardware-development-mechanical) page.

The same footprint does not mean the HAT works. Electrical and software compatibility still need to be checked.

#### Pins to check {#accessories-hat-compatibility--pins-to-check}

The physical pin numbers and signal names are in the [Hardware interfaces](#hardware-development-hardware-interfaces) page. Each function is enabled by a different boot entry; see [Device tree overlays](#system-configuration-device-tree-overlays).

| Function | Physical pins and signals | Boot entry |
| --- | --- | --- |
| WKUP_I2C0 | 3 SDA, 5 SCL | `microSD-i2c0` |
| UART5 | 8 TX, 10 RX | `microSD-uart5` |
| SPI0 | 19 MOSI, 21 MISO, 23 CLK, 24 CS0, 26 CS1 | `microSD-spi0` |
| PWM (EHRPWM0) | 33 A, 32 B | `microSD-ehrpwm0` |
| WM8960 audio | 12, 35, 38, 40 (I2S); 3, 5 (I2C control) | `microSD-audio` |

Pins 27 and 28 are the camera I2C. They are reserved in every boot configuration. Do not connect devices to them.

#### Turn on the function {#accessories-hat-compatibility--turn-on-the-function}

Each header function has its own boot entry. List the entries, then switch to the one you need:

```bash
bootcfg list
sudo bootcfg switch microSD-uart5
```

Replace `microSD-uart5` with the boot entry for your function. `bootcfg switch` asks for confirmation and then reboots the board immediately.

To return to the camera and all-GPIO pins, switch back to the default entry:

```bash
sudo bootcfg switch microSD-default
```

!!! warning "warning"
    Switching to a peripheral boot entry turns off the CSI camera. To use the camera and a header function at the same time, add your own boot configuration as described on the [Device tree overlays](#system-configuration-device-tree-overlays) page.

#### Add-ons that we have checked {#accessories-hat-compatibility--add-ons-that-we-have-checked}

| Function or add-on | Status |
| --- | --- |
| GPIO | Three pairs of pins tested in both directions |
| UART5 | Loopback at 115200 8N1 passed |
| EHRPWM0 PWM | Pin 33 measured at 50 Hz and 25% duty; pin 32 not measured |
| External I2C devices | Not tested |
| SPI0 | No loopback tested |
| WM8960 audio HATs | A boot configuration is provided; it requires the matching WM8960 hardware; no test record |
| PoE HATs | One successful power-on reported; model, class and power level not recorded; not tested further |
| Other HATs | Not tested |

The PoE HAT report did not record a model, class or power level. It is not an endorsement of any PoE HAT.

#### Before you connect a HAT {#accessories-hat-compatibility--before-you-connect-a-hat}

1. Power the board off before you plug the HAT in or unplug it.
2. Check the pins your HAT uses against the table above. Pins 27 and 28 stay free.
3. HAT manuals often use BCM numbers such as GPIO17. These are not the Linux GPIO numbers. Find your pin by its physical position in the [Hardware interfaces](#hardware-development-hardware-interfaces) page table.
4. Do not expect the board to recognize a HAT. We have no evidence that the system reads the identification EEPROM, so turn the function on yourself.
5. Leave space above the heatsink and fan for height and airflow. Do not block the fan with the HAT.

#### Related pages {#accessories-hat-compatibility--related-pages}

- [Hardware interfaces](#hardware-development-hardware-interfaces) — 40-pin pinout and GPIO line numbers
- [Device tree overlays](#system-configuration-device-tree-overlays) — boot entries and `bootcfg`
- [GPIO & peripherals](#application-development-gpio-and-peripherals) — using the buses from your programs
- [Mechanical](#hardware-development-mechanical) — 2D drawings and 3D model for HAT and enclosure design

## FAQ — Mo 62A {#faq}

### Which AI frameworks and model formats are supported? {#faq--which-ai-frameworks-and-model-formats-are-supported}

TI TIDL provides ONNX Runtime and TFLite integration, but model operators, compiled artifacts and the target runtime must match. A supported format alone does not establish that a model runs correctly. Use the board-specific [AI development](#application-development-ai) guide and its tested compatibility baseline.

### How should I choose a model or board? {#faq--how-should-i-choose-a-model-or-board}

Choose from measured workloads with the required input resolution, accuracy, latency and number of streams. TOPS is a hardware rating, not an application frame-rate guarantee. The Mo62A guides include selected classification, detection and segmentation paths; they do not establish OCR support or validate the same workload on Mo68A.

### Do 40-pin HATs and standard cases fit? {#faq--do-40-pin-hats-and-standard-cases-fit}

A similar footprint and header do not guarantee mechanical or electrical compatibility. Check connector placement, mounting holes, clearance, signal voltage, pin mapping, power and drivers against the [hardware compatibility guide](#accessories-hat-compatibility). On Mo62A, pins 27 and 28 share the camera control bus.

### Does Mo run InHand DeviceLive or IEOS? {#faq--does-mo-run-inhand-devicelive-or-ieos}

The documented Mo OS workflow uses Debian tools and SSH. DeviceLive or IEOS integration is not established by these guides.

### The screen stays blank after boot {#faq--the-screen-stays-blank-after-boot}

Check display power, cable and input selection, then try a key or mouse movement. The inspected Mo62A desktop has DPMS enabled with 600-second timers; screen settings can change between installations. Follow the board-specific [first boot](#getting-started-first-boot) guide and use the serial console if boot progress is unclear. Do not assume a fixed first-boot duration or an automatic reboot.

### The camera is not detected {#faq--the-camera-is-not-detected}

Follow the board-specific [camera guide](#application-development-camera-and-video) to check the boot entry, sensor, media graph and device nodes. Power off before re-seating a ribbon cable. Mo62A's tested IMX219 setup does not validate a different sensor or a Mo68A configuration.

### The board does not boot from the SD card {#faq--the-board-does-not-boot-from-the-sd-card}

Check the card and image against [Preparation](#getting-started-preparation) and [Install the OS](#getting-started-install-os). Use the serial console to identify where boot stops; verify power and UART wiring before interpreting a silent console.

### Wi-Fi range is very short (Mo62A) {#faq--wi-fi-range-is-very-short-mo62a}

Check that the external antenna is attached and that the network and band match the [tested network setup](#mo-os-network).

### Knowledge base {#faq-knowledge-base}

Each entry describes one problem: what you see, why it happens and how to fix it.

#### The board wakes up right after it goes to sleep {#faq-knowledge-base--the-board-wakes-up-right-after-it-goes-to-sleep}

**Applies to:** Images from V1.1.3 onwards.

**What you see:** After `sudo rtcwake -d rtc0 -m mem -s 60`, the command returns long before the set time.

**Cause:** USB keyboards, mice and the USB controllers are wake-up sources by default. A key press or mouse movement ends the sleep early. We saw this in Deep Sleep tests on development kernels: a board with a USB keyboard attached was woken by USB as soon as it went to sleep, and it no longer happened after the USB wake-up sources were disabled. Released images use suspend-to-idle; waking them from a USB device has not been tested separately.

**Check:** Compare the interrupt that ended the last sleep with the RTC interrupt:

```bash
cat /sys/power/pm_wakeup_irq
grep pcf85363 /proc/interrupts
```

If the number from the first command matches the number in the first column of the second command's output, the RTC alarm woke the board. If the numbers differ, another device woke it.

**Fix:** Disable the USB wake-up sources as described in [Keep other devices from waking the board](#system-configuration-sleep-and-wake--keep-other-devices-from-waking-the-board) on the Sleep, wake-up & watchdog page. The setting lasts until the next boot, so apply it again after every boot.

#### The board restarted by itself: was it the watchdog? {#faq-knowledge-base--the-board-restarted-by-itself-was-it-the-watchdog}

**Applies to:** Images from V1.1.3 onwards. From this version the PMIC watchdog is enabled by default.

**What you see:** The board restarted by itself. It did not lose power and no reboot command was run.

**Cause:** If systemd does not respond for 60 seconds, the PMIC resets the board. This means the whole system was stuck. As long as systemd is still responding, a single stuck program does not trigger the watchdog. The watchdog is paused while the board sleeps, so sleeping for a long time does not cause a reset.

**Check:** After the restart, run:

```bash
sudo dmesg | grep tps6594-qa-wdt
```

If the output contains `previous reset was caused by the PMIC watchdog`, the watchdog reset the board. If the line is missing, the watchdog was not the cause.

**Fix:** Connect the [serial console](#low-level-development-serial-console) and record the last output before the restart to find where the system got stuck. While debugging, you can turn the watchdog off so the board stays in the stuck state instead of resetting; see the [PMIC watchdog](#system-configuration-sleep-and-wake--pmic-watchdog) section on the Sleep, wake-up & watchdog page. Turn the watchdog back on after debugging. If you need our help, send us the logs through the [contact page](https://developer.inhand.com/contact/).

## Resource download — Mo 62A {#resource-download}

### Hardware files {#resource-download--hardware-files}

| Resource | Download |
| --- | --- |
| Datasheet | [Mo62A_datasheet_V1.6-20261218.pdf](https://developer.inhand.com/docs/downloads/hardware/mo62a/Mo62A_datasheet_V1.6-20261218.pdf) 2.2 MB |
| User manual (PDF) | [Mo62A_user_manual_V1.1.3-20261229.pdf](https://developer.inhand.com/docs/downloads/hardware/mo62a/Mo62A_user_manual_V1.1.3-20261229.pdf) 15.6 MB |
| Schematics | [Mo62A_schematic_V1.1-20260504.pdf](https://developer.inhand.com/docs/downloads/hardware/mo62a/Mo62A_schematic_V1.1-20260504.pdf) 1.6 MB |
| 40-pin header pinout | [Mo62A_pinout_V1.1-20261028.pdf](https://developer.inhand.com/docs/downloads/hardware/mo62a/Mo62A_pinout_V1.1-20261028.pdf) 78 KB<br>Generated from the Mo 62A hardware interfaces guide and schematic V1.1 sheet 17. |
| Mechanical drawing (2D) | [Mo62A_mechanical_drawing_V1.0-20260409.pdf](https://developer.inhand.com/docs/downloads/hardware/mo62a/Mo62A_mechanical_drawing_V1.0-20260409.pdf) 410 KB |
| Mechanical drawing (DXF) | [Mo62A_2d_dxf_V1.1-20260504.zip](https://developer.inhand.com/docs/downloads/hardware/mo62a/Mo62A_2d_dxf_V1.1-20260504.zip) 110 KB<br>Top and bottom PCB layout in millimetres (DXF R12): board outline, pads, silkscreen, reference designators and drill holes. |
| 3D model (STEP) | [Mo62A_3d_model_V1.1-20261030.stp.zip](https://developer.inhand.com/docs/downloads/hardware/mo62a/Mo62A_3d_model_V1.1-20261030.stp.zip) 24.1 MB<br>ZIP containing Mo_62A_P_MB_V11.stp (165,752,752 bytes); supplied V1.1 assembly model, STEP content unchanged. |
| Component placement | [Mo62A_component_placement_V1.1-20260504.pdf](https://developer.inhand.com/docs/downloads/hardware/mo62a/Mo62A_component_placement_V1.1-20260504.pdf) 251 KB |

Every file's SHA-256 is in [SHA256SUMS.txt](https://developer.inhand.com/docs/downloads/hardware/mo62a/SHA256SUMS.txt); check downloads with `sha256sum -c SHA256SUMS.txt --ignore-missing`. Withdrawn versions are not listed.

### Software and source {#resource-download--software-and-source}

| Resource | Download |
| --- | --- |
| OS image | [V1.1.3 →](https://developer.inhand.com/software/#os-images)<br>[mo62a-trixie-xfce-V1.1.3.img.xz](https://github.com/inhandnet/Mo62A/releases/download/V1.1.3/mo62a-trixie-xfce-V1.1.3.img.xz)<br>[SHA256SUMS](https://github.com/inhandnet/Mo62A/releases/download/V1.1.3/SHA256SUMS) · [Release notes and all assets](https://github.com/inhandnet/Mo62A/releases/tag/V1.1.3) |
| mo-models | [Board resources →](https://developer.inhand.com/models/#mo-62a) |
| mo-tools | [Board resources →](https://developer.inhand.com/tools/#mo-62a) |
| mo-examples | [Board resources →](https://developer.inhand.com/examples/#mo-62a) |
| Source code (SDK, BSP) | [github.com/inhandnet/Mo62A](https://github.com/inhandnet/Mo62A) |
| Certifications | [Status and documents →](https://developer.inhand.com/hardware/#certifications) |

See also the [release notes on GitHub](https://github.com/inhandnet/Mo62A/releases) and the [version map](#resource-download-version-map).

For CAD previews and the production-use limits of the drawings and models, see [Mechanical](#hardware-development-mechanical--downloads).

### Release notes {#resource-download-release-notes}

Read Mo62A release notes on GitHub Releases and inspect the assets provided for the selected version. Asset completeness varies across history; confirm the image and checksum pair before downloading. This page links to the upstream notes.

- [All Mo 62A releases on GitHub](https://github.com/inhandnet/Mo62A/releases) — read the release notes and check the assets supplied for that version.
- [Latest release](https://github.com/inhandnet/Mo62A/releases/tag/V1.1.3) — the newest published release included in this website version.

### Version map {#resource-download-version-map}

Use this page as the version reference for Mo62A AI tutorials. The model compiler, board Python environment, runtime libraries and firmware have separate identities; they do not all share one version number.

!!! warning "Do not assemble the stack from unrelated releases"
    The complete deployment must use one tested compatibility baseline: x86 TIDL tools and runtime, model graph/artifacts, target runtime/provider libraries, C7x firmware and the application/vision integration. A partial update can break inference even when each package imports successfully. Keep a manifest for the whole set, not only a list of top-level Python versions. See the [upstream tracking policy](#application-development-ai-toolchain--track-upstream-without-changing-the-deployment-baseline) and [controlled upgrade sequence](#application-development-ai-toolchain--application-builds-and-upgrades).

!!! info "What was inspected"
    The read-only audit on 2026-10-21 inspected the current V1.1.0 development installation. It did not reflash the board, install packages, run TI's target updater or restart a remote processor. This board has development changes, including the video-decoder fixes described in [the first NPU demo](#getting-started-first-npu-demo--run-the-sample-video-no-camera-required). This inventory is not a pristine V1.1.0 release-image manifest or a compatibility guarantee for every later image.

A read-only recheck on 2026-10-23 confirmed the same image build field, kernel, Python module versions/providers and selected C7x firmware hash. It did not rerun model inference or replace the earlier six-file archive comparison.

#### Measured target versions {#resource-download-version-map--measured-target-versions}

| Component | Current board observation | Evidence and limits |
| --- | --- | --- |
| Image identity | V1.1.0 | `mo-version` reports build field `2026-08-19`; this is not the release publication date |
| Operating system / kernel | Debian 13 / Linux 6.12.35 | Read from the running system; not a TI EVM root filesystem |
| Board Python | 3.13.5 | `python3 --version`; distinct from the x86 compiler's Python 3.10 |
| TI ONNX Runtime, Python | 1.23.0 | Imported module exposes TI execution/compilation providers and the CPU provider |
| TI ONNX Runtime, C/C++ | 1.23.0 | Queried through `OrtGetApiBase`; the application's resolved library points to this build |
| TFLite Runtime, Python | 2.12.1 | Imported module; not the 2.12.0 wheel listed by the TI host setup |
| TVM, Python | 0.18.0 | Import verified; no new TVM inference result in this audit |
| Neo-AI DLR, Python | 1.13.0 | Import verified; separate from the TVM module and its version |
| Native TIDL-RT Python package | Not installed | `tidlruntime` module not found; native target libraries being present does not install this package |
| NumPy | 2.2.4 | Imported module; do not force TI's reference NumPy version onto this system |
| OpenCV | 4.10.0 | Python import and C++ `pkg-config` agree |
| GStreamer | 1.26.2 | Executable and development package report this version |
| TI GStreamer plugins | 0.7.0 | Version field of both `ti` and `tiovx`; not the Processor SDK or TIDL version |
| V4L2 GStreamer plugin | 1.26.2 | Development-patched build; the version string alone does not identify the decoder fixes |
| C7x firmware and target TIDL libraries | Match `11_02_17_00`, AM62A `edgeai/11_1` | Selected firmware file and five libraries match TI's exact archives by SHA-256; details below |
| Vision Apps library | Filename suffix `11.1.0` | The bytes match that TIDL patch's AM62A library archive; 11.1.0 is not the TIDL release number |
| Edge AI application/C++ SDK | Locally integrated application and static archives | No complete immutable source-revision manifest was established; do not invent one from installer defaults or library filenames |

[![Actual V1.1.0 board imports: Python 3.13.5, ONNX Runtime 1.23.0, TFLite 2.12.1, TVM 0.18.0, DLR 1.13.0 and missing tidlruntime; C library API also reports 1.23.0](images/mo62a-manual-64e38ad6a2aeee43.png)](images/mo62a-manual-64e38ad6a2aeee43.png)

The current CMake SDK file still contains an old comment naming ONNX Runtime 1.15. The resolved library and its version API report 1.23.0; the comment is not runtime evidence. Likewise, the application install scripts default to `EDGEAI_APP_STACK_11_01_00_00`, but that does not prove every installed application/plugin was built from that unmodified tag. The SDK's static archives and plugin hashes are retained in the [raw board inventory](https://developer.inhand.com/docs/downloads/ai/mo62a-v110-stack-inventory.json).

#### Host tools are a separate environment {#resource-download-version-map--host-tools-are-a-separate-environment}

| Item | Pinned host/reference value | Relationship to Mo62A |
| --- | --- | --- |
| TI base compatibility | AM62A SDK 11.01.07.05 | Compatibility baseline, not a claim that Mo OS is the unmodified SDK image |
| Model compiler repository | `edgeai-tidl-tools` tag `11_02_17_00` | Pin the repository commit recorded below |
| Compiler binary release | `11.02.17.00` | AM62A CPU tools; `version.txt` reports `REL.TIDL.11.02.17.00` and its own binary-source commit |
| x86 setup Python | 3.10 | The pinned setup script's host requirement; do not replace board Python 3.13.5 |
| TI reference runtimes | ONNX Runtime 1.23.0, TFLite 2.12.0, TVM 0.18.0 | These are not a verbatim inventory of the Debian board packages |

The inspected compiler repository commit is:

```text
d2be7203e5680298d7f54bcbd38e299d1bc22bfd
```

Its upstream is the official [TI repository](https://github.com/TexasInstruments/edgeai-tidl-tools). This is a pinned snapshot, not a floating "latest" requirement. For the measured ONNX path, the combination is TIDL `11_02_17_00`, TI ONNX Runtime 1.23.0 and the AM62A `edgeai/11_1` target firmware/libraries from that same TIDL release. The `11_1` SDK compatibility directory and Vision Apps filename `11.1.0` do not indicate an accidental mismatch with TIDL `11.02.17.00`. Verify archive provenance and hashes rather than renaming or replacing components to make their numbers look equal.

TI's [pinned compatibility table](https://github.com/TexasInstruments/edgeai-tidl-tools/blob/11_02_17_00/docs/sdk_version_compatibility_table.md) lists `11_02_17_00` as a backward-compatible patch for AM62A SDK 11.01.07.05. The [target setup script](https://github.com/TexasInstruments/edgeai-tidl-tools/blob/11_02_17_00/scripts/setup/update_target.sh) selects AM62A `edgeai/11_1` firmware/libraries and reference OSRT packages. Its Python wheels and NumPy installation steps are not instructions to overwrite this Debian/Python 3.13 integration.

The TFLite 2.12.0 versus 2.12.1 difference is real. Neither matching major/minor numbers nor a successful import proves delegate ABI compatibility or model correctness. Validate a specific TFLite model before claiming that path works. The same installation-versus-inference distinction applies to TVM and DLR. The published [ONNX Python/C++ smoke tests](#application-development-ai-inference-apis) validate only their stated models and paths.

#### Firmware and library provenance {#resource-download-version-map--firmware-and-library-provenance}

The C7x was running with firmware name `am62a-c71_0-fw`. On this installation, `/lib/firmware/am62a-c71_0-fw` resolves to `/opt/ti/firmware/am62a-c71_0-fw`. Checking only a similarly named file elsewhere could inspect the wrong image.

[![Actual GStreamer and TI plugin version fields, running C7x state, selected firmware symlink and full SHA-256 digest](images/mo62a-manual-9ae31b901127ce24.png)](images/mo62a-manual-9ae31b901127ce24.png)

The selected C7x file and these five installed libraries match the corresponding members of TI's [firmware archive](https://software-dl.ti.com/jacinto7/esd/tidl-tools/11_02_17_00/FIRMWARES/AM62A/edgeai/11_1/firmware.tar.gz) and [target-library archive](https://software-dl.ti.com/jacinto7/esd/tidl-tools/11_02_17_00/FIRMWARES/AM62A/edgeai/11_1/tidl_lib.tar.gz):

- `libtidl_onnxrt_EP.so.1.0`
- `libtidl_tfl_delegate.so.1.0`
- `libtidlrt_EP.so.1.0`
- `libvx_tidl_rt.so.1.0`
- `libtivision_apps.so.11.1.0`

Download the [six-file comparison, source URLs and complete SHA-256 hashes](https://developer.inhand.com/docs/downloads/ai/mo62a-v110-ti-binary-comparison.json). The archives were inspected on the host, not installed on the board. This comparison identifies the selected file on disk, not the resident firmware's memory bytes; it does not claim every firmware component, driver or model was validated.

#### Repeat the checks on your board {#resource-download-version-map--repeat-the-checks-on-your-board}

Run these read-only inventory commands on Mo62A, not in the x86 compiler environment:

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

Check the imported module's path as well as its version: a virtual environment or user-installed wheel can shadow the system package. Missing Python distribution metadata alone does not prove a vendor-installed module is absent. Conversely, seeing `TIDLExecutionProvider` is not proof that a particular graph is fully offloaded.

Keep the exact source revision, image hash, target-library/firmware hashes, model bundle and application configuration with deployment records. Do not upgrade or downgrade the board merely to make version strings equal. For a deliberate stack change, use [Set up the toolchain](#application-development-ai-toolchain) and repeat correctness, accuracy, stability and [performance checks](#application-development-ai-benchmarks).
