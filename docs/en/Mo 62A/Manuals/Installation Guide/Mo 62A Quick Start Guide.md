# Getting started with the Mo 62A {#getting-started}

Prepare the Mo 62A, install Mo OS, log in and run the first AI demo.

- [Preparation](#getting-started-preparation) — Mo 62A: Power, SD card, cables and optional accessories.
- [Install the OS](#getting-started-install-os) — Mo 62A: Write the Debian image to a microSD card.
- [First boot](#getting-started-first-boot) — Mo 62A: Connect the board, power on, log in and check your setup.
- [Run your first NPU demo](#getting-started-first-npu-demo) — Run IMX219 or sample-video object detection on Mo62A, choose a model and backend, and understand the HDMI results.
- [Next steps](#getting-started-next-steps) — Choose your next Mo62A task: explore AI models, develop an application, configure networking or connect hardware.

## Preparation {#getting-started-preparation}

### Required items {#getting-started-preparation--required-items}

To set up your Mo62A, prepare the following four items.

| Item | Notes |
| --- | --- |
| USB-C power supply | 5 V / 5 A recommended. Any brand meeting the board's power requirements can be used. |
| Computer | Windows, macOS or Linux, to write the SD card |
| microSD card | 32 GB or larger recommended; 16 GB minimum for Mo62A OS images, unless the selected release specifies a higher requirement. Choose a UHS-I card rated Class 10 / U1 or higher. |
| microSD card reader | A built-in slot or USB reader compatible with your card, for writing the OS image |

### Connection and access {#getting-started-preparation--connection-and-access}

Choose an access method and prepare the equipment for it. You do not need all three setups: Ethernet provides network access, debug UART provides a serial console, and a monitor with a keyboard and mouse provides local desktop access.

| Method | Notes |
| --- | --- |
| Ethernet | An Ethernet cable and a network connection between your computer and Mo62A, for remote access such as SSH once networking is configured |
| Debug UART | A compatible USB-to-UART adapter cable for the board's debug connector, plus a serial terminal on your computer. For wiring and settings, see “[Serial console](https://developer.inhand.com/docs/mo-62a/low-level-development/serial-console/)”. |
| Local desktop | A micro HDMI-to-HDMI cable, an HDMI monitor or TV, and a USB keyboard and mouse |

### Optional accessories {#getting-started-preparation--optional-accessories}

Prepare these accessories only if you need their functions.

| Item | Notes |
| --- | --- |
| Cooling fan | A compatible 4-pin, 5 V PWM fan for additional cooling |
| RTC backup battery | A compatible battery for retaining the real-time clock while the board is powered off |
| Headphones / headset | The 3.5 mm audio jack supports audio output and microphone input. Use a compatible headset with a microphone for both. |
| CSI camera | A compatible MIPI CSI-2 camera, such as IMX219, with a suitable ribbon cable for camera and AI examples |
| Wi-Fi antenna | A compatible antenna with a U.FL connector, for Wi-Fi use |

### Choosing a microSD card {#getting-started-preparation--choosing-a-microsd-card}

Use a **32 GB or larger** microSD card to leave room for system updates, applications, AI models and your own files. No particular brand is required.

A **16 GB** card is the minimum capacity for Mo62A OS images unless the selected release specifies a higher requirement. Image sizes can change between releases, so check the requirements for the version you download. The card must hold the entire uncompressed image, not just the downloaded `.xz` or `.zip` file. Card capacities use decimal GB; image sizes may use binary GiB.

For general use, we recommend a **UHS-I** card rated **Class 10 / U1 or higher**. UHS-I identifies the bus interface; Class 10 and U1 identify speed classes, not card capacity. These are selection recommendations, not a guarantee of a particular transfer speed on Mo62A. See the [SD Association's speed-class guide](https://www.sdcard.org/developers/sd-standard-overview/speed-class/) for the markings used on cards.

An **A1-rated** card is a useful choice for an OS and applications because its rating includes random-access performance. A2 is not required; its additional performance depends on host support, so an A2 label alone does not guarantee better performance on Mo62A. See [Application Performance Class](https://www.sdcard.org/developers/sd-standard-overview/application-performance-class/).

Prepare a compatible microSD card reader for your computer. Back up any files you need from the card: writing the OS image replaces its partition table and erases existing data. You do not need to format the card manually before writing the complete image. Follow [Install the OS](#getting-started-install-os) for the installation steps.

## Install the OS {#getting-started-install-os}

Mo boards boot from a microSD card. You write the OS image to the card on your computer, then put the card in the board.

!!! warning "warning"
    Writing the image erases everything on the card.

### 1. Download the image {#getting-started-install-os--1-download-the-image}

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

### 2. Write the image with Armbian Imager {#getting-started-install-os--2-write-the-image-with-armbian-imager}

The steps below use Armbian Imager. Other image writers, such as [balenaEtcher](https://etcher.balena.io/), also work.

1. Download and install [Armbian Imager](https://imager.armbian.com/) (choose the version for your operating system: Windows, macOS or Linux).

    [![Downloading and installing Armbian Imager on Windows](images/mo62a-quick-1e036888a2c2ef71.gif)](images/mo62a-quick-aeeb12a93904a279.png)

2. Click **Use Custom Image**, select the downloaded OS image, then click **Open**.

    [![Armbian Imager: click Use Custom Image, select the Mo62A OS image, and click Open](images/mo62a-quick-9661cf5c48fb7567.gif)](images/mo62a-quick-af32bb451f3ab2bf.png)

3. Insert the microSD card into a card reader and connect the reader to your computer. In **Storage**, select your microSD card. Check the device name and capacity to make sure you choose the correct card.

    [![Armbian Imager: select the microSD card and review Confirm Selection](images/mo62a-quick-70563c6fc88b27bf.gif)](images/mo62a-quick-b29ce975e07b35c7.png)

4. Click **Erase & Flash**. Keep the card reader connected while the image is decompressed, written and verified. When **Flash complete!** appears, click **Done**.

    [![Armbian Imager: write and verify the microSD card, then click Done](images/mo62a-quick-d4dd13cee1c699e3.gif)](images/mo62a-quick-8f0d1a546499ae01.png)

5. Remove the card safely.

### 3. Pre-configure the board {#getting-started-install-os--3-pre-configure-the-board}

From V1.1.3 the image has no default password. Set the password for your login account in `sysconfig.txt` before the first boot. You can set the host name, Wi-Fi and other options in the same file.

!!! warning "Set a password or use the serial console"
    If `user_password` is not set, the first boot stops before the network starts and asks for a password on the [debug serial console](https://developer.inhand.com/docs/mo-62a/low-level-development/serial-console/) (115200 baud, 8N1). SSH and the HDMI display cannot be used for this step, so without a USB-to-UART adapter the board cannot finish its first boot.

1. Open the microSD card's **BOOT** drive on your computer after writing the image. If you have already ejected the card reader, reconnect it. Do not power on the board yet.

    ![Windows File Explorer showing sysconfig.txt selected on the BOOT drive](images/mo62a-quick-2629867c51319014.png)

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

    If you use Ethernet with DHCP, no network settings need to be changed in this file. To log in with an SSH key, put one complete OpenSSH public key line in `user_ssh_key`; URLs are not accepted. For a static Ethernet IP address, timezone and other options, see the [sysconfig.txt reference](https://developer.inhand.com/docs/mo-62a/system-configuration/sysconfig-reference/).

3. Save the file as UTF-8 plain text without a BOM, keeping the name `sysconfig.txt` (not `sysconfig.txt.txt`). Safely eject the microSD card, then insert it into Mo62A and follow [First boot](#getting-started-first-boot) to connect and power on the board.

On the first boot the board sets the password, removes it from `sysconfig.txt`, creates its own SSH host keys and restarts. The network starts only after this restart; the board then applies the remaining settings and deletes `sysconfig.txt`. The file is not read on later boots. After logging in, check that your settings have taken effect; the file being deleted does not confirm that every setting was applied successfully.

To create an image from source, see [Build from source](https://developer.inhand.com/docs/mo-62a/low-level-development/build-from-source/).

## First boot {#getting-started-first-boot}

Before you begin, follow [Install the OS](#getting-started-install-os) to write the image to a microSD card. From V1.1.3 there is no default password: set yours in `sysconfig.txt` before powering on, as described in [Pre-configure the board](#getting-started-install-os--3-pre-configure-the-board), or connect the serial console to set it during the first boot.

### 1. Connect the board {#getting-started-first-boot--1-connect-the-board}

Keep the USB-C power supply disconnected while inserting the card and connecting accessories.

1. Insert the microSD card containing the OS image into Mo62A.
2. Prepare one of the access methods below. You do not need all three.

| Access method | What to connect |
| --- | --- |
| Ethernet / SSH | Connect Mo62A to a router or switch on the same network as your computer. For the simplest setup, use a network with DHCP. If you already configured Wi-Fi in `sysconfig.txt`, you can use that network instead; attach a compatible Wi-Fi antenna before powering on. |
| Local desktop | Connect a micro HDMI-to-HDMI cable and an HDMI monitor or TV, plus a USB keyboard and mouse. Select the corresponding HDMI input on the display. |
| Serial console | Connect a compatible USB-to-UART adapter to the board's debug UART and your computer. See [Serial console](https://developer.inhand.com/docs/mo-62a/low-level-development/serial-console/) for connection details. |

The animation shows the connections for all three access methods. Use the accessories for your chosen method, and connect USB-C power last.

[![Mo62A connection sequence: microSD card, Micro HDMI, debug UART, Ethernet, USB keyboard, USB mouse, then USB-C power](images/mo62a-quick-5d3db84e244846ee.gif)](images/mo62a-quick-827c7c9487263b1c.png)

A camera and other optional peripherals are not required for the first boot. See [Preparation](#getting-started-preparation) for power and accessory requirements.

### 2. Power on and wait {#getting-started-first-boot--2-power-on-and-wait}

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

### 3. Log in {#getting-started-first-boot--3-log-in}

Use the username from `sysconfig.txt` (`debian` if you did not change it) and the password you set during the first boot. The username `alice` in the previous page is an example, not a required account name.

Choose one of the three methods below. They all give you access to the same system; you do not need to log in through all three. Select a screenshot to open it at full size.

!!! note "Failed logins"
    Five wrong passwords within 15 minutes lock password login for that account for 10 minutes; login with an SSH key keeps working. See [Users & security settings](https://developer.inhand.com/docs/mo-62a/mo-os/users-and-security/#password-rules-and-lockout) for the password rules and how an administrator can unlock an account.

#### SSH {#getting-started-first-boot--ssh}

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

[![Authenticated SSH terminal on Mo62A showing a pseudo-terminal, kernel version and Debian OS release](images/mo62a-quick-f002c2ea1b838401.png)](images/mo62a-quick-f002c2ea1b838401.png)

If the connection fails, use the message to choose the next check:

| Message | What to check |
| --- | --- |
| Could not resolve hostname | Try the board's IP address and verify its current hostname from the desktop or serial console. |
| Connection timed out or No route to host | Check the Ethernet link, address and network connection between your computer and the board. |
| Connection refused | Confirm the address belongs to your board, then check `systemctl status ssh` from the desktop or serial console. |
| Permission denied | Check the username and password you set, or the SSH key used by your computer. After five wrong passwords, password login stays locked for 10 minutes. |

When you have finished, type `exit` to return to your computer's terminal. This closes the SSH session without shutting down Mo62A.

For direct Ethernet connections and more about hostname discovery, see [Network](https://developer.inhand.com/docs/mo-62a/mo-os/network/).

#### Local desktop {#getting-started-first-boot--local-desktop}

With the monitor, keyboard and mouse connected, select the monitor's HDMI input and wait for the graphical login screen. If your image logs in automatically, continue from the desktop.

Enter your configured username in the first field, enter your password in the password field, and select **Log In**. Check the keyboard layout and Caps Lock if authentication fails.

[![Mo62A HDMI login screen with empty username and password fields and a Log In button](images/mo62a-quick-0b9e19c6b283fe37.png)](images/mo62a-quick-0b9e19c6b283fe37.png)

After login, the XFCE desktop appears. Open **Applications → Terminal Emulator**, or use the terminal icon in the bottom panel. You can run `tty`, `uname -r` and `cat /etc/os-release` here, just as in an SSH session.

[![Mo62A XFCE desktop on HDMI with a local terminal showing the running kernel and Debian OS release](images/mo62a-quick-8dcb6eb25ff79a74.png)](images/mo62a-quick-8dcb6eb25ff79a74.png)

If the display stays blank, check the selected HDMI input and cable connection.

#### Serial console {#getting-started-first-boot--serial-console}

Connect the debug UART adapter to your computer. This method does not require an Ethernet connection or an HDMI display. For wiring and adapter requirements, see [Serial console](https://developer.inhand.com/docs/mo-62a/low-level-development/serial-console/).

Find the port assigned to the adapter: on Linux, check `/dev/serial/by-id/` or `/dev/ttyUSB*`; on Windows, check **Device Manager → Ports (COM & LPT)**. Open that port in your serial terminal with **115200 baud, 8 data bits, no parity, 1 stop bit, and no flow control**. Disable both hardware (RTS/CTS) and software (XON/XOFF) flow control.

For example, on a Linux computer with `minicom` installed:

```bash
minicom -D /dev/ttyUSB0 -b 115200 -8
```

Replace `/dev/ttyUSB0` with your adapter's actual device path. In minicom, press **Ctrl+A**, then **O**, open **Serial port setup**, and verify that **Hardware Flow Control** and **Software Flow Control** are both **No** before returning to the terminal.

On the first boot without `user_password` in `sysconfig.txt`, the password prompt described in [Power on and wait](#getting-started-first-boot--2-power-on-and-wait) appears here instead of `login:`. Press **Enter** if the board has already booted and the terminal is blank. At `login:`, enter your configured username; at `Password:`, enter your password. Password characters are not displayed. After the shell prompt appears, run `tty` to confirm the board-side console; this image uses `/dev/ttyS2`.

[![Live Debug UART session using ttyUSB0 at 115200 baud, 8N1 and no flow control, with the board reporting ttyS2](images/mo62a-quick-2e98bca57b8eb44c.png)](images/mo62a-quick-2e98bca57b8eb44c.png)

Unreadable characters usually indicate incorrect serial settings. If there is no response, check the selected port, flow control and wiring. Close other applications using the same serial port. On Linux, a permission error means your account needs access to the adapter device, commonly through the `dialout` group.

When finished, type `exit` to log out of the board. In minicom, press **Ctrl+A**, then **X**, and confirm to close the terminal and release the port.

### 4. Check your setup {#getting-started-first-boot--4-check-your-setup}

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

[![Mo62A storage check showing a 29.7G microSD card, BOOT and swap partitions, and an expanded root filesystem](images/mo62a-quick-32e16aefad352e58.png)](images/mo62a-quick-32e16aefad352e58.png)

This example uses a nominal 32 GB microSD card. The card appears as about `29.7G`, while `df -h /` reports about `25G` for the root filesystem. BOOT, swap and filesystem overhead account for the difference. Your values depend on the card and image layout; compare the root filesystem with its partition, not with the compressed download size or the card's full advertised capacity.

The firmware deletes `sysconfig.txt` from the BOOT partition after processing it. Neither the file disappearing nor the green LED blinking confirms that every setup step succeeded; check the results above. If setup does not complete or a setting has not taken effect, inspect `/var/log/mo-62a-firstboot-install.log` and `/var/log/mo-62a-auto-config.log` on the board.

For Ethernet settings, Wi-Fi setup or Bluetooth / BLE, continue to [Network](https://developer.inhand.com/docs/mo-62a/mo-os/network/). That page covers the shared CON1 antenna connection, command-line and desktop configuration, and connection checks.

Next: [Run your first NPU demo](#getting-started-first-npu-demo).

## Run your first NPU demo {#getting-started-first-npu-demo}

Run live object detection with the pre-installed `edgeai-demo` launcher. An IMX219 camera supplies the video, a compiled YOLOX model detects common objects, and HDMI shows the annotated image and performance graphs. You do not need to train a model or install an AI development environment for this demo.

You can also [run the supplied sample videos](#getting-started-first-npu-demo--run-the-sample-video-no-camera-required) without a camera. Both paths run inference **on Mo62A**. The result screenshots and recording on this page use the video-file path; the camera connection and menu instructions are shown separately.

Mo62A's AI accelerator is the **C7x DSP with a Matrix Multiply Accelerator (MMA)**, TI's deep-learning accelerator. TIDL runs supported model operations on this hardware. Python and C/C++ are two application backends; choosing Python does not mean inference runs only on the CPU.

This page covers connecting the camera and running the first AI demonstration. For Bayer/NV12 formats, media topology, ISP tuning files and camera-to-JPEG development without inference, use [Camera & video](https://developer.inhand.com/docs/mo-62a/application-development/camera-and-video/). For the software stack and model development, continue to [AI development](https://developer.inhand.com/docs/mo-62a/application-development/ai/).

| Your starting point | Follow this path |
| --- | --- |
| IMX219 connected, ready to show a live scene | Start with [camera connection](#getting-started-first-npu-demo--1-connect-the-imx219-camera), then initialize and choose the model. |
| No camera, or a repeatable demonstration | Go directly to [sample-video setup](#getting-started-first-npu-demo--run-the-sample-video-no-camera-required). |
| Want to inspect the results first | Open the [scene recordings](#getting-started-first-npu-demo--actual-video-file-demonstration), then compare C/C++ and Python below them. |

### Before you start {#getting-started-first-npu-demo--before-you-start}

Complete [First boot](#getting-started-first-boot), then have the following ready:

- A Mo62A installation that includes `edgeai-demo`, the compatible TIDL runtime and `/opt/model_zoo/`. This walkthrough used a V1.1.0 development installation; a version label alone does not establish the same software or video-decoder fixes.
- For live capture: a supported IMX219 CSI camera and a ribbon cable compatible with both connectors. These are not needed for the sample-video path.
- An HDMI monitor connected to the board and powered on. The launcher uses a 1920 × 1080 output canvas.
- An SSH or debug UART session to control the demo independently of HDMI.
- For live capture: a well-lit scene containing recognizable objects, such as a cup, bottle, keyboard or mouse. Remove any lens cover and keep the lens clear.

The current test board reports TI ONNX Runtime 1.23.0, GStreamer 1.26.2 and TI GStreamer plugins 0.7.0. See the [measured AI stack version map](https://developer.inhand.com/docs/mo-62a/resource-download/version-map/) for firmware/library hashes and the distinction between this development installation and a pristine release image. Do not install the x86 compiler environment on the board to run this demo.

!!! note "Save your desktop work"
    The demo uses HDMI directly and stops LightDM to release the display. This ends the current graphical desktop session. Save open work before starting, and run the commands below from SSH or debug UART. When the demo finishes, LightDM restarts and you may need to log into the desktop again.

### 1. Connect the IMX219 camera {#getting-started-first-npu-demo--1-connect-the-imx219-camera}

If the board is running, shut it down with `sudo poweroff`, wait for shutdown to finish and disconnect USB-C power. Do not connect or remove the CSI ribbon while the board is powered.

1. Find the **CSI** connector beside the audio jack and Ethernet port. Gently lift its locking bar; do not pull the connector body off the board.
2. Insert the ribbon squarely into the connector, with the exposed contacts facing the board, as required by the connector shown here. Check the orientation at each end of your particular cable; its backing color alone does not identify the contact side.
3. Close the locking bar evenly. The ribbon should remain straight at the socket and should not pull free. Check the camera-end connector too.
4. Position the camera so its lens faces your test objects. Route the ribbon without a sharp crease or strain, then reconnect HDMI and power.

The animation isolates the camera connection and omits other cables. The ribbon is straightened for visibility; allow clearance above nearby connectors when routing the actual cable.

[![Fixed Mo62A board showing the CSI latch opening, the IMX219 ribbon being inserted and the latch closing](images/mo62a-quick-3141305f7743aaed.gif)](images/mo62a-quick-a3e53ba5194a5b31.png)

### 2. Initialize and check the camera {#getting-started-first-npu-demo--2-initialize-and-check-the-camera}

After the board boots, log in through SSH or debug UART and run:

```bash
sudo init-imx219
```

This configures the IMX219 media pipeline, creates stable camera device links and writes the active camera configuration used by the launcher. Run it after boot before your first CSI demo; connecting the cable alone does not perform this initialization.

[![Actual IMX219 initialization detecting the sensor, configuring 1920 by 1080 RGGB capture and creating stable device links](images/mo62a-quick-136f5a374d999427.png)](images/mo62a-quick-136f5a374d999427.png)

Check what the launcher will use:

```bash
edgeai-demo status
```

For this camera, look for `CAMERA_ID=imx219`, `VIDEO=/dev/video-imx219-cam0` and `SUBDEV=/dev/v4l-imx219-subdev0`. The numbered nodes behind those links may differ between images. The status command reports configuration and discovered devices; the live image in step 4 confirms that useful camera frames reach the display.

[![edgeai-demo status showing the initialized IMX219 CSI configuration and no attached USB camera](images/mo62a-quick-2116c17582258da5.png)](images/mo62a-quick-2116c17582258da5.png)

The camera display name can vary between image revisions. Check `CAMERA_ID=imx219`, the device aliases and capture format rather than relying on the descriptive name alone.

### 3. Choose a camera, model and backend {#getting-started-first-npu-demo--3-choose-a-camera-model-and-backend}

Start the interactive launcher:

```bash
edgeai-demo
```

**Choose the camera.** Enter `1` for **CSI (IMX219)**, or press Enter to accept that default. If it says the CSI camera is not initialized, cancel with Ctrl+C and complete step 2.

[![edgeai-demo camera menu offering CSI IMX219 and USB, with CSI as the default](images/mo62a-quick-f87ada89d7974cb5.png)](images/mo62a-quick-f87ada89d7974cb5.png)

**Choose the model.** For a first demonstration, select `ONR-OD-8220-yolox-s-lite-mmdet-coco-640x640`, the COCO general-object detector used in this walkthrough. Choose the `coco` variant, not the similarly named `widerface` model. It is number `3` in the image shown below. Check the displayed name before entering a number: indexes can change when the installed model set changes. Pressing Enter without a model selection cancels the launcher.

[![Actual installed models grouped by detection, segmentation, classification and pose, with YOLOX-S-Lite (8220) at index 3](images/mo62a-quick-6aca1291fa0af8dc.png)](images/mo62a-quick-6aca1291fa0af8dc.png)

**Choose the backend.** Enter `2` for **C/C++** to follow the main demonstration, or enter `1` / press Enter for **Python**. Both use the model's TIDL artifacts for acceleration. The application pipeline and post-processing implementation differ, so their overall frame rates need not be identical.

[![edgeai-demo backend selection after choosing YOLOX-S-Lite (8220), offering Python and C/C++](images/mo62a-quick-dd1e470a7b9c440a.png)](images/mo62a-quick-dd1e470a7b9c440a.png)

Authenticate if `sudo` requests your board login password. The launcher prints the selected camera, model and backend, stops the desktop, resets C7x and reinitializes the CSI camera before starting inference. Allow a few seconds for this transition; do not start a second demo at the same time.

#### Run the same selection directly {#getting-started-first-npu-demo--run-the-same-selection-directly}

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

### Run the sample video (no camera required) {#getting-started-first-npu-demo--run-the-sample-video-no-camera-required}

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

### 4. Watch and understand the results {#getting-started-first-npu-demo--4-watch-and-understand-the-results}

Look at the monitor attached to **the board's HDMI port**. The SSH terminal controls the process; it does not receive the video stream.

For the YOLOX object-detection example, move a recognizable object into view. The live image should update, with boxes and category labels appearing when the model detects an object. This model recognizes COCO categories, not arbitrary products or every object in a scene. A missing box alone does not indicate an accelerator failure: check lighting, distance, framing and the model's supported classes.

#### Actual video-file demonstration {#getting-started-first-npu-demo--actual-video-file-demonstration}

Choose a scene or backend below. Every clip is a recording of **actual Mo62A HDMI output**, including the model's boxes and performance overlay. The additional scenes exercise people, overlapping objects and an animal in a different pose; this is object detection, not person identification, tracking or counting.

The recordings are about 12 seconds long, silent and sampled at approximately 8 fps. Frames are buffered on the board and transferred afterward. Sampling still adds CPU work: the video frame rate and overlay readings during recording are **not** the controlled comparison below. Playbacks from separate runs need not show the same input frame at the same playback time.

- **Road / C++** · [Download the C++ road recording](https://developer.inhand.com/docs/img/getting-started/mo62a-npu-video-result.mp4)
- **Road / Python** · [Download the Python road recording](https://developer.inhand.com/docs/img/getting-started/mo62a-npu-road-python.mp4)
- **People / C++** · [Download the pedestrian recording](https://developer.inhand.com/docs/img/getting-started/mo62a-npu-people-cpp.mp4)
- **Pet / C++** · [Download the pet recording](https://developer.inhand.com/docs/img/getting-started/mo62a-npu-pet-cpp.mp4)

[![Road traffic detection on Mo62A using the C++ backend](images/mo62a-quick-769d4f8b1cdbb0e6.png)](https://developer.inhand.com/docs/img/getting-started/mo62a-npu-video-result.mp4)

#### Try the other scenes on your board {#getting-started-first-npu-demo--try-the-other-scenes-on-your-board}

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

#### C/C++ and Python: same model, same video {#getting-started-first-npu-demo--cc-and-python-same-model-same-video}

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

#### Inspect the full-resolution results {#getting-started-first-npu-demo--inspect-the-full-resolution-results}

The full-resolution C/C++ screenshot shows the selected 8220 model, real vehicle detections and accelerator activity. Before recording, this run showed approximately **22 FPS**, **30% MPU** and **86% C7x**. These are readings from one test, not guaranteed performance figures.

[![Actual Mo62A C/C++ HDMI output running YOLOX-S-Lite 8220 with hardware-decoded road video, vehicle boxes and performance graphs](images/mo62a-quick-769d4f8b1cdbb0e6.png)](images/mo62a-quick-769d4f8b1cdbb0e6.png)

The Python backend also runs the same model and video on the accelerator. Its application scheduling and post-processing differ, so overall throughput and utilization can differ. This screenshot is from a separate run and moment; it is not a frame-by-frame accuracy comparison. Category labels are predictions and can be incorrect.

[![Actual Mo62A Python HDMI output detecting vehicles with YOLOX-S-Lite 8220 and hardware H.264 decoding](images/mo62a-quick-c2226cc4fd26db18.png)](images/mo62a-quick-c2226cc4fd26db18.png)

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

#### Confirm hardware acceleration {#getting-started-first-npu-demo--confirm-hardware-acceleration}

At startup, ONNX models print the number of operations assigned to TIDL. In the tested YOLOX-S-Lite (8220) run, both backends reported:

```text
Final number of subgraphs created are : 1, - Offloaded Nodes - 329, Total Nodes - 329
```

This means all 329 model nodes were assigned to the TIDL execution provider in that run. It does not mean the entire camera-to-display application runs on C7x. Combine the startup report with the updating video and `c7x_1` activity when checking the result. Different models can have different offload counts.

#### Why file input and CSI input can have different CPU loads {#getting-started-first-npu-demo--why-file-input-and-csi-input-can-have-different-cpu-loads}

An IMX219 supplies raw Bayer frames to the CSI receiver; the TI ISP and scaler handle much of the image preparation. An H.264 file first needs decoding. With `avdec_h264`, the CPU performs that decoding; with `v4l2h264dec`, the VPU performs it. Both paths still use the CPU for application work, and this hardware-decoded file path includes a copy into TI-compatible image buffers.

A high `mpu` reading therefore does not by itself mean inference fell back to the CPU. Check the decoder, the TIDL offload report and `c7x_1` activity. For a repeatable file demo, `drop: False` avoids processing excess decoded frames; a live camera can instead drop old frames to keep latency low. Compare the same model and backend, and measure without screen recording or large file transfers. A smaller model can finish quickly and show lower C7x activity even while it is accelerated.

FPS depends on the camera, model, backend, image processing, display and thermal conditions. A single demo screenshot is not a benchmark or a performance guarantee.

### 5. Stop or try another model {#getting-started-first-npu-demo--5-stop-or-try-another-model}

Press **Ctrl+C in the SSH or UART terminal that launched the demo**. Wait for cleanup and the shell prompt before starting another run. The launcher resets C7x and restarts LightDM; the HDMI display returns to the login screen or desktop.

Run `edgeai-demo` again to choose another installed model. Each task displays a different result:

| Task | What to expect |
| --- | --- |
| Object detection | Boxes and labels around supported objects. |
| Classification | Class predictions for the image, rather than object locations. |
| Semantic segmentation | Regions of the image colored by predicted class. |
| Pose estimation | Detected body keypoints or skeletons when a person is in view. |

The camera walkthrough uses YOLOX-S-Lite (8220) with IMX219; the recorded detection results use the supplied video file. Availability and behavior of other models depend on the image and model artifacts; consult [Pre-compiled models](https://developer.inhand.com/docs/mo-62a/application-development/ai/model-hub/) and [Known issues](https://developer.inhand.com/docs/mo-62a/application-development/ai/known-issues/).

#### Use a USB camera instead {#getting-started-first-npu-demo--use-a-usb-camera-instead}

A compatible UVC camera can be used in place of IMX219. It does not require `init-imx219`. Attach it, check `edgeai-demo status`, then choose **USB** in the camera menu or use `--camera usb` in the direct command. The launcher selects a capture node and prefers MJPEG, with YUYV as a fallback. Camera format and resolution support vary; the screenshots and instructions above use IMX219.

### Troubleshooting {#getting-started-first-npu-demo--troubleshooting}

| Symptom | What to check |
| --- | --- |
| `edgeai-demo` is not found | Verify that you booted the Mo62A image with the demo and model zoo installed. |
| `No IMX219 found` | Power off before checking both ribbon ends and locking bars. Verify that the image enables the IMX219 device-tree overlay. |
| CSI camera is not initialized | Run `sudo init-imx219`, then `edgeai-demo status` before starting inference. |
| Video is black or too dark | Remove the lens cover and check lighting. Use the tested [JPEG capture](https://developer.inhand.com/docs/mo-62a/application-development/camera-and-video/#capture-jpeg-frames) to separate camera issues from model issues before changing inference settings. |
| No image appears in the SSH window | Video is sent to the board's HDMI monitor. Check the cable, monitor input and display connection. |
| The desktop terminal disappears | The demo stops LightDM. Control the demo through SSH or UART instead. |
| Camera or display is busy | Stop the previous preview or demo. Do not run multiple applications using the same camera or HDMI output. |
| Model is missing or fails to load | Check `edgeai-demo list` and use an installed compiled model. Review the terminal error and model compatibility. |
| Video appears but boxes are absent | Check the model task, supported classes, lighting, focus and object size. Try a clearly visible COCO object. |
| Desktop does not return after Ctrl+C | Once the demo has stopped, run `sudo systemctl start lightdm` through SSH or UART. |

### Continue with AI development {#getting-started-first-npu-demo--continue-with-ai-development}

- [AI overview](https://developer.inhand.com/docs/mo-62a/application-development/ai/overview/): the C7x DSP and MMA, TIDL and the camera-to-inference software stack.
- [Pre-compiled models](https://developer.inhand.com/docs/mo-62a/application-development/ai/model-hub/): installed models, task types and compatibility references.
- [Camera & video](https://developer.inhand.com/docs/mo-62a/application-development/camera-and-video/): media topology, Bayer/NV12 formats, ISP tuning and verified camera-to-JPEG capture without inference.
- [AI development](https://developer.inhand.com/docs/mo-62a/application-development/ai/): the separate area for toolchain setup, model compilation, inference APIs and application development.
- [C/C++ SDK example guide](https://github.com/inhandnet/Mo62A/blob/HEAD/board-support/extra-applications/edgeai-cpp/examples/DEV_GUIDE.md): source examples, including the camera-free `hello_inference` program.

## Next steps {#getting-started-next-steps}

Getting started takes you from preparing the board to booting Mo OS and running an accelerated demo. Choose the next task that fits your project; you do not need to follow every route below.

### Choose your next task {#getting-started-next-steps--choose-your-next-task}

| I want to… | Start here |
| --- | --- |
| Explore more AI models | [Pre-compiled models](https://developer.inhand.com/docs/mo-62a/application-development/ai/model-hub/) — find installed models and task types. Return to [the demo](#getting-started-first-npu-demo--5-stop-or-try-another-model) to select another model. |
| Build an inference application | [AI development](https://developer.inhand.com/docs/mo-62a/application-development/ai/) and the SDK guide below — understand the C7x DSP, MMA and TIDL, then start from an on-board C/C++ example. |
| Use my own trained model | [Toolchain and runtime compatibility](https://developer.inhand.com/docs/mo-62a/application-development/ai/toolchain/) — match the compilation tools to the board's runtime before preparing model artifacts. |
| Improve camera input | [Camera & video](https://developer.inhand.com/docs/mo-62a/application-development/camera-and-video/) — check capture and preview separately from inference, then tune the input for your application. |
| Configure connectivity | [Network](https://developer.inhand.com/docs/mo-62a/mo-os/network/) — configure Ethernet or Wi-Fi through the terminal or desktop, or try the Bluetooth / BLE example. |
| Connect external hardware | [Hardware interfaces](https://developer.inhand.com/docs/mo-62a/hardware-development/hardware-interfaces/) — check connector pinouts, signal voltage and peripheral modes before wiring. |

### Move from the demo to your own AI application {#getting-started-next-steps--move-from-the-demo-to-your-own-ai-application}

The [first NPU demo](#getting-started-first-npu-demo) explains how to run and interpret an existing application. Model conversion, inference APIs and application design belong in [AI development](https://developer.inhand.com/docs/mo-62a/application-development/ai/).

For a concrete starting point, the image's C/C++ SDK provides examples in `/usr/share/edgeai-cpp-examples/` and an accompanying `DEV_GUIDE.md`. The maintained [SDK example guide in mo-examples](https://github.com/inhandnet/mo-examples/blob/master/products/mo62a/ai/edgeai-cpp/DEV_GUIDE.md) is currently in Chinese:

- `hello_inference` loads a compiled model, runs one inference with zero-filled input and prints the outputs. It checks the inference environment without a camera or display; it is not a real-scene accuracy test.
- `app_edgeai` provides the camera/video → inference → HDMI application and accepts YAML configurations. Use it as a starting point for a complete pipeline.

Check the [version map](https://developer.inhand.com/docs/mo-62a/resource-download/version-map/) before replacing the runtime or compiling a model. A model file alone is not a substitute for compatible TIDL artifacts. Use the inference API, model compilation and benchmark guides for each documented path. The installed example copy is part of the BSP image integration; mo-examples maintains the application-side source.

The older source SDK guide mentions ONNX Runtime 1.15; the current board's Python and C/C++ runtimes both report 1.23.0. Use [Inference APIs](https://developer.inhand.com/docs/mo-62a/application-development/ai/inference-apis/) and the measured version map for the current runtime baseline, not that older version comment.

When evaluating a change, keep the input, model and resolution fixed. Record the backend and decoder, allow warm-up and compare throughput with CPU load and accelerator activity. The demo's [C/C++ versus Python comparison](#getting-started-first-npu-demo--cc-and-python-same-model-same-video) shows one measured example; it is not a performance guarantee for other workloads.

### Keep a reproducible setup {#getting-started-next-steps--keep-a-reproducible-setup}

Record the OS image version, board revision, camera or input video, model directory and application configuration that worked. Save your configuration files and application changes before reinstalling the OS; flashing a new image erases the selected storage device.

For system configuration, continue to [Mo OS](https://developer.inhand.com/docs/mo-62a/mo-os/). For an image update, use [Install the OS](#getting-started-install-os) and read the release notes before flashing.

### Get help or improve the documentation {#getting-started-next-steps--get-help-or-improve-the-documentation}

Use the [contact page](https://developer.inhand.com/contact/) for product usage questions. Include the image version, relevant hardware, command or configuration, expected result and the smallest useful error excerpt. Remove passwords, Wi-Fi credentials, personal network details and other private information before sharing logs or screenshots.

For incorrect or missing documentation, use **Report an issue** on the affected page or [open a documentation issue](https://github.com/inhandnet/mo-docs/issues/new/choose). Include the page link and the behavior you observed.
