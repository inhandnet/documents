# Mo 68A User Manual {#mo-68a}

Everything you need for the Mo 68A: bringing the board up, setting up the OS and its peripherals, developing and deploying AI applications, building the firmware from source, integrating the board into a product, and its accessories, downloads and certifications.

- [Getting started](#getting-started) — 5 items
- [Mo OS](#mo-os) — 4 items
- [System configuration](#system-configuration) — 3 items
- [Application deployment](#application-deployment) — 1 item
- [Application development](#application-development) — 3 items
- [Hardware development](#hardware-development) — 6 items
- [Compliance](#compliance) — 4 items
- [Low-level development](#low-level-development) — 2 items
- [Accessories](#accessories) — 2 items
- [FAQ](#faq) — 1 item
- [Resource download](#resource-download) — 2 items

## Getting started with the Mo 68A {#getting-started}

From unboxing the Mo 68A to your first AI inference in about 10 minutes.

- [Preparation](#getting-started-preparation) — Mo 68A: Power, required cooling, SD card, access options and optional accessories.
- [Install the OS](#getting-started-install-os) — Mo 68A: Write the Debian image to a microSD card.
- [First boot](#getting-started-first-boot) — Mo 68A: Finish the Armbian setup and connect over SSH.
- [Run your first NPU demo](#getting-started-first-npu-demo) — Mo 68A: Run the TIDL example models on the C7x-MMA.
- [Next steps](#getting-started-next-steps) — Mo 68A: Where to go once the board is up.

### Preparation {#getting-started-preparation}

Mo 68A boots from a microSD card. Decide how you will reach the board for its first login, then gather the items for that choice.

#### Choose your use case {#getting-started-preparation--choose-your-use-case}

First-login setup runs once, on the console you are connected to — unless an Armbian Imager first-boot profile already answered it when you wrote the card.

| Use case | What you connect | Where you run first-login setup |
| --- | --- | --- |
| <strong>Desktop</strong> | Monitor, USB keyboard and mouse | On the board's own screen |
| <strong>Headless</strong> | USB-to-UART adapter to your computer | In a serial terminal on your computer |

Either way, SSH is enabled by default once the board is on the network.

#### Required items {#getting-started-preparation--required-items}

| Item | Specification | Required for |
| --- | --- | --- |
| Computer | Windows, macOS or Linux | Both |
| microSD card | 16 GB or larger, Class 10 / UHS-I | Both |
| microSD card reader | USB 3.0 recommended | Both |
| USB-C power adapter | 5 V / 5 A | Both |
| PWM fan | 5 V, 4-pin, with TACH feedback; plugs into header J7 | Both |
| Ethernet cable | RJ45 | Both |
| Monitor and cable | See [Display options](#getting-started-preparation--display-options) | Desktop |
| USB keyboard and mouse | — | Desktop |
| USB-to-UART adapter | 3.3 V logic | Headless; optional for debug |

!!! warning "warning"

    Mo 68A requires active cooling — run it with the fan fitted, every time. The fan plugs into <strong>J7</strong>, the 4-pin fan header (5 V / PWM / GND / TACH). Whether a fan is included depends on your order, so check before you power the board on.

#### Display options {#getting-started-preparation--display-options}

Mini DisplayPort (J9) carries a DP signal only, so the cable you buy depends on the input your monitor has.

| Monitor input | What to use |
| --- | --- |
| DisplayPort | A Mini DP-to-DP cable |
| HDMI | An <strong>active</strong> Mini DP-to-HDMI adapter, with a built-in DP-to-HDMI conversion chip |

!!! note "note"

    A passive Mini DP-to-HDMI adapter does not work on Mo 68A. If an HDMI monitor stays dark, check this first.

#### Choosing a microSD card {#getting-started-preparation--choosing-a-microsd-card}

<strong>16 GB</strong> is the minimum, rated <strong>Class 10 / UHS-I</strong>. A larger card leaves room for updates, AI models and your own data. Writing the image erases the card, so copy off anything you want to keep.

#### Preparing the serial console {#getting-started-preparation--preparing-the-serial-console}

For a headless setup, install a serial terminal before you power the board on, so that you capture the whole boot log.

<strong>Port settings:</strong> 115200 baud, 8 data bits, no parity, 1 stop bit, no flow control.

```bash
# Linux
minicom -D /dev/ttyUSB0 -b 115200

# macOS
screen /dev/cu.usbserial-* 115200
```

The device paths are examples; use the one your system assigns. On Windows, use PuTTY or Tera Term and select the adapter's COM port.

#### Optional accessories {#getting-started-preparation--optional-accessories}

Prepare these only if you need them.

| Accessory | Specification | What it is for |
| --- | --- | --- |
| RTC battery | CR2032, 2-pin JST SH plug, 1.0 mm pitch | Keeps the clock while the board is powered off |
| Camera module | MIPI CSI-2, such as IMX219 | The camera and AI examples |
| USB Wi-Fi adapter | Wi-Fi 6, MediaTek MT7921AU chipset | Wireless networking without an Ethernet cable |

##### PCIe expansion {#getting-started-preparation--pcie-expansion}

PCIe reaches the board through J10, an FPC connector, so each device also needs a breakout board.

| Accessory | Specification | What it is for |
| --- | --- | --- |
| PCIe M.2 breakout board | Connects to J10 by FPC cable | Carries the M.2 card |
| NVMe SSD | M.2, PCIe Gen3 x1 | Storage beyond the microSD card |
| Wi-Fi 6E card | M.2 2230 A+E key, such as Intel AX210, plus two antennas | Wireless networking over PCIe |

PCIe is off by default, and turning it on means giving up Mini DisplayPort or USB 3.0. [SerDes](#system-configuration-serdes) covers the three combinations and how to switch between them.

[Accessories](#accessories) lists the part InHand tested for each item here and above.

### Install the OS {#getting-started-install-os}

Mo boards boot from a microSD card. You write the OS image to the card on your computer, then put the card in the board.

!!! warning "warning"

    Writing the image erases everything on the card.

#### 1. Download the image {#getting-started-install-os--1-download-the-image}

Get the latest image from the [InHand Resource Center](https://www.inhand.com/en/resources-center/#/IndustrialDigitalization/AISingleBoardComputer/MO68A).

Check the download before you write it. Print its SHA-256. This example uses firmware V1.1.0:

```bash
sha256sum Armbian-Mo68A_1.1.0_Mo68a_trixie_vendor_6.12.35_xfce_desktop.img.xz
```

It must match the SHA-256 published for that release on [Software](https://developer.inhand.com/software/#mo-68a-images), under <strong>File details and verification</strong>. If it does not, the download is incomplete or damaged — download it again.

#### 2. Write the image with Armbian Imager {#getting-started-install-os--2-write-the-image-with-armbian-imager}

1. Download and install [Armbian Imager](https://imager.armbian.com/) (choose the version for your operating system: Windows, macOS or Linux).

    ![Downloading and installing Armbian Imager on Windows](images/mo68a-manual-c50298bbf52a826a.gif)

2. Click <strong>Use Custom Image</strong>, select the downloaded OS image, then click <strong>Open</strong>.

    ![Armbian Imager: click Use Custom Image, select the Mo 68A OS image, and click Open](images/mo68a-manual-1b02d6357917477e.gif)

3. Insert the microSD card into a card reader and connect the reader to your computer. In <strong>Storage</strong>, select your microSD card. Check the device name and capacity to make sure you choose the correct card.

    ![Armbian Imager: select the microSD card, review Confirm Selection and pick an Autoconfig profile](images/mo68a-manual-7b5ebb86ac132767.gif)

    The summary ends with an <strong>Autoconfig profile</strong> row. The menu holds two values, <strong>None</strong> or one of your own first-boot profiles, plus <strong>New profile</strong> to create a new profile:

    - <strong>None</strong> — you answer the whole first-login setup on the board.

    - <strong>A profile</strong> — Imager writes its answers onto the card, and the first-login setup only asks for what the profile leaves out. One that answers the root password, the whole user account, the locale and the timezone skips the first-login setup completely: the board comes straight up on the desktop.

    - <strong>New profile</strong> — a guided setup covering:

        - Root password
        - User account — name, full name, password, login shell
        - Locale and timezone
        - Network — Ethernet or Wi-Fi, DHCP or a fixed address
        - SSH keys — from a GitHub or GitLab account, or a link

        Imager keeps the profile for the next card.

    [First boot](#getting-started-first-boot) covers both cases.

4. Click <strong>Erase &amp; Flash</strong>. Keep the card reader connected while the image is decompressed, written and verified. When <strong>Flash complete!</strong> appears, click <strong>Done</strong>.

    ![Armbian Imager: write and verify the microSD card, then click Done](images/mo68a-manual-37cfa4a1f58a4c15.gif)

5. Remove the card safely.

With the card written, continue at [First boot](#getting-started-first-boot) — connect the board, power it on and finish the setup.

To create an image from source, see [Build from source](#low-level-development-build-from-source).

### First boot {#getting-started-first-boot}

With the image written, choose how you will run the board, connect it, power it on and finish the setup — from the Armbian Imager first-boot profile on the card, or by hand at the first login.

#### 1. Choose your use case {#getting-started-first-boot--1-choose-your-use-case}

The board can run as a desktop computer or a headless computer. That choice decides what you connect, where you finish the setup and how you use the board afterwards.

##### Run as a desktop computer {#getting-started-first-boot--run-as-a-desktop-computer}

- <strong>Connect</strong> a monitor, a keyboard, a mouse and an Ethernet cable; optionally a USB-to-UART adapter to watch the boot log.
- <strong>Finish the setup</strong> at the board's own console — skipped if the card carries a complete first-boot profile.
- <strong>Work</strong> in its Xfce desktop environment.

##### Run as a headless computer {#getting-started-first-boot--run-as-a-headless-computer}

- <strong>Connect</strong> a USB-to-UART adapter and an Ethernet cable.
- <strong>Finish the setup</strong> over the serial console — skipped if the card carries a complete first-boot profile.
- <strong>Access</strong> the board over SSH from another computer.

#### 2. Connect the board {#getting-started-first-boot--2-connect-the-board}

Connect everything before power — plugging a peripheral into a powered board can damage the board or the peripheral.

![Mo 68A board from above with every connector labelled by its reference designator: J7 fan, J23 microSD, J9 mini DisplayPort, J2 and J3 USB, J1 Ethernet, J6 debug UART, J5 USB-C power](images/mo68a-manual-6e982a39e3500686.webp)

| Order | What | Where |
| --- | --- | --- |
| 1 | Fan | J7 |
| 2 | microSD card | J23, pushed until it clicks |
| 3 | Monitor cable | J9 <em>(desktop)</em> |
| 4 | USB keyboard and mouse | J2 or J3 <em>(desktop)</em> |
| 5 | Ethernet cable | J1 |
| 6 | USB-to-UART adapter | J6 <em>(headless; optional on a desktop)</em> |
| 7 | USB-C power adapter | J5 |

With the Ethernet cable connected before power, the setup can offer a timezone and locale based on your location, and the board has an address ready for [Connect over SSH](#getting-started-first-boot--5-connect-over-ssh).

If you connected the adapter, open the serial terminal before power too, or the early boot log is gone by the time the port opens; see [Serial console](#low-level-development-serial-console) for the settings.

#### 3. Power on {#getting-started-first-boot--3-power-on}

Plug the adapter into J5, then into mains. The LED (D1) turns red immediately and goes solid green once the system is ready.

#### 4. Finish the setup {#getting-started-first-boot--4-finish-the-setup}

##### With a complete first-boot profile, there is no setup to do {#getting-started-first-boot--with-a-complete-first-boot-profile-there-is-no-setup-to-do}

A profile that carries the root password, the user account, the locale and the timezone completes the setup on its own, and the board is ready to use.

As a desktop computer the board comes straight up on the Xfce desktop.

As a headless computer it comes up at a root shell on the serial console, with SSH ready — continue at [Connect over SSH](#getting-started-first-boot--5-connect-over-ssh) with the account from the profile.

##### Without a profile, you answer the setup at the first login {#getting-started-first-boot--without-a-profile-you-answer-the-setup-at-the-first-login}

On the first boot the console logs in as `root` by itself and Armbian's setup runs straight away. The keyboard is a QWERTY layout at this stage. The setup asks you to:

1. Set a new root password. For Armbian's published default, see the [official first-login instructions](https://developer.inhand.com/docs/mo-68a/getting-started/first-boot/#without-a-profile-you-answer-the-setup-at-the-first-login).
2. Choose the default shell, `bash` or `zsh`.
3. Create a regular user account with `sudo` rights — use it for day-to-day work and keep `root` for administration.
4. Set the system locale and timezone.

Once it finishes, as a desktop computer the board starts the Xfce desktop. As a headless computer it leaves you at a shell prompt on the serial console, with SSH ready — continue at [Connect over SSH](#getting-started-first-boot--5-connect-over-ssh) with the account you just created.

#### 5. Connect over SSH {#getting-started-first-boot--5-connect-over-ssh}

SSH is enabled by default, and the board takes its address over DHCP unless a first-boot profile gave it a fixed one. Find the address on the board:

```bash
ip addr show
```

Then from your computer:

```bash
ssh "${BOARD_USER:?Set BOARD_USER}@${BOARD_IP:?Set BOARD_IP}"
```

Set both variables on your computer first: `BOARD_USER` is the account from the setup or from the first-boot profile, and `BOARD_IP` is the address from the previous step. If either variable is unset, the command stops and names the variable you still have to set.

#### 6. Check the system {#getting-started-first-boot--6-check-the-system}

These report what the board is running:

```bash
uname -r                  # kernel version
cat /etc/inhand-release   # model and versions
lsblk                     # partitions
ip addr show              # network interfaces and addresses
timedatectl status        # time and timezone
```

With the board up, continue at [Run your first NPU demo](#getting-started-first-npu-demo).

### Run your first NPU demo {#getting-started-first-npu-demo}

This runs TI's example models on Mo 68A and reports how much of each one TIDL offloaded to the C7x-MMA. It is the quickest way to confirm the accelerator works end to end before you put your own model on it.

Compile the models on an x86 PC first, then transfer them and their compiled model artifacts to Mo 68A for on-device inference. [Set up the toolchain](#application-development-ai-toolchain) and [Compile your own model](#application-development-ai-compile-your-own-model) cover those steps.

#### 1. Clone edgeai-tidl-tools on Mo 68A {#getting-started-first-npu-demo--1-clone-edgeai-tidl-tools-on-mo-68a}

The image ships with the TIDL runtime libraries preinstalled, but not the repository. Read `TIDL_TAG` off Mo 68A and check out that tag:

```bash
cat /etc/inhand-release
```

Set `TIDL_TAG` yourself to the tag the file shows, then run the commands. The check stops the block while the variable is empty:

```bash
: "${TIDL_TAG:?Set TIDL_TAG first}" && cd ~ && git clone https://github.com/TexasInstruments/edgeai-tidl-tools.git && cd edgeai-tidl-tools && git checkout "$TIDL_TAG"
```

#### 2. Setup environment variables {#getting-started-first-npu-demo--2-setup-environment-variables}

```bash
export SOC=J721S2
```

#### 3. Transfer compiled model artifacts {#getting-started-first-npu-demo--3-transfer-compiled-model-artifacts}

Run this on the PC, where the models were compiled. Set `BOARD_USER` yourself to the account you created for the board and `BOARD_IP` to its address. The checks stop the pipeline while either variable is empty:

```bash
: "${BOARD_USER:?Set BOARD_USER first}" && \
: "${BOARD_IP:?Set BOARD_IP first}" && \
cd ~/edgeai-tidl-tools/runtimes/examples && \
tar -czf - data/ model-artifacts/ \
  | ssh "$BOARD_USER@$BOARD_IP" \
      "cd ~/edgeai-tidl-tools/runtimes/examples && tar -xzf -"
```

#### 4. Run the example models {#getting-started-first-npu-demo--4-run-the-example-models}

On Mo 68A, run inference with each runtime. Inference on the C7x-MMA needs root:

```bash
cd ~/edgeai-tidl-tools/runtimes/examples/python/basic_example
sudo python3 basic_example.py --config ./config.yaml -r onnxrt   --infer
sudo python3 basic_example.py --config ./config.yaml -r tflitert --infer
```

Outputs will be saved in `~/edgeai-tidl-tools/runtimes/examples/python/basic_example/outputs/{model_name}/offload/frame_{frame_num}/`.

#### 5. Check how much was offloaded {#getting-started-first-npu-demo--5-check-how-much-was-offloaded}

TIDL prints how many nodes it offloaded for each model.

ONNX Runtime:

```text
Final number of subgraphs created are : 1, - Offloaded Nodes - 124, Total Nodes - 124
```

TFLite Runtime:

```text
Number of subgraphs:1 , 107 nodes delegated out of 107 nodes
```

Both lines show every node offloaded to the C7x-MMA. Nodes that are not offloaded run on the Cortex-A72 instead, which is slower.

### Next steps {#getting-started-next-steps}

Getting started ends here. Where you go next depends on what you are building:

| You want to | Start at |
| --- | --- |
| Run pre-compiled models | [Pre-compiled models](#application-development-ai-model-hub) — object and face detection, human pose and semantic segmentation, under `/opt/model_zoo` |
| Build an application around a model | [YOLO: from detections to business events](#application-development-ai-tutorial-yolo) — detecting people in a video clip and emitting zone-occupancy events |
| Call a model from your own code | [Inference APIs](#application-development-ai-inference-apis) — TIDL from Python, through ONNX Runtime or TFLite Runtime |
| Compile a model of your own | [Set up the toolchain](#application-development-ai-toolchain), then [Compile your own model](#application-development-ai-compile-your-own-model) — both run on an x86 PC |
| See how fast a model runs | [Performance &amp; benchmarks](#application-development-ai-benchmarks) — measured times for every model the image ships, and how to benchmark your own |
| Capture from a camera | [Camera &amp; video](#application-development-camera-and-video) — CSI-2 capture, sensor setup and GStreamer preview |
| Use the 40-pin header | [GPIO &amp; peripherals](#application-development-gpio-and-peripherals) — two GPIO domains, SPI, UART, I2C and PWM |
| Turn on a peripheral that is off by default | [Device tree overlays](#system-configuration-device-tree-overlays) — the overlays the image ships and how to enable one |
| Add an NVMe SSD or a PCIe Wi-Fi card | [SerDes](#system-configuration-serdes) — PCIe is off by default; turning it on means giving up Mini DisplayPort or USB 3.0 |
| Get on the network | [Network](#mo-os-network) — Ethernet, PoE and Wi-Fi adapters |
| Run containers | [Containers](#application-deployment-containers) — installing and running Docker |
| Build the image yourself | [Build from source](#low-level-development-build-from-source) — the Armbian build, on an x86_64 Ubuntu 22.04 host |

## Mo OS — Mo 68A {#mo-os}

Using the Debian-based Mo OS: packages, network, remote login, display and audio.

- [Using Mo OS](#mo-os-using-mo-os) — Mo 68A: Identify the running system and manage packages.
- [Network](#mo-os-network) — Mo 68A: Ethernet, PoE and Wi-Fi through NetworkManager.
- [Remote access](#mo-os-remote-access) — Mo 68A: Reach the board over SSH.
- [Display &amp; audio](#mo-os-display-and-audio) — Mo 68A: Mini DisplayPort, MIPI DSI and audio output.

### Using Mo OS {#mo-os-using-mo-os}

Mo 68A runs Armbian on a Debian 13 base with the Xfce desktop, so everything you know about a Debian system applies.

#### Identify what is running {#mo-os-using-mo-os--identify-what-is-running}

```bash
uname -r                  # kernel version
cat /etc/os-release       # distribution release
cat /etc/inhand-release   # model, firmware version and TIDL tag
```

`/etc/inhand-release` is the one to quote in a support request: it names the model, the firmware version and the TIDL tag the image was built with. [Version map](#resource-download-version-map) covers the full set, including the bootloader and Armbian releases.

#### Check the system {#mo-os-using-mo-os--check-the-system}

```bash
lsblk                                      # partitions
df -h                                      # free space
free -h                                    # memory
ip addr show                               # network interfaces and addresses
timedatectl status                         # time and timezone
cat /sys/class/thermal/thermal_zone0/temp  # SoC temperature, in milli-Celsius
```

The temperature reads in thousandths of a degree — `45000` is 45 °C.

#### Manage packages {#mo-os-using-mo-os--manage-packages}

`apt` works as it does on any Debian system. On the desktop, Synaptic is installed as a graphical front end to the same package database: <strong>Applications → System → Synaptic Package Manager</strong>, or `synaptic-pkexec` from a terminal.

Each example below is its own block. Set the variable, run the block, and read the result before you move on. A `${VARIABLE:?…}` check in the command itself stops it while the variable is empty:

Refresh the index before you install or upgrade:

```bash
sudo apt update
```

Search the index for a keyword:

```bash
apt search "${KEYWORD:?Set KEYWORD}"
```

Show one package:

```bash
apt show "${PACKAGE:?Set PACKAGE}"
```

Install a package:

```bash
sudo apt install "${PACKAGE:?Set PACKAGE}"
```

Remove a package. Use `purge` instead of `remove` to drop its configuration files too:

```bash
sudo apt remove "${PACKAGE:?Set PACKAGE}"
```

Drop dependencies nothing needs any more:

```bash
sudo apt autoremove
```

Upgrade everything installed:

```bash
sudo apt upgrade
```

#### Change the defaults {#mo-os-using-mo-os--change-the-defaults}

Set a new hostname:

```bash
sudo hostnamectl set-hostname "${NEW_HOSTNAME:?Set NEW_HOSTNAME}"
```

Timezone and locale:

```bash
sudo dpkg-reconfigure tzdata
sudo dpkg-reconfigure locales
```

### Network {#mo-os-network}

NetworkManager manages both wired and wireless connections. On the desktop, the network icon in the system tray is the way in: left-click lists connections, right-click reaches <strong>Connection Information</strong> and <strong>Edit Connections…</strong>.

#### Ethernet {#mo-os-network--ethernet}

`eth0` is the NetworkManager connection <strong>Wired connection 1</strong> and uses DHCP.

```bash
nmcli device status          # interfaces and their connections
nmcli device show eth0       # MAC, IP, route and DNS
cat /sys/class/net/eth0/speed  # link speed in Mb/s
```

!!! warning "warning"

    Changing network settings over SSH drops the session the moment the change applies, and if the new configuration is wrong you cannot get back in. Make these changes from the serial console or a local terminal on the board.

Set a static address:

```bash
sudo nmcli con mod "Wired connection 1" \
  ipv4.method manual \
  ipv4.addresses 192.168.1.100/24 \
  ipv4.gateway 192.168.1.1 \
  ipv4.dns "8.8.8.8 8.8.4.4"
sudo nmcli con up "Wired connection 1"
```

The addresses above are placeholders — use ones valid on your network, or NetworkManager reports `IP configuration could not be reserved` and `eth0` stays down.

Back to DHCP, clearing the manual entries so they cannot conflict:

```bash
sudo nmcli con mod "Wired connection 1" \
  ipv4.method auto ipv4.addresses "" ipv4.gateway "" ipv4.dns ""
sudo nmcli con up "Wired connection 1"
```

#### Power over Ethernet {#mo-os-network--power-over-ethernet}

J4 brings out the four center-tap signals of the RJ45 transformer, so a PoE HAT can power the board from the Ethernet cable alone — no USB-C supply on J5, one cable for both network and power.

| Pin | Signal |
| --- | --- |
| 1 | TR1 |
| 2 | TR0 |
| 3 | TR3 |
| 4 | TR2 |

You need an 802.3af or 802.3at switch or injector upstream, and a PoE HAT whose 4-pin header aligns with J4.

#### Wi-Fi {#mo-os-network--wi-fi}

Mo 68A has no onboard radio; Wi-Fi comes from an adapter. These are verified, and their firmware is already in the image:

| Interface | Chipset | Driver |
| --- | --- | --- |
| USB 3.0 | MediaTek MT7921AU — for example EP-AX1678 | `mt7921u` |
| PCIe M.2 | Intel AX210, M.2 2230 A+E key | `iwlwifi` |

The AX210 needs a breakout board, two antennas and a PCIe overlay; see [Device tree overlays](#system-configuration-device-tree-overlays).

On the desktop, left-click the network icon, hover <strong>Available networks</strong>, pick the SSID and enter the password — NetworkManager saves it and reconnects after a reboot. In a terminal, set `WIFI_IFACE` to the wireless interface name on your board before running these commands:

```bash
sudo nmcli device wifi list     # scan

sudo nmcli con add type wifi con-name "<name>" ssid "<SSID>" \
  wifi-sec.key-mgmt wpa-psk wifi-sec.psk "<password>"
sudo nmcli con up "<name>"

iw dev "${WIFI_IFACE:?Set WIFI_IFACE}" link         # signal, MCS and bitrate
```

### Remote access {#mo-os-remote-access}

SSH is how you reach the board without a monitor. No remote desktop server is pre-installed — if you want VNC or RDP, install and configure it yourself.

#### SSH {#mo-os-remote-access--ssh}

The SSH server is enabled by default and the board takes its address over DHCP. Read the address on the board:

```bash
ip addr show
```

Then set both variables on your computer and connect. `BOARD_USER` is the account you created for the board; `BOARD_IP` is the address `ip addr show` reported. The checks in the command stop it while either variable is empty:

```bash
ssh "${BOARD_USER:?Set BOARD_USER}@${BOARD_IP:?Set BOARD_IP}"
```

#### Key authentication {#mo-os-remote-access--key-authentication}

Passwords over SSH are worth replacing with a key, especially on a board that sits on a shared network. From your computer:

```bash
ssh-keygen -t ed25519
```

Skip this if you already have a key. Copy it to the board with the same two variables, the same way as above:

```bash
ssh-copy-id "${BOARD_USER:?Set BOARD_USER}@${BOARD_IP:?Set BOARD_IP}"
```

Confirm the key works before you turn passwords off. Then, on the board:

```bash
sudo sed -i 's/^#\?PasswordAuthentication .*/PasswordAuthentication no/' \
  /etc/ssh/sshd_config
sudo systemctl restart ssh
```

### Display & audio {#mo-os-display-and-audio}

#### Mini DisplayPort {#mo-os-display-and-audio--mini-displayport}

J9 is plug-and-play and drives desktop monitors. Which cable you need depends on the monitor's input:

| Monitor input | Cable |
| --- | --- |
| DisplayPort | A Mini DP-to-DP cable |
| HDMI | An <strong>active</strong> Mini DP-to-HDMI adapter, with a built-in DP-to-HDMI conversion chip |

!!! note "note"

    J9 carries a DP signal only, so a passive Mini DP-to-HDMI adapter does not work.

```bash
cat /sys/class/drm/card*/card*-DP-*/status
```

#### MIPI DSI display {#mo-os-display-and-audio--mipi-dsi-display}

J24 drives a DSI display once its overlay is enabled. Append the overlay to `name_overlays` in `/boot/uEnv.txt`:

`/boot/uEnv.txt`

```ini
name_overlays=ti/k3-j721s2-vision-apps.dtbo ti/k3-j721s2-mo68a-dsi-rpi-7inch-panel-mipi0.dtbo
```

Save, run `sync`, power the board off, connect the display to J24, then power on. [Device tree overlays](#system-configuration-device-tree-overlays) covers the mechanism.

!!! warning "warning"

    With the DSI overlay enabled and no display connected to J24, the display subsystem fails to initialise and <strong>Mini DisplayPort stops working too</strong>. Enable the overlay only with the panel fitted.

J25 does not support DSI.

#### Audio {#mo-os-display-and-audio--audio}

USB speakers, headsets and sound cards are plug-and-play: the kernel's USB Audio Class driver needs no configuration and the device appears as an ALSA card.

```bash
lsusb                           # the device is listed
aplay -l                        # and registered as a card
aplay -l | grep -i "USB Audio"  # its card number
```

Card numbers follow probe order, and I2S probes before USB. A USB audio device is card 0 only when no I2S sound card is present — with the WM8960 audio HAT overlay enabled, the HAT takes card 0 and USB audio becomes card 1.

## System configuration — Mo 68A {#system-configuration}

Enable peripherals through device tree overlays, and understand how the card is partitioned and where logs are kept.

- [Device tree overlays](#system-configuration-device-tree-overlays) — Mo 68A: Enable and disable peripherals through /boot/uEnv.txt.
- [Storage &amp; boot](#system-configuration-storage-and-boot) — Mo 68A: Partition layout, root expansion and log storage.
- [SerDes: eDP, PCIe and USB 3.0](#system-configuration-serdes) — Mo 68A: Why eDP, PCIe and USB 3.0 SuperSpeed cannot all run at once, and how to choose two.

### Device tree overlays {#system-configuration-device-tree-overlays}

An overlay is a compiled device tree fragment (`.dtbo`) that patches nodes into the base device tree. U-Boot loads the base tree, applies every overlay named in `/boot/uEnv.txt`, and boots the kernel with the merged tree; the kernel then probes a driver for each device the merge enabled.

The image boots with a default set of peripherals enabled; the rest stay off until an overlay turns them on. One image therefore serves every setup, with no kernel rebuild and no new image.

#### Available overlays {#system-configuration-device-tree-overlays--available-overlays}

The image ships these in `/boot/dtb/ti/`:

| Overlay | Enables |
| --- | --- |
| `ti/k3-j721s2-vision-apps.dtbo` | AI inference on the C7x-MMA — <strong>required</strong> |
| `ti/k3-j721s2-mo68a-csi2-imx219-mipi0.dtbo` | IMX219 CSI-2 camera on J24 |
| `ti/k3-j721s2-mo68a-csi2-imx219-mipi1.dtbo` | IMX219 CSI-2 camera on J25 |
| `ti/k3-j721s2-mo68a-dsi-rpi-7inch-panel-mipi0.dtbo` | 7-inch DSI display on J24 |
| `ti/k3-j721s2-mo68a-wm8960-audio-hat.dtbo` | WM8960 I2S audio HAT |
| `ti/k3-j721s2-mo68a-rpi-hdr-gpio.dtbo` | Plain GPIO on most 40-pin signal pins |
| `ti/k3-j721s2-mo68a-disable-usbss-for-pcie.dtbo` | PCIe, by giving up USB 3.0 SuperSpeed |
| `ti/k3-j721s2-mo68a-disable-edp-for-pcie.dtbo` | PCIe, by giving up eDP |
| `ti/k3-j721s2-mo68a-disable-rtc.dtbo` | Nothing — it switches the on-board RTC off |

The image ships with only `vision-apps` in `name_overlays`.

`rpi-hdr-gpio` is the one to read twice before using. It re-muxes the 40-pin header so every signal pin is a GPIO line, which means giving up the buses that share those pads — I2C0 (pins 3, 5), UART5 (8, 10), I2S (12, 35, 38, 40), SPI5 (19, 21, 23, 24, 26), ECAP0 (32) and PWM5_B (33). Pins 27 and 28 keep WKUP I2C0, which the PMIC also uses.

`disable-rtc` exists for earlier hardware where the on-board RTC is unreachable from Linux and the kernel logs `rtc_read_time` errors. Current boards do not need it.

#### What the MIPI ports can do {#system-configuration-device-tree-overlays--what-the-mipi-ports-can-do}

J24 and J25 are the board's two MIPI FPC connectors: each takes either a CSI-2 camera module or a DSI display panel. <strong>Different hardware variants support different functions on these two connectors</strong>, so check your own board rather than take it for granted.

The boards shipping now, `Mo68A-4G-DC` and `Mo68A-8G-DC`, are both wired the same way: J24 carries the DSI display and J25 carries the CSI-2 camera. This wiring is fixed in hardware — software cannot change it.

The part number records it: the two letters after the memory size describe J24 and then J25, where <strong>D</strong> is DSI only, <strong>C</strong> is CSI-2 only and <strong>B</strong> is both.

Read the part number from the board EEPROM:

```bash
sudo onie-tlv-read
```

For example, a board that reports `Mo68A-8G-DC` has <strong>D</strong> then <strong>C</strong>: J24 drives a DSI display and J25 takes a CSI-2 camera. An overlay only takes effect where the connector supports it, so on that board the J24 camera overlay will not work.

#### SerDes lanes {#system-configuration-device-tree-overlays--serdes-lanes}

The two `disable-*-for-pcie` overlays are mutually exclusive — add at most one. [SerDes: eDP, PCIe and USB 3.0](#system-configuration-serdes) covers what each combination costs.

#### Change the overlays {#system-configuration-device-tree-overlays--change-the-overlays}

Add an overlay to `name_overlays` to enable a peripheral; remove it to disable one. Keep them all on one `name_overlays` line — U-Boot reads only one.

You need root to edit `/boot/uEnv.txt`. On the desktop, double-clicking opens it read-only, so start the editor from a terminal:

```bash
sudo mousepad /boot/uEnv.txt   # desktop
sudo vim /boot/uEnv.txt        # headless
```

An example with a DSI display on J24, an IMX219 camera on J25 and the audio HAT:

`/boot/uEnv.txt`

```ini
name_overlays=ti/k3-j721s2-vision-apps.dtbo ti/k3-j721s2-mo68a-dsi-rpi-7inch-panel-mipi0.dtbo ti/k3-j721s2-mo68a-csi2-imx219-mipi1.dtbo ti/k3-j721s2-mo68a-wm8960-audio-hat.dtbo
```

Save the file and run `sync`.

#### Apply the change {#system-configuration-device-tree-overlays--apply-the-change}

An overlay only tells the kernel a device is there, so you need to make sure the corresponding hardware is also correctly connected. How you make the new overlay list take effect therefore depends on whether a peripheral has to be connected or disconnected.

##### Without a peripheral change {#system-configuration-device-tree-overlays--without-a-peripheral-change}

Nothing has to be physically connected or disconnected: either the peripheral is already in place, or the overlay changes only what is already on the board. A changed list takes effect at the next boot:

```bash
sudo reboot
```

##### With a peripheral change {#system-configuration-device-tree-overlays--with-a-peripheral-change}

MIPI, the 40-pin header and the other non-hot-pluggable interfaces must be connected with the board powered off:

1. Power the board off.
2. Connect or disconnect the peripheral.
3. Power on and check it works.

### Storage & boot {#system-configuration-storage-and-boot}

The microSD card is both the boot medium and the root filesystem. It carries two partitions:

| Partition | Size | Mount point | Holds |
| --- | --- | --- | --- |
| `mmcblk1p1` | 256 MiB | `/boot` | Kernel, device tree and overlays |
| `mmcblk1p2` | The rest of the card | `/` | Root filesystem |

```bash
lsblk /dev/mmcblk1
```

```text
NAME        MAJ:MIN RM  SIZE RO TYPE MOUNTPOINTS
mmcblk1     179:0    0 29.7G  0 disk
├─mmcblk1p1 179:1    0  256M  0 part /boot
└─mmcblk1p2 179:2    0 29.2G  0 part /var/log.hdd
                                     /
```

`mmcblk1p2` appears twice because Armbian mounts `/var/log` as a tmpfs to spare the card, and keeps the persistent copy at `/var/log.hdd`. Logs that have to survive a reboot are there.

### SerDes: eDP, PCIe and USB 3.0 {#system-configuration-serdes}

The SoC has one 4-lane SerDes block, shared by eDP, PCIe and USB 3.0 SuperSpeed. Due to a hardware constraint, <strong>at most two of the three can be active at a time</strong>.

Mo 68A ships with Mini DisplayPort (J9) and USB 3.0 working and PCIe turned off. Turning PCIe on gives up one of the two: keep the display and the USB ports drop to USB 2.0, or keep USB 3.0 and Mini DisplayPort goes dark.

Which pair you want depends on your use case — each combination gives up the third. Choose your combination by editing `name_overlays` in `/boot/uEnv.txt`, followed by a reboot to make it take effect.

#### The three combinations {#system-configuration-serdes--the-three-combinations}

| Active | What you give up |
| --- | --- |
| <strong>eDP + USB 3.0 SS</strong> | PCIe — no NVMe SSD, no PCIe Wi-Fi card |
| eDP + PCIe | USB 3.0 SuperSpeed; the USB ports still work at USB 2.0 high speed |
| USB 3.0 SS + PCIe | eDP, which takes <strong>Mini DisplayPort (J9)</strong> with it |

#### Change the combination {#system-configuration-serdes--change-the-combination}

The image ships with <strong>eDP + USB 3.0 SS</strong>: a board out of the box drives a monitor on J9 and runs USB 3.0, but PCIe is off.

The following two overlays are named for what they disable to enable PCIe. Add <strong>at most one</strong> — they are mutually exclusive — or leave both out to keep the default.

| Target | Append |
| --- | --- |
| eDP + PCIe | `ti/k3-j721s2-mo68a-disable-usbss-for-pcie.dtbo` |
| USB 3.0 SS + PCIe | `ti/k3-j721s2-mo68a-disable-edp-for-pcie.dtbo` |

`/boot/uEnv.txt — eDP + PCIe`

```ini
name_overlays=ti/k3-j721s2-vision-apps.dtbo ti/k3-j721s2-mo68a-disable-usbss-for-pcie.dtbo
```

`/boot/uEnv.txt — USB 3.0 SS + PCIe`

```ini
name_overlays=ti/k3-j721s2-vision-apps.dtbo ti/k3-j721s2-mo68a-disable-edp-for-pcie.dtbo
```

Save, run `sync`, then reboot; [Device tree overlays](#system-configuration-device-tree-overlays) covers the procedure and the rest of the overlay set.

#### Check what is active {#system-configuration-serdes--check-what-is-active}

```bash
lspci                                           # PCIe devices, empty when PCIe is off
lsusb -t                                        # 5000M marks a SuperSpeed port
cat /sys/class/drm/card*/card*-DP-*/status      # connected, when eDP drives J9
```

## Application deployment — Mo 68A {#application-deployment}

Run containers on the board.

- [Containers](#application-deployment-containers) — Mo 68A: Install Docker and run containers on the board.

### Containers {#application-deployment-containers}

No container runtime is pre-installed. Docker from the Debian archive installs and starts as it comes: the kernel carries nftables with the `nft_compat` layer that Docker's rules need, so there is no kernel rebuild and no switch to the legacy iptables backend.

#### Install Docker {#application-deployment-containers--install-docker}

```bash
sudo apt update
sudo apt install docker.io
```

Add yourself to the `docker` group so you can run it without `sudo`, then log out and back in for the group to take effect:

```bash
sudo usermod -aG docker "$USER"
```

Check that the daemon is up and a container runs:

```bash
systemctl status docker
docker run --rm hello-world
```

#### Architecture {#application-deployment-containers--architecture}

The board is `aarch64`, and Docker picks the arm64 variant of a multi-architecture image by itself — you pull and run as you would anywhere. An image published only for `amd64` fails with `exec format error`; there is nothing to configure for that, so find an arm64 image or build one.

#### Storage {#application-deployment-containers--storage}

Images and containers land on the microSD card under `/var/lib/docker`, and they are large relative to a card:

```bash
df -h /
docker system df
```

## Application development — Mo 68A {#application-development}

Program the peripherals, cameras and video, and the AI accelerator.

- [Camera &amp; video](#application-development-camera-and-video) — Mo 68A: Capture from a CSI-2 camera and build GStreamer pipelines.
- [AI development](#application-development-ai) — 8 items
- [GPIO &amp; peripherals](#application-development-gpio-and-peripherals) — Mo 68A: The 40-pin header, GPIO, SPI, UART, I2C and PWM.

### Camera & video {#application-development-camera-and-video}

A MIPI CSI-2 camera connects to J25. Capture and preview go through V4L2 and GStreamer, and the image ships TI's GStreamer build with the plugins that offload work to the SoC.

!!! note "note"

    J24 drives a DSI display on current hardware and does not take a camera. See [Device tree overlays](#system-configuration-device-tree-overlays) for what each port supports.

#### Enable the camera {#application-development-camera-and-video--enable-the-camera}

Append the J25 camera overlay to `name_overlays` in `/boot/uEnv.txt`:

`/boot/uEnv.txt`

```ini
name_overlays=ti/k3-j721s2-vision-apps.dtbo ti/k3-j721s2-mo68a-csi2-imx219-mipi1.dtbo
```

Save, run `sync`, power the board off, connect the camera to J25, then power on.

#### Find the video node {#application-development-camera-and-video--find-the-video-node}

```bash
v4l2-ctl --list-devices
```

The camera is the <strong>first</strong> `/dev/videoN` under `j721e-csi2rx`. Other devices — the hardware decoder among them — take node numbers too.

!!! warning "warning"

    Probe order is not fixed, so the number changes between boots. Read it each time rather than writing `/dev/video2` into a script.

#### Configure the sensor {#application-development-camera-and-video--configure-the-sensor}

Set the sensor and the CSI bridge to the same format, 1920×1080 8-bit Bayer:

```bash
media-ctl -d /dev/media0 -V '"imx219 4-0010":0 [fmt:SRGGB8_1X8/1920x1080]'
media-ctl -d /dev/media0 -V '"cdns_csi2rx.4514000.csi-bridge":0 [fmt:SRGGB8_1X8/1920x1080]'
media-ctl -d /dev/media0 -V '"cdns_csi2rx.4514000.csi-bridge":1 [fmt:SRGGB8_1X8/1920x1080]'
media-ctl -d /dev/media0 -V '"4510000.ticsi2rx":0 [fmt:SRGGB8_1X8/1920x1080]'
```

!!! note "note"

    `4-0010` is the sensor's I²C bus and address. Read the current entity name, and the subdevice node that goes with it, from:

    ```bash
    media-ctl -d /dev/media0 -p
    ```

    Both are in the `imx219` entity:

    ```text
    - entity 17: imx219 4-0010 (1 pad, 1 link, 0 routes)
                 type V4L2 subdev subtype Sensor flags 0
                 device node name /dev/v4l-subdev2
    ```

Exposure and gain are sensor controls, on the `imx219` subdevice:

```bash
v4l2-ctl -d /dev/v4l-subdev2 --set-ctrl=analogue_gain=200
v4l2-ctl -d /dev/v4l-subdev2 --set-ctrl=exposure=3000
```

#### Capture a frame {#application-development-camera-and-video--capture-a-frame}

```bash
gst-launch-1.0 v4l2src device=/dev/videoN num-buffers=1 \
  ! "video/x-bayer,width=1920,height=1080,format=rggb,framerate=30/1" \
  ! bayer2rgb ! videoconvert ! jpegenc ! filesink location=cam.jpg
```

#### GStreamer {#application-development-camera-and-video--gstreamer}

The image ships TI's GStreamer 1.22 under `/opt/ti-gst-1.22/`, with custom plugins that move media and vision work onto the SoC's accelerators. `/usr/local/bin/gst-launch-1.0` and its companions resolve to that build.

```bash
gst-inspect-1.0 --version
gst-inspect-1.0 | grep -i ti        # the TI plugins
```

#### Live preview {#application-development-camera-and-video--live-preview}

`kmssink` needs DRM master, which the display manager holds, so stop it first:

```bash
sudo systemctl stop lightdm

gst-launch-1.0 v4l2src device=/dev/videoN \
  ! video/x-bayer,width=1920,height=1080,format=rggb,framerate=30/1 \
  ! bayer2rgb ! kmssink driver-name=tidss sync=false
```

Ctrl+C stops it; `sudo systemctl start lightdm` brings the desktop back.

!!! note "note"

    `driver-name=tidss` is not optional. The display and the GPU both register DRM devices, and which one becomes `card0` varies between boots — without naming the driver, `kmssink` can attach to the GPU and render nothing.

### AI development — Mo 68A {#application-development-ai}

Compile, deploy and benchmark AI models on the C7x-MMA.

- [AI overview](#application-development-ai-overview) — Mo 68A: How TIDL offloads inference to the C7x-MMA, and where each step runs.
- [Pre-compiled models](#application-development-ai-model-hub) — Mo 68A: the models the image ships under /opt/model_zoo, and what each one is for.
- [Set up the toolchain](#application-development-ai-toolchain) — Mo 68A: Set up edgeai-tidl-tools on an x86 PC to compile models.
- [Compile your own model](#application-development-ai-compile-your-own-model) — Mo 68A: Compile models to TIDL artifacts on an x86 PC and move them to the board.
- [Inference APIs](#application-development-ai-inference-apis) — Mo 68A: Call TIDL from Python with ONNX Runtime or TFLite Runtime.
- [Performance &amp; benchmarks](#application-development-ai-benchmarks) — Mo 68A: measured inference times for every model the image ships, and how to reproduce them.
- [YOLO: from detections to business events](#application-development-ai-tutorial-yolo) — Mo 68A: run a video clip through an object detection model that ships with the image, and turn its detections into debounced zone-occupancy events.
- [Known issues &amp; error reference](#application-development-ai-known-issues) — TIDL error reference, TI operator test coverage, and observations from Mo 68A inference testing.

#### AI overview {#application-development-ai-overview}

Mo 68A integrates 8 TOPS of AI acceleration alongside dual Cortex-A72 cores, and is designed for image classification, object detection and semantic segmentation applications. It supports ONNX and TFLite models. TI's TIDL offloads supported subgraphs to the C7x-MMA for accelerated execution and runs the remaining layers on the Cortex-A72.

The typical workflow involves two main steps, on two machines. You compile a model into TIDL artifacts on an x86 PC, then run inference from them on Mo 68A:

[![Model compilation on an x86 PC produces compiled artifacts; inference on the TI SoC takes the model and those artifacts and returns a result](images/mo68a-manual-59e6eca6f8adc830.png)](https://developer.inhand.com/assets/images/osrt-workflow-4855cc74a3539d11429b1bc886262f7a.png)

##### Model inference engines {#application-development-ai-overview--model-inference-engines}

TIDL offers two deployment options: the industry-defined inference engines, and its own native engine.

###### Execution via Open Source Runtimes (OSRT) {#application-development-ai-overview--execution-via-open-source-runtimes-osrt}

The three OSRT engines are ONNX Runtime, TFLite Runtime and TVM Runtime. Your application calls one of them, and TIDL bridges that engine to the C7x-MMA:

| Runtime | Version | Model format | TIDL acts as |
| --- | --- | --- | --- |
| ONNX Runtime | 1.23.0 | `.onnx` | Execution provider |
| TFLite Runtime | 2.12.0 | `.tflite` | Delegate |
| TVM Runtime | 0.18.0 | `.onnx` | BYOC backend |

The ONNX Runtime here is TI's fork. It adds `TIDLCompilationProvider` for compiling and `TIDLExecutionProvider` for inference. The PyPI package carries neither. [Set up the toolchain](#application-development-ai-toolchain) installs the right wheel on the PC; the Mo 68A image ships with it preinstalled.

###### Native execution (TIDL-RT) {#application-development-ai-overview--native-execution-tidl-rt}

TIDL-RT runs the network straight on the C7x-MMA, with no open-source runtime above it. Use it for performance- and safety-critical applications. It requires model artifacts to be fully offloaded, though — the Arm core is out of the execution path.

TIDL-RT names the C APIs; TIDLRUNTIME is the Python binding on top of them.

##### edgeai-tidl-tools {#application-development-ai-overview--edgeai-tidl-tools}

[`edgeai-tidl-tools`](https://github.com/TexasInstruments/edgeai-tidl-tools) is TI's repository for TIDL. It carries the model compiler, reference examples for all three OSRT engines, and Python and C++ wrapper APIs. It supports both the x86 PC and Mo 68A: you compile models on the PC and run inference on the board. Check it out at the same tag on both machines: the `TIDL_TAG` Mo 68A reports in `/etc/inhand-release`.

[Set up the toolchain](#application-development-ai-toolchain) installs it on the PC. [Run your first NPU demo](#getting-started-first-npu-demo) clones it on the board.

##### Compile AI models on x86 PC {#application-development-ai-overview--compile-ai-models-on-x86-pc}

Model compilation runs on an x86 PC only, with the Python API from `edgeai-tidl-tools`.

[Compile your own model](#application-development-ai-compile-your-own-model) covers the steps.

##### Run AI inference on x86 PC {#application-development-ai-overview--run-ai-inference-on-x86-pc}

The same PC can run inference from the artifacts it just compiled, in host emulation mode. That lets you check a model before you deploy it to Mo 68A.

[Run inference on the PC](#application-development-ai-compile-your-own-model--run-inference-on-the-pc) covers the `--infer` commands.

##### Run AI inference on Mo 68A {#application-development-ai-overview--run-ai-inference-on-mo-68a}

Three ways to run inference on the board:

- <strong>`benchmark-inference-mo68a.py`</strong> — benchmarks the compiled models the image ships under `/opt/model_zoo`. See [Performance &amp; benchmarks](#application-development-ai-benchmarks).
- <strong>`basic_example.py`</strong> — TI's example, run with `-r onnxrt` or `-r tflitert`, from `edgeai-tidl-tools` cloned on the board at the tag the image reports in `TIDL_TAG`. See [Run your first NPU demo](#getting-started-first-npu-demo).
- <strong>ONNX / TFLite Runtime APIs</strong> — call them from your own code. See [Inference APIs](#application-development-ai-inference-apis).

A model runs with the engine that compiled it:

| Compiled with | Runs on |
| --- | --- |
| ONNX Runtime | ONNX Runtime |
| TFLite Runtime | TFLite Runtime |

##### Next steps {#application-development-ai-overview--next-steps}

| Step | Where | Page |
| --- | --- | --- |
| See which models the image already ships | Mo 68A | [Pre-compiled models](#application-development-ai-model-hub) |
| Read `TIDL_TAG`, the `edgeai-tidl-tools` tag your PC must use to compile models | Mo 68A | [Version map](#resource-download-version-map) |
| Install the model compiler at that tag | x86 PC | [Set up the toolchain](#application-development-ai-toolchain) |
| Compile a model and check it | x86 PC | [Compile your own model](#application-development-ai-compile-your-own-model) |
| Copy the artifacts over and run inference | Mo 68A | [Run your first NPU demo](#getting-started-first-npu-demo) |
| Call the model from your own Python code | Mo 68A | [Inference APIs](#application-development-ai-inference-apis) |
| Review the performance benchmarks | Mo 68A | [Performance &amp; benchmarks](#application-development-ai-benchmarks) |

#### Pre-compiled models {#application-development-ai-model-hub}

The image ships models under `/opt/model_zoo`, already compiled for the C7x-MMA and ready to run inference.

The benchmark script comes from [mo-models](https://github.com/inhandnet/mo-models). Clone it and give it a model directory:

```bash
git clone --depth 1 https://github.com/inhandnet/mo-models.git
cd mo-models/products/mo68a/benchmarks
sudo python3 benchmark-inference-mo68a.py \
  /opt/model_zoo/ONR-OD-8200-yolox-nano-lite-mmdet-coco-416x416
```

[Performance &amp; benchmarks](#application-development-ai-benchmarks) covers the script and the measured times. [Inference APIs](#application-development-ai-inference-apis) covers calling a model from your own code.

##### What the image ships {#application-development-ai-model-hub--what-the-image-ships}

| Task | Model | Format | Dataset | Input |
| --- | --- | --- | --- | --- |
| Object<br>detection | ONR-OD-8200-yolox-nano-lite-mmdet-coco-416x416 | ONNX | COCO<br>80 classes | 416 × 416 |
| Object<br>detection | ONR-OD-8020-ssd-lite-mobv2-mmdet-coco-512x512 | ONNX | COCO<br>80 classes | 512 × 512 |
| Object<br>detection | ONR-OD-8220-yolox-s-lite-mmdet-coco-640x640 | ONNX | COCO<br>80 classes | 640 × 640 |
| Face<br>detection | ONR-OD-8420-yolox-s-lite-mmdet-widerface-640x640 | ONNX | WIDER FACE<br>1 class | 640 × 640 |
| Human<br>pose | ONR-KD-7060-human-pose-yolox-s-640x640 | ONNX | COCO<br>1 class | 640 × 640 |
| Semantic<br>segmentation | ONR-SS-8690-fpnlite-aspp-regnetx400mf-ade20k32-384x384 | ONNX | ADE20K<br>32 classes | 384 × 384 |
| Semantic<br>segmentation | ONR-SS-8610-deeplabv3lite-mobv2-ade20k32-512x512 | ONNX | ADE20K<br>32 classes | 512 × 512 |
| Semantic<br>segmentation | ONR-SS-7618-deeplabv3lite-mobv2-qat-robokit-768x432 | ONNX | TI Robokit<br>19 classes | 768 × 432 |

##### What a pre-compiled model holds {#application-development-ai-model-hub--what-a-pre-compiled-model-holds}

Each model is a self-contained directory, and its name is what you pass on the command line:

```text
ONR-OD-8200-yolox-nano-lite-mmdet-coco-416x416/
├── model/        the model and its metadata
├── artifacts/    the compiled TIDL artifacts
├── config.yaml   the compile configuration
├── dataset.yaml  what the output classes mean
├── param.yaml    pre- and postprocessing, task type
├── source.json   where the model came from
└── run.log       the compile log
```

##### Where they come from {#application-development-ai-model-hub--where-they-come-from}

[mo-models](https://github.com/inhandnet/mo-models) is the model catalog: the models picked from [edgeai-modelzoo](https://github.com/TexasInstruments/edgeai-tensorlab/tree/r11.2/edgeai-modelzoo), the firmware versions that ship them, and the measurement records.

#### Set up the toolchain {#application-development-ai-toolchain}

You compile models on an x86 PC and run inference on Mo 68A. This page covers installing the model compiler, `edgeai-tidl-tools`, on that PC. It runs once, and leaves a working tree at `~/edgeai-tidl-tools/` ready to compile models. [Compile your own model](#application-development-ai-compile-your-own-model) is the next step.

##### Host requirements {#application-development-ai-toolchain--host-requirements}

| Component | Value |
| --- | --- |
| Host OS | Ubuntu 22.04 |
| Python | 3.10 |

<strong>Python 3.10 is required on the x86 PC</strong>, as `onnxruntime_tidl`, `tflite_runtime`, `tvm` and `tidlruntime` ship only as `cp310` wheels. A Python 3.10 virtualenv will be used to keep the setup clean and isolated.

##### Install system dependencies {#application-development-ai-toolchain--install-system-dependencies}

```bash
sudo apt update
sudo apt install -y libyaml-cpp-dev libglib2.0-dev python-setuptools \
  git cmake build-essential python3.10-venv
```

##### Clone edgeai-tidl-tools at the matching tag {#application-development-ai-toolchain--clone-edgeai-tidl-tools-at-the-matching-tag}

On Mo 68A, run `cat /etc/inhand-release` to read the tag for your image. On the PC, set `TIDL_TAG` to that tag in your shell, then clone and check out `edgeai-tidl-tools` at that tag. The check stops the clone while the variable is empty. [Version map](#resource-download-version-map) covers that tag and the other versions an image carries.

```bash
git clone --branch "${TIDL_TAG:?Set TIDL_TAG first}" https://github.com/TexasInstruments/edgeai-tidl-tools.git "$HOME/edgeai-tidl-tools"
```

Run the commands in the following sections from `~/edgeai-tidl-tools`.

##### Create and activate a Python 3.10 virtualenv {#application-development-ai-toolchain--create-and-activate-a-python-310-virtualenv}

```bash
python3.10 -m venv venv
source venv/bin/activate
pip install --upgrade pip setuptools wheel
```

Pre-install the CPU-only build of PyTorch, not the default wheel with its bundled CUDA runtime — about 2.7 GB — to save disk and bandwidth:

```bash
pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
```

##### Download and install tools and dependencies {#application-development-ai-toolchain--download-and-install-tools-and-dependencies}

`setup.sh` downloads and installs the TIDL tools under `tools/` — about 1.6 GB for one SoC — along with the dependencies the examples need:

```bash
export SOC=J721S2
./scripts/setup/setup.sh
```

#### Compile your own model {#application-development-ai-compile-your-own-model}

Compilation turns an ONNX or TFLite model into hardware-optimized TIDL artifacts that the C7x-MMA can execute for accelerated inference. It runs on an x86 PC only, with the toolchain from [Set up the toolchain](#application-development-ai-toolchain).

##### Model compilation introduction {#application-development-ai-compile-your-own-model--model-compilation-introduction}

Model compilation is the process of converting and optimizing neural network models from frameworks like ONNX and TensorFlow Lite into a format that can be efficiently executed on Mo 68A's C7x-MMA, significantly improving performance and power efficiency compared to running the original models on the Cortex-A72.

It involves several key steps:

- <strong>Parsing.</strong> Analyzing the model structure to identify operations that can be offloaded to the C7x-MMA.
- <strong>Graph Optimization.</strong> Internal optimizations applied by TIDL software to enable support and optimize performance.
- <strong>Quantization &amp; Calibration.</strong> Converting floating-point operations to fixed-point operations.
- <strong>Memory Planning.</strong> Optimizing memory usage and data layout for Mo 68A.

##### Setup environment variables {#application-development-ai-compile-your-own-model--setup-environment-variables}

`setup_env.sh` sets up the environment variables required for using TIDL tools:

```bash
cd ~/edgeai-tidl-tools
source venv/bin/activate
source ./scripts/setup/setup_env.sh J721S2
```

!!! note "note"

    Missing environment variables are a common cause of errors during compilation and inference.

##### Compile the example models {#application-development-ai-compile-your-own-model--compile-the-example-models}

Run the following commands:

```bash
cd runtimes/examples/python/basic_example
python3 basic_example.py --config ./config.yaml -r onnxrt   --compile
python3 basic_example.py --config ./config.yaml -r tflitert --compile
```

Model artifacts will be saved in `~/edgeai-tidl-tools/runtimes/examples/model-artifacts/`.

<strong>Things that matter for compilation</strong>

<strong>Inference speed.</strong> A fully offloaded model — every operation executing on the C7x-MMA, with no CPU involvement — is the fastest and most power-efficient result.

Compilation prints a Subgraph Information Summary for each model. The following is an example from `ss-ort-deeplabv3lite_mobilenetv2`:

```text
------------------------- Subgraph Information Summary -------------------------
--------------------------------------------------------------------------------
|          Core           |      No. of Nodes       |   Number of Subgraphs   |
--------------------------------------------------------------------------------
| C7x                     |                     124 |                       1 |
| CPU                     |                       0 |                       x |
--------------------------------------------------------------------------------
```

- `C7x` — the nodes offloaded to the C7x-MMA.
- `CPU` — the nodes that will run on the Cortex-A72.

This model is fully offloaded: 124 nodes in one subgraph, none on the CPU.

<strong>Inference accuracy.</strong> Compilation quantizes the model using sample inputs. Use inputs that match what the model will see in service, and keep them separate from the set you measure accuracy against.

##### Run inference on the PC {#application-development-ai-compile-your-own-model--run-inference-on-the-pc}

Run the same commands with `--infer` instead of `--compile`. The PC runs the artifacts itself, in host emulation mode, so a successful run checks the setup and the model before you deploy it to Mo 68A.

```bash
python3 basic_example.py --config ./config.yaml -r onnxrt   --infer
python3 basic_example.py --config ./config.yaml -r tflitert --infer
```

Outputs will be saved in `~/edgeai-tidl-tools/runtimes/examples/python/basic_example/outputs/{model_name}/offload/frame_{frame_num}/`.

##### Transfer compiled model artifacts {#application-development-ai-compile-your-own-model--transfer-compiled-model-artifacts}

[Run your first NPU demo](#getting-started-first-npu-demo) sets the board up once. With that done, transfer models and compiled model artifacts to Mo 68A for on-device inference. On your PC, set `BOARD_USER` and `BOARD_IP` to your board's login name and address:

```bash
cd ~/edgeai-tidl-tools/runtimes/examples && tar -czf - data/ model-artifacts/ \
  | ssh "${BOARD_USER:?Set BOARD_USER}@${BOARD_IP:?Set BOARD_IP}" \
      "cd ~/edgeai-tidl-tools/runtimes/examples && tar -xzf -"
```

##### Your own model {#application-development-ai-compile-your-own-model--your-own-model}

The same steps apply to a model of your own: compile it on the PC, then transfer the model and compiled model artifacts to Mo 68A for on-device inference.

#### Inference APIs {#application-development-ai-inference-apis}

TIDL provides a Python interface for working with ONNX and TensorFlow Lite models. By using these APIs, your application offloads inference to the C7x-MMA for accelerated execution, while its inference code stays on the standard runtime API.

The TIDL packages are installed for Python 3.12, which `python3` resolves to on Mo 68A. Inference on the C7x-MMA also needs root:

```bash
cd ~/edgeai-tidl-tools/runtimes/examples
sudo python3 infer_onnx.py
```

Without `sudo` the session fails on creation, with the same message a version mismatch produces:

```text
onnxruntime.capi.onnxruntime_pybind11_state.Fail: [ONNXRuntimeError] : 1 :
FAIL : Create state function failed. Return value:-1
```

##### Python APIs {#application-development-ai-inference-apis--python-apis}

Each runtime takes TIDL a different way: ONNX Runtime through an execution provider, TFLite Runtime through a delegate. Both read the artifacts you transferred from the PC, at the destination [Run your first NPU demo](#getting-started-first-npu-demo) unpacks them to. Save both scripts in that directory, `~/edgeai-tidl-tools/runtimes/examples`, and run them from there — the paths below are relative to it.

TI's repository also provides runtime wrapper APIs — `ONNXRT`, `TFLiteRT`, `TIDLRT` and `TVMRT` — one common set of calls across all four runtimes, which its own examples use.

###### ONNX Runtime {#application-development-ai-inference-apis--onnx-runtime}

ONNX models run through ONNX Runtime with TIDL as the execution provider. Point it at the artifacts directory, and pair it with the CPU provider, which runs any node TIDL did not take:

`infer_onnx.py`

```python
import numpy as np
import onnxruntime as ort

model_path = "data/models/resnet18_opset9.onnx"
artifacts_dir = "model-artifacts/cl-ort-resnet18-v1/artifacts"

session = ort.InferenceSession(
    model_path,
    providers=["TIDLExecutionProvider", "CPUExecutionProvider"],
    provider_options=[{"artifacts_folder": artifacts_dir}, {}],
)

inp = session.get_inputs()[0]
outputs = session.run(None, {inp.name: np.zeros(inp.shape, np.float32)})
print(outputs[0].shape)
```

It prints the output shape, `(1, 1000)`.

###### TFLite Runtime {#application-development-ai-inference-apis--tflite-runtime}

TensorFlow Lite models run through TFLite Runtime with TIDL as the delegate. It takes the same `artifacts_folder`:

`infer_tflite.py`

```python
import numpy as np
import tflite_runtime.interpreter as tflite

model_path = "data/models/mobilenet_v1_1.0_224.tflite"
artifacts_dir = "model-artifacts/cl-tfl-mobilenet_v1_1.0_224/artifacts"

interpreter = tflite.Interpreter(
    model_path=model_path,
    experimental_delegates=[
        tflite.load_delegate(
            "/usr/lib/libtidl_tfl_delegate.so",
            {"artifacts_folder": artifacts_dir},
        )
    ],
)
interpreter.allocate_tensors()

inp = interpreter.get_input_details()[0]
interpreter.set_tensor(inp["index"], np.zeros(inp["shape"], inp["dtype"]))
interpreter.invoke()

out = interpreter.get_output_details()[0]
print(interpreter.get_tensor(out["index"]).shape)
```

It prints the output shape, `(1, 1001)`.

#### Performance & benchmarks {#application-development-ai-benchmarks}

Measured inference times for every model the image ships, via C7x-MMA vs Cortex-A72.

##### Inference via C7x-MMA runs in milliseconds {#application-development-ai-benchmarks--inference-via-c7x-mma-runs-in-milliseconds}

Each model ran twice: one run via the C7x-MMA, the other via the Cortex-A72 cores.

| Model | Via<br>C7x-MMA (ms) | Via<br>Cortex-A72 (ms) | Speed-up | Input size |
| --- | --- | --- | --- | --- |
| `od-8200` | <strong>5.10</strong> | 551 | 108× | 416 × 416 |
| `od-8020` | <strong>8.21</strong> | 2605 | 317× | 512 × 512 |
| `od-8220` | <strong>13.18</strong> | 3078 | 233× | 640 × 640 |
| `od-8420` | <strong>11.65</strong> | 2919 | 250× | 640 × 640 |
| `kd-7060` | <strong>14.08</strong> | 3602 | 256× | 640 × 640 |
| `ss-8690` | <strong>9.60</strong> | 1368 | 142× | 384 × 384 |
| `ss-8610` | <strong>10.94</strong> | 3614 | 330× | 512 × 512 |
| `ss-7618` | <strong>17.25</strong> | 5127 | 297× | 768 × 432 |

Measurement conditions:

- One Mo 68A with TIDL `11_02_17_00`.
- Each inference time is the median of 100 calls.
- Each model was measured on both backends in one session, each run after three minutes idle.
- The Cortex-A72 runs use both cores.
- All-zero input, so the times cover the graph, not detection quality.
- Every model was fully offloaded to the C7x-MMA.

##### More detailed inference measurements via C7x-MMA {#application-development-ai-benchmarks--more-detailed-inference-measurements-via-c7x-mma}

| Model | Mean | Median | p95 | Min | Max |
| --- | --- | --- | --- | --- | --- |
| `od-8200` | 5.11 ms | 5.10 ms | 5.18 ms | 5.06 ms | 5.31 ms |
| `od-8020` | 8.22 ms | 8.21 ms | 8.29 ms | 8.12 ms | 8.36 ms |
| `od-8220` | 13.30 ms | 13.18 ms | 13.68 ms | 13.13 ms | 15.96 ms |
| `od-8420` | 11.83 ms | 11.65 ms | 12.22 ms | 11.58 ms | 18.39 ms |
| `kd-7060` | 14.15 ms | 14.08 ms | 14.38 ms | 13.98 ms | 17.01 ms |
| `ss-8690` | 9.61 ms | 9.60 ms | 9.69 ms | 9.55 ms | 9.99 ms |
| `ss-8610` | 11.14 ms | 10.94 ms | 11.65 ms | 10.86 ms | 15.42 ms |
| `ss-7618` | 17.48 ms | 17.25 ms | 18.02 ms | 17.11 ms | 25.41 ms |

The mean sits above the median on every model: a few slow calls per hundred pull it up.

##### Reproduce these inference times {#application-development-ai-benchmarks--reproduce-these-inference-times}

The script and the measurement records for the table above are in [mo-models](https://github.com/inhandnet/mo-models):

```bash
git clone --depth 1 https://github.com/inhandnet/mo-models.git
cd mo-models/products/mo68a/benchmarks
```

Run via the C7x-MMA:

```bash
sudo python3 benchmark-inference-mo68a.py \
  /opt/model_zoo/ONR-OD-8200-yolox-nano-lite-mmdet-coco-416x416
```

Run via the Cortex-A72 cores:

```bash
sudo python3 benchmark-inference-mo68a.py \
  /opt/model_zoo/ONR-OD-8200-yolox-nano-lite-mmdet-coco-416x416 \
  --cpu
```

##### Benchmark your own model {#application-development-ai-benchmarks--benchmark-your-own-model}

The script benchmarks ONNX models. It reads one directory per model, laid out like this:

```text
my-model/
├── model/
│   └── <your-model>.onnx
└── artifacts/
    ├── allowedNode.txt
    ├── onnxrtMetaData.txt
    ├── subgraph_0_tidl_io_1.bin
    └── subgraph_0_tidl_net.bin
```

[Compile your own model](#application-development-ai-compile-your-own-model) leaves the `.onnx` file under `data/models/` and the artifacts under `model-artifacts/<model>/artifacts/`, so copy both into one directory first.

Run via the C7x-MMA:

```bash
sudo python3 benchmark-inference-mo68a.py ~/my-model
```

Run via the Cortex-A72 cores:

```bash
sudo python3 benchmark-inference-mo68a.py ~/my-model --cpu
```

Check the offload line the runtime prints: a partly offloaded model does not compare with the figures above.

#### YOLO: from detections to business events {#application-development-ai-tutorial-yolo}

Build a small, inspectable business application: detect the COCO `person` class in a video clip, test each detection against an occupancy zone you configure, and emit a debounced event each time that zone fills or clears, for a dashboard or an operator's review queue.

This page starts from an object detection model that is already on the board: `ONR-OD-8220-yolox-s-lite-mmdet-coco-640x640`, one of the [pre-compiled models](#application-development-ai-model-hub) in the firmware, so its artifacts already match the device's TIDL release and ONNX Runtime.

[![Mo 68A output over the warehouse clip: detection boxes, the outlined zone and the per-frame inference time](images/mo68a-manual-ad147952c955bd71.gif)](https://developer.inhand.com/assets/images/mo68a-zone-preview-377b9cd2d89f9c9138c873d1f37fe1f2.gif)

!!! warning "Demonstration only, not a safety system"

    The clip is openly licensed third-party material, not a customer deployment and not an endorsement. The outlined zone is illustrative. A detection model misses people, so neither a cleared event nor an empty detection list proves an area is empty.

##### 1. Clone the example {#application-development-ai-tutorial-yolo--1-clone-the-example}

On the board:

```bash
cd ~
git clone --depth 1 https://github.com/inhandnet/mo-examples.git
cd mo-examples/products/mo68a/ai/zone-demo
```

The directory holds the application, its zone configuration and a licensed 611-frame warehouse clip to run it against.

##### 2. Configure the occupancy zone {#application-development-ai-tutorial-yolo--2-configure-the-occupancy-zone}

`zone.json` comes set up for the supplied clip, so you can run it unchanged. It holds a convex polygon in normalized image coordinates, `[0,0]` at the upper left and `[1,1]` at the lower right:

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

- Someone counts as inside when the bottom-center point of their box falls within the polygon — an approximation in image space, not a position on the floor.
- A continuous detection inside for `dwell_seconds` emits `zone_occupied`; `clear_seconds` without one emits `zone_cleared`. Both use source-video timestamps.
- The model discards anything below 0.3 before the application sees it, so a `score_threshold` below that recovers nothing; raising it trades misses for false detections.

##### 3. Run it {#application-development-ai-tutorial-yolo--3-run-it}

On the board:

```bash
sudo python3 run_video.py --video inputs/evaluation.mp4 --output results
```

`sudo` is required: TIDL inference only runs as root. Processing the 611-frame clip takes about 54 seconds. Give each run a new `--output` directory; the program will not write into an existing one.

Without `--model` the run uses `ONR-OD-8220-yolox-s-lite-mmdet-coco-640x640`. To use another pre-compiled model, give `--model` its `/opt/model_zoo` directory — here, the smaller YOLOX-nano-lite:

```bash
sudo python3 run_video.py --video inputs/evaluation.mp4 --output results-8200 \
  --model /opt/model_zoo/ONR-OD-8200-yolox-nano-lite-mmdet-coco-416x416
```

A smaller model runs faster but detects fewer people, so the events change with it. To compile a model of your own, see [Compile your own model](#application-development-ai-compile-your-own-model).

##### 4. What the run produces {#application-development-ai-tutorial-yolo--4-what-the-run-produces}

With `--output results`, the run wrote the records, the annotated video and the event frames to `~/mo-examples/products/mo68a/ai/zone-demo/results/` on the board:

| Output | What it is for |
| --- | --- |
| `events.jsonl` | One JSON object per occupied or cleared transition, for another system to consume |
| `events.csv` | The same transitions as a table |
| `frames.jsonl` | One line per frame: its source timestamp, every detection and whether it was inside the zone, the zone state, and that frame's inference time |
| `summary.json` | The run record: whether it completed, what ran on which input, and the settings, timings and events |
| `annotated.avi` | MJPEG video of each processed frame, with the detections, the zone and the status overlay drawn in |
| `first-frame.jpg` | The first processed frame, annotated |
| `event-NNNN.jpg` | One per event: the annotated frame it was emitted on |

On the board, read the events the run emitted:

```bash
cat results/events.jsonl
```

For the supplied clip and model it prints two events:

```json
{"event": "zone_occupied", "detected_since_s": 6.8, "zone_id": "demo_aisle", "source_time_s": 7.3, "people_inside": 1}
{"event": "zone_cleared", "detected_since_s": 6.8, "occupancy_duration_s": 2.333333333333333, "zone_id": "demo_aisle", "source_time_s": 9.633333333333333, "people_inside": 0}
```

The application counts how many detections fall inside the zone; it does not follow anyone between frames. So one interval can cover different people, and `occupancy_duration_s` measures the zone, not a person: it runs from `detected_since_s` to the moment the zone went empty, and excludes the `clear_seconds` wait that follows.

##### 5. Retrieve and inspect the results {#application-development-ai-tutorial-yolo--5-retrieve-and-inspect-the-results}

The results stay on the board. On your PC, set `BOARD_USER` and `BOARD_IP` to your board's login name and address, then copy them over:

```bash
scp -r "${BOARD_USER:?Set BOARD_USER}@${BOARD_IP:?Set BOARD_IP}":~/mo-examples/products/mo68a/ai/zone-demo/results .
```

`annotated.avi` is MJPEG: open it in a desktop player. The recording below is the same output, transcoded to H.264 in MP4 for the browser.

[![Result video preview](images/mo68a-manual-f797e5e0f351f3af.jpg)](https://developer.inhand.com/docs/img/application-development/ai/mo68a-zone-result.mp4)

[Download the result video](https://developer.inhand.com/docs/img/application-development/ai/mo68a-zone-result.mp4).

Playback runs at the source 30 fps because it keeps the original timeline. The board processed the clip at 11.3 fps.

Boxes in the video do not by themselves say the application is right. When an event looks wrong, `frames.jsonl` separates the two causes: it records, for every frame, what the model detected and whether each box fell inside the zone.

##### Sources and licenses {#application-development-ai-tutorial-yolo--sources-and-licenses}

The clip is [Loading docks 1](https://commons.wikimedia.org/wiki/File:Amazon_warehouse_BHX4_loading_docks_1.webm) revision 929950166, by domdomegg under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). It was cropped to 1280 × 720, converted to constant 30 fps and stripped of audio. The result media adds detections, the illustrative zone, timestamps and the attribution strip. Keep that attribution when sharing. Copyright permission does not grant trademark, privacy or publicity rights.

#### Known issues & error reference {#application-development-ai-known-issues}

This page lists the errors you may see when you compile and run TIDL models on the Mo 68A, which operators TI's test report covers, and what we saw in our own tests. Use it to find out why a model does not offload to the C7x-MMA or fails at runtime.

!!! info "info"

    Versions covered on this page: firmware V1.1.1, TI SDK 11.01.00.03, TIDL_TAG 11_02_17_00, ONNX Runtime 1.23.0, TFLite Runtime 2.12.0. TI's AM68A operator report referenced below was produced with this TIDL version; TI published it for the SDK versions 11.01.00.03 and 11.02.00.04.

##### Errors you may see {#application-development-ai-known-issues--errors-you-may-see}

| What you see | What to do |
| --- | --- |
| `Create state function failed. Return value:-1` | Run the inference with `sudo`; C7x-MMA inference needs root. If you already did, recompile the model with the `TIDL_TAG` listed in `/etc/inhand-release`. |
| `Network version - ..., Expected version - ...` | The model was compiled with a different version than the firmware. Recompile with the tag that matches the board firmware. |
| `libtidl_onnxrt_EP.so: cannot open shared object file` | On your computer, in the `edgeai-tidl-tools` directory, run `source ./scripts/setup/setup_env.sh J721S2` before compiling. |
| Model compiled for another SoC | Set `SOC` to `J721S2` when compiling. Artifacts built for J721S2 do not run on AM62A, and AM62A artifacts do not run here. |
| Compilation ends with a memory planning failure | TI does not expect such a model to run on the device. See TI's [debugging guide](https://github.com/TexasInstruments/edgeai-tidl-tools/blob/11_02_17_00/docs/debugging.md). |

!!! warning "warning"

    On-board inference requires `ti/k3-j721s2-vision-apps.dtbo` in `name_overlays` in `/boot/uEnv.txt`. The firmware ships with this overlay enabled. When you edit `name_overlays`, do not remove it.

##### Operators in TI's test report {#application-development-ai-known-issues--operators-in-tis-test-report}

TI publishes operator test reports for the AM68A with this TIDL version in the edgeai-tidl-tools repository: the [8-bit report](https://github.com/TexasInstruments/edgeai-tidl-tools/blob/11_02_17_00/test/reports/Operator_Test_Report_J721S2_AM68A_8bit.xlsx) and the [16-bit report](https://github.com/TexasInstruments/edgeai-tidl-tools/blob/11_02_17_00/test/reports/Operator_Test_Report_J721S2_AM68A_16bit.xlsx).

The numbers below are passed test cases out of total test cases on the board, 8-bit first and 16-bit second. They are case counts, not a permanent verdict on an operator. Open the report to see the shapes and attributes each case covers.

| Operator | 8-bit | 16-bit |
| --- | --- | --- |
| Relu | 22/22 | 22/22 |
| HardSwish | 22/22 | 22/22 |
| Sigmoid | 22/22 | 22/22 |
| Mish | 22/22 | 22/22 |
| Tanh | 22/22 | 22/22 |
| LeakyRelu | 32/32 | 32/32 |
| Abs | 22/22 | 0/22 |
| Acos | 22/22 | 0/22 |
| Cosh | 22/22 | 0/22 |
| HardSigmoid | 250/256 | 0/256 |
| Tan | 0/22 | 8/22 |
| Floor | 4/22 | 11/22 |
| Round | 21/22 | 3/22 |
| Ceil | 22/22 | 5/22 |
| GatherElements | 58/150 | 58/150 |
| NonZero | 11/100 | 11/100 |

!!! warning "warning"

    Abs, Acos, Cosh and HardSigmoid pass on the PC in 16-bit but fail every case on the board. A model that compiles and passes in PC simulation can still fail on the board. Verify on the board.

##### Models that are not fully offloaded {#application-development-ai-known-issues--models-that-are-not-fully-offloaded}

TI's report never offloads these operators to TIDL (TIDL Offloads is 0): Acosh, Celu, Dropout, Identity, Pow, Selu, Sign, Softplus, Softsign. A model that contains them runs that part on the Cortex-A72 cores. It gets slower, but it does not necessarily fail.

To check how much of your model was offloaded, read the ONNX Runtime output. It prints `Offloaded Nodes` and `Total Nodes`; the two numbers are equal only when every node runs on the C7x-MMA:

```text
Final number of subgraphs created are : 1, - Offloaded Nodes - 124, Total Nodes - 124
```

##### YOLO26n on Mo 68A {#application-development-ai-known-issues--yolo26n-on-mo-68a}

Mo 68A runs YOLO26n. We ran it in our exhibition demo in November 2026.

Conditions of the run:

| Item | Setup |
| --- | --- |
| Model | Fine-tuned YOLO26n, 3 classes, 640 × 640 input, 16-bit |
| TIDL version | 11_01_06_00 |
| Program | C++, two USB cameras at 640 × 360 and 30 fps each, output on a DisplayPort monitor |
| Offload | 352 of 409 nodes on the C7x-MMA in 1 TIDL subgraph; the rest (detection-head post-processing) on the Cortex-A72 |

Results, measured on a Mo 68A board:

| Metric | Result |
| --- | --- |
| Single inference, median | 34.2 ms (40 runs on a fixed image, first 5 discarded) |
| Analysis rate, per camera | 11.5 fps |
| Analysis rate, both cameras | 23.1 fps |
| Display rate | 29.6 fps |
| CPU usage, median | 76% |
| Length of the run | 58 min 44 s |

Limits of this run:

- Each camera had 3 display gaps of 250 ms or longer; the longest was about 1 s.
- This is a record of one demo. It is not a long-term stability or detection-accuracy conclusion.
- The current firmware V1.1.1 ships TIDL 11_02_17_00. We have not retested on it; recompile the model with that tag.
- Check the model's license terms before you use it in a product.

###### Compile YOLO26n {#application-development-ai-known-issues--compile-yolo26n}

Both points come from PC simulation on TIDL 11_01_06_00.

The YOLO26n COCO ONNX file linked from TI's model card contains duplicate shape records: 559 of the 965 `value_info` entries are duplicates, and the compiler reads the dimensions wrong. Clear the stale `value_info` entries, fix the batch size to 1, run shape inference again, and keep the post-processing at the end of the network on the CPU. The 16-bit model then compiles, with 354 of 397 nodes in 2 TIDL subgraphs.

Compare the outputs before you trust a compiled model. On the same 10 images, the float model found 11 boxes; the 16-bit simulation matched all 11, and the 8-bit simulation matched only 4. Use 16-bit, and check the results on your own images. The sample is small and is not an accuracy benchmark.

##### Release resources when your program exits {#application-development-ai-known-issues--release-resources-when-your-program-exits}

Long-running camera inference programs should release their resources when they exit. In our power consumption tests, the AI programs did not exit on their own when stopped; a supervisor had to force-terminate them (exit code -9), and a check afterwards confirmed the resources were released. Handle exit signals in your program and stop the camera and the inference in order.

These observations come from a test installation of TIDL 11_01_06_00, an older version than the one in the current firmware; they are not conclusions about the current firmware.

##### Collect logs before you ask for help {#application-development-ai-known-issues--collect-logs-before-you-ask-for-help}

Send us these items so we can reproduce the problem:

1. Run this on the board and include the output:

```bash
cat /etc/inhand-release
```

2. The full compile log.
3. The `allowedNode.txt` file from the compiler's `artifacts` directory.
4. The full runtime output of the failing run.

TI's own debugging notes are in the [debugging guide](https://github.com/TexasInstruments/edgeai-tidl-tools/blob/11_02_17_00/docs/debugging.md) and the [operators documentation](https://github.com/TexasInstruments/edgeai-tidl-tools/blob/11_02_17_00/docs/operators.md).

##### Related pages {#application-development-ai-known-issues--related-pages}

- [Compile your own model](#application-development-ai-compile-your-own-model)
- [Set up the toolchain](#application-development-ai-toolchain)
- [Inference APIs](#application-development-ai-inference-apis)

### GPIO & peripherals {#application-development-gpio-and-peripherals}

J11 is a 40-pin header following the standard HAT footprint and pin numbering, carrying GPIO, SPI, UART, I2S and PWM.

!!! warning "warning"

    IO voltage is <strong>3.3 V</strong>. Connecting a 5 V signal to a GPIO pin can damage the SoC. Pins 2 and 4 supply 5 V for powering a HAT, but no signal pin tolerates it.

#### Two GPIO domains {#application-development-gpio-and-peripherals--two-gpio-domains}

The lines on the header come from two different controllers, and that decides which chip you address:

| Domain | Chip | Header pins |
| --- | --- | --- |
| WKUP | `gpiochip0` | 11, 15, 22, 27, 28 |
| Main | `gpiochip1` | all other GPIO pins |

```bash
gpiodetect
```

```text
gpiochip0 [42110000.gpio] (89 lines)
gpiochip1 [600000.gpio]   (66 lines)
gpiochip2 [0-0048]        (11 lines)
```

`gpiochip2` is the PMIC, not the header.

#### GPIO {#application-development-gpio-and-peripherals--gpio}

The board uses the Linux GPIO character device, and the `gpiod` tools are pre-installed. Lines are addressed by chip and line number, not by header pin:

```bash
gpioinfo -c gpiochip1        # what each line is and whether it is in use

gpioget -c gpiochip1 0       # read GPIO0_0, header pin 13
gpioset -c gpiochip1 0=1     # drive it high
gpioset -c gpiochip1 0=0     # and low

gpioget -c gpiochip0 60      # WKUP_GPIO0_60, header pin 11
```

The line number follows the signal name: `GPIO0_30` is line 30 on `gpiochip1`, `WKUP_GPIO0_60` is line 60 on `gpiochip0`.

#### I2C {#application-development-gpio-and-peripherals--i2c}

Two I2C buses reach the header, and a third serves the board itself.

!!! warning "warning"

    `/dev/i2c-N` numbers follow probe order and <strong>change between images and between boots</strong>. Identify a bus by its controller address, not by the number you saw last time.

```bash
for b in /sys/bus/i2c/devices/i2c-*; do
  echo "$(basename "$b") $(basename "$(readlink -f "$b/of_node")")"
done
```

| Controller | Address | Carries |
| --- | --- | --- |
| WKUP I2C0 | `i2c@42120000` | Header pins 27 and 28 |
| MAIN I2C0 | `i2c@2000000` | Header pins 3 and 5 |
| MAIN I2C1 | `i2c@2010000` | On-board EEPROM and RTC |

Scan the bus the loop above reported for the header controller. Set `I2C_BUS` to that bus number first; the scan does not run while the variable is empty:

```bash
i2cdetect -y "${I2C_BUS:?Set I2C_BUS}"
```

Addresses repeat across buses, so a scan result means nothing without the bus it came from: `0x50` answers on more than one.

#### SPI, UART and PWM {#application-development-gpio-and-peripherals--spi-uart-and-pwm}

| Function | Header pins |
| --- | --- |
| SPI5 | 19 MOSI, 21 MISO, 23 CLK, 24 CS0, 26 CS1 |
| UART5 | 8 TXD, 10 RXD |
| PWM | 32 (ECAP0), 33 (PWM5_B) |
| I2S | 12 CLK, 35 FS, 38 DIN, 40 DOUT |

UART5 on the header is separate from the debug console on J6, which is UART8 and stays reserved for system use.

A HAT that needs a pin mux different from the default requires a device tree overlay; see [Device tree overlays](#system-configuration-device-tree-overlays).

## Hardware development — Mo 68A {#hardware-development}

Start with the specifications, identify the connectors, then check power, cooling and mechanical fit for your target board. Published ratings, design references and recorded tests are identified separately on each page.

### Hardware guides {#hardware-development--hardware-guides}

| Guide | What you will find |
| --- | --- |
| [Overview &amp; specifications](#hardware-development-overview) | Product specifications, configuration and validation scope |
| [Hardware interfaces](#hardware-development-hardware-interfaces) | Connector map, electrical requirements and expansion signals |
| [Power &amp; thermal](#hardware-development-power-and-thermal) | Supply ratings, measured workloads, cooling and sensor readings |
| [Mechanical](#hardware-development-mechanical) | 2D drawings, STEP model, dimensions and enclosure clearance |
| [Schematics](#hardware-development-schematics) | Circuit files, sheet index and source/revision notes |
| [Hardware revisions](#hardware-development-hardware-revisions) | PCB/assembly identification and document versions |

### Hardware files {#hardware-development--hardware-files}

Use [Resource download](#resource-download) for the datasheet, schematics, component placement, mechanical drawing (2D), mechanical drawing (DXF), 3D model (STEP) and 40-pin header pinout. Keep each file's version and SHA-256 checksum with your design records.

### Overview & specifications {#hardware-development-overview}

The Mo 68A is built on the <strong>TI TDA4VE88</strong> SoC: two Arm Cortex-A72 cores at 2.0 GHz and two C7x DSPs, one of them paired with a Matrix Multiply Accelerator (MMA), for a combined peak of <strong>8 TOPS</strong> of AI inference. The board provides 4K60 video encode / decode, mini DisplayPort and USB 3.0, on the same 85 × 56 mm footprint as the Mo 62A.

[![Mo 68A board — component-side top view](images/mo68a-manual-c18ff6182229b46e.png)](https://developer.inhand.com/docs/img/boards/mo-68a.png)

#### Specifications {#hardware-development-overview--specifications}

##### Hardware {#hardware-development-overview--hardware}

| Parameter | Specification |
| --- | --- |
| Processor | TI TDA4VE88, 2 × Arm Cortex-A72 @ 2.0 GHz |
| AI accelerator | 2 × C7x DSP, one paired with MMA; 8 TOPS combined peak |
| ISP / vision | On-chip ISP + VPAC (RGB-IR, WDR, LDC) |
| Video | 4K60 video codec |
| Memory | LPDDR4, 4 / 8 GB (8 GB default); models Mo68A-4G-DC / Mo68A-8G-DC |
| Storage | microSD card |
| Ethernet | 1 × Gigabit Ethernet |
| USB | 4 × USB 3.0 Type-A |
| PCIe | 1 × PCIe 3.0, disabled by default |
| Display | mini DisplayPort; MIPI0 DSI on -DC variants (J24) |
| Camera | MIPI1 CSI-2 on -DC variants (J25); other modes depend on hardware |
| Audio | I²S via 40-pin header |
| Expansion | 40-pin header: GPIO / I²C / I²S / SPI / UART / PCM, 3.3 V logic; check pinout and software support |
| Debug | 1 × TTL UART console |
| Fan | 1 × 4-pin fan header (5 V / PWM / GND / TACH) |
| Button | 1 × Reset button |
| LEDs | PWR, STATUS |
| RTC | Yes, with battery backup |

##### Wireless {#hardware-development-overview--wireless}

| Parameter | Specification |
| --- | --- |
| Wi-Fi / Bluetooth | None on board — use a USB adapter (see Accessories) |

##### Power &amp; mechanical {#hardware-development-overview--power--mechanical}

| Parameter | Specification |
| --- | --- |
| Power input | USB Type-C, 5 V / 5 A |
| Power consumption | 25 W maximum rating (not measured workload power) |
| Cooling | Active cooling required; 4-pin fan connector; fan included depending on order |
| Dimensions / weight | 85 × 56 mm, 53 g |
| Operating temperature | 0 – 50 °C |
| Storage temperature | -20 – 70 °C |

##### Software {#hardware-development-overview--software}

| Parameter | Specification |
| --- | --- |
| Operating system | Debian 13 (Trixie), Linux kernel 6.12 |
| AI runtime | TI TIDL with ONNX Runtime / TFLite |
| Development | Python, C/C++, OpenCV, GStreamer, NumPy, apt |
| Security capabilities | Secure boot, Arm TrustZone, OP-TEE, hardware AES-256; provisioning and enforcement require validation |

Specifications follow [Mo 68A Datasheet V1.1](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_datasheet_V1.1-20261026.pdf). Datasheet, user manual and hardware interface description: [InHand Resource Center](https://www.inhand.com/en/resources-center/#/IndustrialDigitalization/AISingleBoardComputer/MO68A).

<a id="hardware-development-overview--configuration-and-measured-behavior"></a>

#### Design reference and validation scope {#hardware-development-overview--design-reference-and-validation-scope}

The currently listed <strong>Mo68A-4G-DC</strong> and <strong>Mo68A-8G-DC</strong> variants wire <strong>J24 to MIPI0 as a DSI display</strong> and <strong>J25 to MIPI1 as a CSI-2 camera</strong>. Schematic V1.1 selects this routing with resistor population; a software overlay cannot switch DSI and CSI. These variants therefore offer one CSI-2 camera input, not two.

PCIe 3.0 is disabled by default. The default configuration is mini DisplayPort plus four USB 3.0 ports. Enabling PCIe requires giving up miniDP or running USB at 2.0 speed; see [Hardware interfaces](#hardware-development-hardware-interfaces).

The SoC includes one C7x/MMA inference path plus a second C7x DSP. In the [power and thermal measurements](#hardware-development-power-and-thermal), two camera inference streams shared the first path. A separate convolution workload exercised the second DSP. These observations do not establish maximum AI throughput.

The security entries are published product capabilities. Customer-key provisioning and enforcement of authenticated boot have not been validated for this documentation. The public Debian image is linked on [Software](https://developer.inhand.com/software/#mo-68a-images); the power-test installation separately reported 1.0.2.

| Area | Evidence available | Boundary |
| --- | --- | --- |
| Linux system | Public Debian image and separately recorded power-test installation | Test installation 1.0.2 is not qualification of public image V1.0.0 |
| AI inference | Official TI models and load/throughput observations in [Power &amp; thermal](#hardware-development-power-and-thermal) | Two C7x cores do not imply two equivalent TIDL/MMA engines |
| Camera and display | USB + IMX219 capture, ISP and DP output in the power experiment | Does not qualify two CSI cameras, DSI operation or every sensor mode |
| Expansion | Source connector assignments and J11 pinout | No blanket HAT, PCIe or GPIO/peripheral qualification |
| Power and cooling | Eight recorded workloads with manual input-meter readings and temperature logs | Not absolute maximum power, thermal equilibrium or environmental qualification |
| Security | Published SoC/SDK capabilities | Customer-key provisioning and authenticated-boot enforcement are not validated here |

#### Integration references {#hardware-development-overview--integration-references}

- [Hardware interfaces](#hardware-development-hardware-interfaces): connector assignments, MIPI routing and connector pinouts.
- [Power &amp; thermal](#hardware-development-power-and-thermal): supply ratings, measured workloads and live sensor readings.
- [Mechanical](#hardware-development-mechanical): dimensions, STEP model and enclosure integration.
- [Schematics](#hardware-development-schematics) and [Hardware revisions](#hardware-development-hardware-revisions): design files and board identification.
- [Compare the boards](https://developer.inhand.com/hardware/#compare): product-level comparison; verify each board's own tested workflows before migration.

#### Downloads {#hardware-development-overview--downloads}

| Document | Version | Download |
| --- | --- | --- |
| Datasheet | V1.1 | [PDF](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_datasheet_V1.1-20261026.pdf) |

Verify downloads against [SHA-256 checksums](https://developer.inhand.com/docs/downloads/hardware/mo68a/SHA256SUMS.txt).

See [Resource download](#resource-download) for all hardware files and [OS images](https://developer.inhand.com/software/#os-images) for system images.

### Hardware interfaces {#hardware-development-hardware-interfaces}

Start with the connector map, confirm the electrical requirements, then select the physical pins and the matching software configuration.

!!! warning "Disconnect power before wiring"

    Header signals use 3.3 V logic and are not 5 V tolerant. Confirm pin 1, ground and connector polarity on the actual board.

<a id="hardware-development-hardware-interfaces--locate-the-connectors"></a>

#### Connector map {#hardware-development-hardware-interfaces--connector-map}

[![Mo 68A V1.1 board from above, every connector labelled with its reference designator, and pin 1 ringed in red on J4, J6, J7, J8, J10, J11, J24 and J25](images/mo68a-manual-44e90c7516b7e6e0.webp)](https://developer.inhand.com/docs/img/hardware-development/mo68a-connectors-v11.webp)

Every connector on the V1.1 board, with pin 1 ringed in red — on J4, J6, J7 and J8, every pin is numbered, so the pinouts below can be read straight off the physical connector. Open the image for full resolution. For exact reference-designator positions, use the [component-placement PDF](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_component_placement_V1.1-20260506.pdf).

| Function | Connector | Electrical / configuration reference |
| --- | --- | --- |
| USB-C power | J5 | 5 V / 5 A DC input; not a general-purpose USB data port |
| Ethernet | J1 | 10/100/1000 Mbps through DP83867 PHY |
| USB peripherals | J2, J3 | Four USB 3.0 Type-A ports via TUSB8041 hub; shared upstream link |
| DisplayPort | J9 | mini DP; use a DP monitor or an active HDMI converter |
| PCIe expansion | J10 | PCIe Gen3 ×1 over a 16-pin FPC; requires matching adapter and power budget |
| MIPI0 / MIPI1 | J24 / J25 | 22-pin, 0.5 mm FPC; CSI/DSI routing depends on populated hardware |
| Expansion | J11 | 40-pin, 2.54 mm pitch; 3.3 V logic, not 5 V tolerant |
| Debug UART | J6 | 3.3 V TTL, 115200 8N1, no flow control; pinout below |
| PWM fan | J7 | 5 V, 4-pin, 1.0 mm pitch; pin order below |
| RTC battery | J8 | Two-pin, 1.0 mm pitch; CR2032 class 3 V cell; pinout below |
| PoE expansion | J4 | Ethernet transformer taps for a separate compatible PoE board |
| MicroSD | J23 | Primary boot/storage medium |
| Reset / indicators | SW1 / D1 | Reset button; power/status indicators |

The four USB ports share the hub and supply; four connectors do not imply four independent full-bandwidth links or an unlimited peripheral power budget. Ethernet's transformer tap connector alone is not a PoE power supply.

<a id="hardware-development-hardware-interfaces--mipi-configuration--check-hardware-first"></a>

#### Camera and display {#hardware-development-hardware-interfaces--camera-and-display}

The V1.1 schematic sheet 8 labels <strong>MIPI0 / J24 default DSI0</strong> and <strong>MIPI1 / J25 default CSI1</strong>. The current `-DC` SKUs match that arrangement. Resistors select the high-speed routing; the former mux parts were removed in V1.1. A device-tree overlay cannot switch absent physical routing.

The older user manual describes camera overlays on either port and a DSI-on-J24 plus CSI-on-J25 scenario. Apply those instructions only to a compatible physical configuration and matching image. Its J25 DSI software path is marked unavailable. Maximum SoC camera/display counts are not a promise of all modes on a `-DC` board.

Use a compatible 22-pin cable and verify contact orientation before power-on. Do not hot-plug the FPC. The power experiment used one IMX219 CSI stream plus one USB camera; it did not validate two CSI cameras or DSI display operation.

<a id="hardware-development-hardware-interfaces--40-pin-expansion-header"></a>

#### Expansion header {#hardware-development-hardware-interfaces--expansion-header}

Download the [J11 40-pin pinout PDF](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_pinout_V1.0-20261028.pdf). Physical pin numbering is not a Linux GPIO offset, and a matching 40-pin footprint does not establish software or electrical compatibility with every HAT.

| Interface | Physical pins | SoC connection / note |
| --- | --- | --- |
| 3.3 V / 5 V / ground | See pinout PDF | Power pins are not GPIO; check current budget and back-powering |
| User I²C | 3 SDA, 5 SCL | SOC I²C0 |
| WKUP I²C | 27 SDA, 28 SCL | Shared with power-management devices; do not probe blindly |
| UART | 8 TX, 10 RX | UART5; separate from debug console |
| SPI | 19 MOSI, 21 MISO, 23 CLK, 24 CS0, 26 CS1 | SPI5 |
| I²S | 12 CLK, 35 FS, 38 DIN, 40 DOUT | MCASP0; codec and matching software configuration required |
| PWM-capable pins | 32, 33 | ECAP0 / PWM5_B; availability depends on image and pinmux |
| WKUP GPIO | 11, 15, 22 | Different domain from main GPIOs |

Use only 3.3 V logic on signal pins. Confirm the current device-tree assignment before driving a pin; pinmux capabilities are not a statement that every function is enabled in every image.

#### Fan, debug UART and RTC {#hardware-development-hardware-interfaces--fan-debug-uart-and-rtc}

##### Fan {#hardware-development-hardware-interfaces--fan}

The drawn J7 circuit and its labels agree on pins 1–4:

| Pin | Signal |
| --- | --- |
| 1 | 5 V |
| 2 | PWM |
| 3 | GND |
| 4 | TACH |

The kernel controls fan speed. Keep cooling active during sustained AI/CPU loads; see [Power and thermal](#hardware-development-power-and-thermal) for measured data and read-only monitoring.

##### Debug UART (J6) {#hardware-development-hardware-interfaces--debug-uart-j6}

| Pin | Signal | Ball | Connect to |
| --- | --- | --- | --- |
| 1 | RXD | AF26 | adapter TX |
| 2 | GND | — | adapter GND |
| 3 | TXD | AH27 | adapter RX |

Use a 3.3 V TTL adapter, never connect adapter power to a signal pin, and set the terminal to 115200 baud, 8 data bits, no parity, 1 stop bit, no flow control.

##### RTC battery (J8) {#hardware-development-hardware-interfaces--rtc-battery-j8}

| Pin | Signal |
| --- | --- |
| 1 | GND |
| 2 | Cell positive |

The board marks the polarity next to the connector: + beside pin 2, − beside pin 1. Check it against the plug before insertion.

#### Controls and board identification {#hardware-development-hardware-interfaces--controls-and-board-identification}

SW1 is the reset button; the documentation lists power/status indicators. Check the board marking and assembly label as described in [Hardware revisions](#hardware-development-hardware-revisions). This page does not establish a tested button-press sequence or a complete LED-state table.

#### Software configuration {#hardware-development-hardware-interfaces--software-configuration}

Choose the pinmux, driver and peripheral configuration for the purchased assembly and installed image. The connector capabilities above do not establish that every peripheral function is enabled. Use [Device tree overlays](#system-configuration-device-tree-overlays) and [GPIO &amp; peripherals](#application-development-gpio-and-peripherals) for board-specific guidance as it becomes available.

#### Downloads {#hardware-development-hardware-interfaces--downloads}

| Document | Version | Download |
| --- | --- | --- |
| Component placement | V1.1 | [PDF](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_component_placement_V1.1-20260506.pdf) |
| 40-pin header pinout | V1.0 | [PDF](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_pinout_V1.0-20261028.pdf) |

Verify downloads against [SHA-256 checksums](https://developer.inhand.com/docs/downloads/hardware/mo68a/SHA256SUMS.txt).

<a id="hardware-development-hardware-interfaces--source-and-software-scope"></a>

#### Sources and validation scope {#hardware-development-hardware-interfaces--sources-and-validation-scope}

The source manuals are available from the [InHand Resource Center](https://www.inhand.com/en/resources-center/#/IndustrialDigitalization/AISingleBoardComputer/MO68A). Hardware connection information does not independently validate every peripheral, overlay or driver. Public-image downloads are on [Software](https://developer.inhand.com/software/#mo-68a-images); selected accessories are in [Supported accessories](#accessories-supported-accessories).

### Power & thermal {#hardware-development-power-and-thermal}

<a id="hardware-development-power-and-thermal--supply-and-cooling"></a>

#### Supply requirements {#hardware-development-power-and-thermal--supply-requirements}

Published ratings follow [Mo 68A Datasheet V1.1](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_datasheet_V1.1-20261026.pdf).

| Item | Published value | Interpretation |
| --- | --- | --- |
| Input | USB Type-C, 5 V | Use a suitable 5 V supply and cable |
| Supply rating | 5 V / 5 A | Check the adapter's 5 V output rating, not just its total wattage |
| Maximum consumption | 25 W | Published rating, not the measured draw of the workloads below |
| Operating temperature | 0–50 °C | Operating ambient; not an internal SoC sensor reading |

Size the supply and peripheral budget for the complete system.

<a id="hardware-development-power-and-thermal--measurement-setup--28-october-2026"></a>

#### Measured workload power and temperature {#hardware-development-power-and-thermal--measured-workload-power-and-temperature}

##### Measurement setup {#hardware-development-power-and-thermal--measurement-setup}

Measurements were recorded on 28 October 2026.

Eight sequential workloads were observed for approximately five minutes each. An operator read V/A/W from the USB-C input power meter after at least one minute; software logged both CPU cores, all seven thermal zones and fan state at a nominal one-second interval. DSP busy time came from TI performance statistics. These instruments are not synchronized, so a reported power value and the highest logged temperature are not necessarily simultaneous.

| Item | Recorded condition |
| --- | --- |
| System | Test installation 1.0.2, TI SDK 11.01.00.03, TIDL 11_01_06_00; distinct from public image V1.0.0 |
| CPU | Two Cortex-A72 cores |
| AI application | Isolated matching TI runtime, official models and camera plugins deployed for the experiment |
| Cameras | UGREEN USB camera and IMX219 CSI camera |
| Other connections | Keyboard, mouse, active fan and DP display |
| Electrical boundary | USB-C input meter; monitor independently powered |
| Cooling | Same fan specification as Mo 62A; heatsink contact and enclosure configuration not recorded |
| Meter | Operator-read V/A/W; power meter and software telemetry not synchronized |

The operator reported 15–20 °C ambient before P3. The equipment was then moved; the new ambient temperature was not reported. The cooler was reported as the same fan specification used with Mo 62A; heatsink contact and enclosure configuration were not recorded. P3–P5 used a 1024 × 600 DP canvas. Different starting temperatures, relocation and display changes limit comparisons between runs and with Mo 62A.

##### Workloads {#hardware-development-power-and-thermal--workloads}

| Case | Purpose | Workload | AI model |
| --- | --- | --- | --- |
| P0 | Idle reference | Peripherals attached, cameras not streaming, display login screen | None |
| P1 | CPU load | Two pinned SHA-256 workers at normal priority | None |
| P2 | Capture and decode overhead | USB MJPEG 1280 × 720 at 30 fps, software JPEG decode, discard output | None |
| P3 | Single-camera vision | USB 720p30, inference, detection overlay and DP display | YOLOX-S-Lite 8220, 640 × 640 |
| P4 | AI and CPU competition | P3 plus two pinned SHA-256 workers at normal priority | Same 8220 model |
| P5 | Dual-camera vision and CPU load | USB 720p30 plus IMX219 1080p RAW8/ISP, two inference streams and DP mosaic, two nice-19 SHA-256 workers | Two 8220 streams on C7x_1/MMA |
| P6 | Both DSPs and CPUs under load | C7x_1/MMA inference; C7x_2 7 × 7 convolution at 1920 × 1080; two CPU NEON workers | SSD-ResNet34 8000, 1200 × 1200 |
| P7 | DSP/CPU load with camera processing | P6 plus independent USB 1080p MJPEG capture/decode (60 fps requested) and IMX219 1080p ISP/720p scaling (30 fps requested) | Same 8000 model; camera frames not used for inference |

P3–P5 used TI's official AM68A YOLOX-S-Lite 8220 model (640 × 640, COCO, 283/283 nodes offloaded). P5's two camera streams shared the C7x_1/MMA inference path; they did not use one DSP per camera. TI TDA4VE88 has two C7x DSPs and one MMA, not two equivalent TIDL/MMA inference engines.

P6/P7 added actual computation on both DSPs: official SSD-ResNet34 model 8000 on C7x_1/MMA (1200 × 1200, 176/176 nodes offloaded), and 7 × 7 image convolution on C7x_2. Two NEON arithmetic workers loaded the CPUs. Inputs varied deterministically; convolution output was checked pixel by pixel and inference outputs were checked for finite values. P7 camera capture/decode/ISP ran independently: those camera frames were not the inputs to the synthetic inference workload.

##### Meter readings and temperatures {#hardware-development-power-and-thermal--meter-readings-and-temperatures}

The power values preserve the operator's displayed precision. They are <strong>not time-averaged power or captured instantaneous peaks</strong>. Highest sensor is the maximum across every recorded sample and all seven zones, rounded to two decimals.

| Case | Voltage (V) | Current (A) | Power (W) | Highest sensor (°C) |
| --- | --- | --- | --- | --- |
| P0 | 5.049 | 1.979 | 9.997 | 74.34 |
| P1 | 5.024 | 2.479 | 12.454 | 87.04 |
| P2 | 5.036 | 2.220 | 11.183 | 75.52 |
| P3 | 5.129 | 2.616 | 13.422 | 88.34 |
| P4 | 5.129 | 2.704 | 13.870 | 90.36 |
| P5 | 5.132 | 2.871 | 14.736 | 93.82 |
| P6 | 5.134 | 2.926 | 15.026 | 101.76 |
| P7 | 5.136 | 3.015 | 15.486 | 97.74 |

<strong>15.486 W (P7) is the highest reported meter reading in this session.</strong> It does not establish the absolute maximum board power. P6 recorded the highest sensor temperature, 101.757 °C; P7 reached 97.740 °C. The runs had different starting conditions and are not a controlled thermal comparison.

##### CPU, DSP and throughput {#hardware-development-power-and-thermal--cpu-dsp-and-throughput}

The following summaries exclude the first 60 seconds. CPU busy is across both CPU cores; each DSP column is that core's mean busy time. Busy time is not an independent measurement of MMA arithmetic utilization. A dash means no DSP statistic was collected for that case, not a measured zero.

| Case | CPU busy | C7x_1 | C7x_2 | Measured throughput |
| --- | --- | --- | --- | --- |
| P0 | 1.58% | — | — | — |
| P1 | 100.00% | — | — | — |
| P2 | 14.97% | — | — | USB software decode ≈30 fps |
| P3 | 65.08% | 43.08% | 0.00% | USB detection 29.93 fps |
| P4 | 99.98% | 25.69% | 0.00% | USB detection 17.13 fps |
| P5 | 99.96% | 55.69% | 0.00% | USB detection 18.32 fps; CSI detection 18.32 fps |
| P6 | 100.00% | 95.03% | 97.99% | 2.74 inference calls/s; 19.44 convolutions/s |
| P7 | 99.88% | 96.74% | 94.92% | 2.45 inference calls/s; 16.72 convolutions/s; USB decode 24.84 fps; CSI ISP 29.97 fps |

P7 requested 1080p60 from the USB camera, but completed software decode averaged <strong>24.84 fps</strong>. The CSI pipeline averaged <strong>29.97 fps</strong>. Requesting 60 fps does not establish 60 completed frames per second. P3–P5 throughput counts frames completing postprocessing and entering the display pipeline; P7 counts a separate camera-processing path. They are different metrics.

[![Recorded hottest-sensor temperature and CPU busy traces for eight Mo 68A workloads](images/mo68a-manual-6196cd27de01d409.svg)](https://developer.inhand.com/docs/img/hardware-development/mo68a-power-temperature-20261028.svg)

Each trace starts at its own workload start. The chart uses the recorded samples without smoothing or extrapolation; it has no power curve. P0–P5 use runner telemetry (299, 293, 297, 293, 281 and 285 samples). P6/P7 use independent nominal 1 Hz telemetry slices (302 and 303 samples); DSP statistics still come from the workload runner. Scheduling and I/O cause small interval variations.

Download the [measurement record with all temperature, CPU and fan samples (JSON)](https://developer.inhand.com/docs/downloads/hardware/mo68a-power-temperature-20261028.json). It keeps manual meter readings separate from software telemetry, includes source-log checksums and exact sensor extrema, and omits connection details and terminal sessions. Missing fan PWM readings are null, not zero.

##### Completion and limits {#hardware-development-power-and-thermal--completion-and-limits}

P3–P5 completed the observation window, but their AI applications required the timeout supervisor's final kill during shutdown (exit −9). Independent closeout checks confirmed the applications and cameras were released and the desktop returned. P2's cleanup reported an error because the camera driver normalized an unsupported initial frame interval; an independent check confirmed capture stopped. P6/P7 exited normally with validation checks passing. Final checks found the tested system libraries and remote-processor firmware unchanged, and no reboot during P3–P7. These facts do not resolve earlier preflight freezes or prove long-term stability.

P0 used an 80 °C test guard; subsequent accepted runs used a <strong>105 °C test cutoff</strong> and fan-operation monitoring. No accepted run reached its cutoff. This was an experiment limit, not a recommendation to operate continuously at 105 °C or a change to the published ambient range. No thermal-equilibrium, model-accuracy, all-peripheral-load or transient-peak qualification was performed. Screen visibility of both P5 detection streams was not independently confirmed.

For enclosure and supply design, repeat the intended workload at the final ambient temperature, cooling, scene and peripheral configuration, and measure startup and transient peaks with suitable instrumentation.

#### Cooling and the fan connector {#hardware-development-power-and-thermal--cooling-and-the-fan-connector}

Use the active cooler and leave its airflow unobstructed. The J7 fan connector is 5 V / PWM / GND / TACH on pins 1–4; see [Hardware interfaces](#hardware-development-hardware-interfaces). The kernel controls fan speed automatically. Sensor temperatures are on-chip readings, not ambient temperature or a new operating rating.

#### Read temperature and fan state {#hardware-development-power-and-thermal--read-temperature-and-fan-state}

Discover sensor names instead of assuming device indices remain fixed. The following loop reads once per second; stop with Ctrl+C. Temperature values are millidegrees Celsius and PWM values are raw control values.

```bash
while true; do
  date -Iseconds
  for zone in /sys/class/thermal/thermal_zone*; do
    printf '%s ' "$(cat "$zone/type")"
    cat "$zone/temp"
  done
  for sensor in /sys/class/hwmon/hwmon*; do
    [ -r "$sensor/fan1_input" ] || continue
    cat "$sensor/name" "$sensor/fan1_input"
    [ ! -r "$sensor/pwm1" ] || cat "$sensor/pwm1"
  done
  sleep 1
done
```

Keep the system fan governor enabled. These sensor readings alone do not measure the power input.

### Mechanical {#hardware-development-mechanical}

Use the 2D drawings for dimensions and the STEP assembly for component and connector clearance. Match each file to your PCB and assembly revision before designing an enclosure.

#### Downloads {#hardware-development-mechanical--downloads}

| Document | Version | Download |
| --- | --- | --- |
| Mechanical drawing (2D) | V1.1 | [PDF](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_mechanical_drawing_V1.1-20261029.pdf) |
| Mechanical drawing (DXF) | V1.1 | [DXF](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_2d_dxf_V1.1-20261029.dxf) |
| 3D model (STEP) | V1.1 | [STEP (ZIP)](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_3d_model_V1.1-20261029.stp.zip) |
| Component placement | V1.1 | [PDF](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_component_placement_V1.1-20260506.pdf) |
| Datasheet | V1.1 | [PDF](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_datasheet_V1.1-20261026.pdf) |

Verify downloads against [SHA-256 checksums](https://developer.inhand.com/docs/downloads/hardware/mo68a/SHA256SUMS.txt).

The mechanical PDF, DXF and STEP model were supplied by hardware engineering on 29 October 2026. The STEP model is repackaged as ZIP without changing the model contents; the PDF and DXF are unchanged. The STEP ZIP is 17.3 MiB and extracts to the 117.3 MiB `MO_68a_pcb_mb_v1_1.stp`.

#### Dimensions and mounting {#hardware-development-mechanical--dimensions-and-mounting}

The V1.1 engineering drawing includes a dimensioned board view and two side views. Its title block specifies millimetres. Read connector positions and offsets directly from the supplied drawing.

| Item | Value | Source / use |
| --- | --- | --- |
| Nominal PCB size | 85 × 56 mm | V1.1 engineering drawing; excludes connector overhang |
| Mounting-hole callout | Ø2.5 mm | V1.1 engineering drawing; use the drawing for hole positions |
| Mass | 53 g | Datasheet V1.1; board specification |

Use the printed dimension values rather than measuring the PDF's display or print scale. Confirm the physical board revision, mating hardware and manufacturing tolerances before enclosure tooling.

<a id="hardware-development-mechanical--assembly-model-and-integration"></a>

#### Assembly model and previews {#hardware-development-mechanical--assembly-model-and-previews}

The current archive contains the V1.1 STEP assembly model. The archive passed an integrity check and the STEP file loaded successfully in a CAD reader. This checks the delivered file, not complete topology, physical clearances or enclosure fit.

##### Verify and open the model {#hardware-development-mechanical--verify-and-open-the-model}

Save the ZIP and `SHA256SUMS.txt` in a new directory, then run on a Linux workstation:

```bash
unzip Mo68A_3d_model_V1.1-20261029.stp.zip
sha256sum -c SHA256SUMS.txt --ignore-missing
```

Both the ZIP and the extracted STEP file must report `OK`. On Windows, use `Get-FileHash -Algorithm SHA256` and compare each result with the downloaded checksum file. Open the `.stp` in a STEP-capable CAD application and confirm millimetres as the unit. Inspect the model there for the required top and isometric views.

#### Enclosure and cable clearance {#hardware-development-mechanical--enclosure-and-cable-clearance}

Use the [connector index](#hardware-development-hardware-interfaces--connector-map) and check the assembled product with its actual accessories:

- mini DisplayPort, stacked USB and Ethernet plugs, cable bends and strain relief.
- USB-C power, microSD insertion/removal and reset-button access.
- MIPI and PCIe FPC insertion, latch access, bend space and contact orientation.
- Expansion-board height, underside clearance and insulation.
- Heatsink, fan and an unobstructed airflow path.
- Mounting points, insulating spacers and loads from external cables.

The shared 85 × 56 mm footprint does not guarantee compatibility with another board's enclosure.

#### Integration limits {#hardware-development-mechanical--integration-limits}

The supplied STEP, 2D PDF and DXF are available above. Match their V1.1 revision to the physical board and confirm required manufacturing tolerances, connector envelopes, keep-outs and approved fasteners before tooling. Successful file import does not establish case fit or mounting-load performance.

#### Related resources {#hardware-development-mechanical--related-resources}

- [Hardware interfaces](#hardware-development-hardware-interfaces): connector and cable identification.
- [Power &amp; thermal](#hardware-development-power-and-thermal): supply and cooling requirements.
- [Hardware revisions](#hardware-development-hardware-revisions): PCB, assembly and file identifiers.
- [Resource download](#resource-download): all hardware files and checksums.

### Schematics {#hardware-development-schematics}

Use this page to locate circuit modules and select the matching schematic and component-placement files. The drawings describe design connections; use [Hardware interfaces](#hardware-development-hardware-interfaces) for physical wiring.

#### Downloads {#hardware-development-schematics--downloads}

| Document | Version | Download |
| --- | --- | --- |
| Schematics | V1.1 | [PDF](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_schematic_V1.1-20261021.pdf) |
| Component placement | V1.1 | [PDF](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_component_placement_V1.1-20260506.pdf) |

Verify downloads against [SHA-256 checksums](https://developer.inhand.com/docs/downloads/hardware/mo68a/SHA256SUMS.txt).

The schematic contains 22 sheets. Its cover is dated 21 October 2026; several interior title blocks are dated 28 October. The download filename follows the cover date and does not imply all sheets have the same date. See [Hardware revisions](#hardware-development-hardware-revisions) before matching it to a board.

#### Sheet index {#hardware-development-schematics--sheet-index}

| PDF sheet | Title / circuit |
| --- | --- |
| 1–2 | Title and revision history |
| 3 | Power block and I²C tree |
| 4 | System block |
| 5 | SoC EMIF0 and LPDDR4 |
| 6 | MicroSD and RGMII |
| 7 | USB, PCIe and DisplayPort |
| 8 | CSI / DSI connectors and resistor routing |
| 9 | MCU / main IO, oscillator and boot |
| 10 | GPIO |
| 11–14 | Analog, IO, digital power, grounds and unused pins |
| 15 | USB 3.0 hub |
| 16 | USB connectors |
| 17 | Ethernet |
| 18 | 40-pin expansion, fan, RTC, EEPROM, LEDs and debug UART |
| 19 | PMIC |
| 20 | HCPS power-control circuit |
| 21–22 | Miscellaneous power and 5 V input |

<a id="hardware-development-schematics--connector-review"></a>

#### Circuit reference {#hardware-development-schematics--circuit-reference}

Use [Hardware interfaces](#hardware-development-hardware-interfaces) for a connector index, expansion pinout and the V1.1 MIPI configuration. The schematic records design connections, not validation of a particular cable, peripheral or software image.

#### Verify downloads {#hardware-development-schematics--verify-downloads}

Save the selected PDFs and checksum file in the same directory, then run:

```bash
sha256sum -c SHA256SUMS.txt --ignore-missing
```

Confirm each downloaded file reports `OK`. On Windows, use `Get-FileHash -Algorithm SHA256` and compare with the published checksum file. Keep the original filename and hash with your design records.

#### Source and revision notes {#hardware-development-schematics--source-and-revision-notes}

The schematic and placement PDF are the supplied source files. Mechanical downloads are on [Mechanical](#hardware-development-mechanical); the full file list is in [Resource download](#resource-download).

### Hardware revisions {#hardware-development-hardware-revisions}

<a id="hardware-development-hardware-revisions--match-a-physical-board"></a>

#### Board identification {#hardware-development-hardware-revisions--board-identification}

Record the purchased SKU, PCB/assembly silkscreen and supplied image version. `Mo68A-4G-DC` and `Mo68A-8G-DC` encode memory and MIPI configuration; `DC` means DSI on MIPI0 and CSI on MIPI1. A firmware version such as V1.1.0 or the test installation's 1.0.2 does not identify the PCB revision.

The current mechanical DXF, PDF and STEP package are supplied for V1.1. Confirm the physical board revision and required manufacturing tolerances before enclosure tooling. See [Mechanical](#hardware-development-mechanical) and [all hardware files](#resource-download).

Disconnect power before inspecting the silkscreen and assembly label. Copy the full PCB identifier and adjacent marking from your own board; a product photograph does not identify your individual assembly. Keep PCB revision, ordered SKU, assembly/BOM and firmware version as separate fields.

<a id="hardware-development-hardware-revisions--identify-the-source-revision"></a>

#### Published documents {#hardware-development-hardware-revisions--published-documents}

Each download retains its own version. A common product name does not establish that all files describe the same PCB assembly.

| Resource | Published version / date | Interpretation |
| --- | --- | --- |
| Datasheet | V1.1 / 2026-10-26 | Product specification document revision |
| Schematic | V1.1 / cover 2026-10-21 | Cover and title block identify V1.1 / V11; interior sheets include 2026-10-28 |
| Component placement | V1.1 / 2026-05-06 | PCB layout drawing |
| Mechanical DXF | V1.1 / supplied 2026-10-29 | Engineering drawing with dimensions and side views |
| Mechanical PDF | V1.1 / 2026-10-29 | Original engineering PDF; title block specifies V1.1 and millimetres |
| Assembly STEP | V1.1 / supplied 2026-10-29 | Supplied STEP file, repackaged as ZIP without changing its contents |
| 40-pin pinout | V1.0 / 2026-10-28 | Derived from User manual V1.0 §14; J11 signal map checked against schematic V1.1 |

#### Change history and limitations {#hardware-development-hardware-revisions--change-history-and-limitations}

The schematic's history records V1.0 as the initial release (25 December 2025). Its V1.1 entry (13 April 2026) lists removal of U17/U21 and surrounding passives, a recessed DisplayPort connector, moving the RTC to SOC I²C1, replacing the MIPI mux with resistor jumpers, and a MicroSD connector change to Molex SD-104031081. These are statements from the source history, not a new electrical or mechanical validation.

The published history does not establish a revision-to-serial mapping or validate the fitted BOM of every shipped board. A schematic note or filename alone is insufficient for revision-dependent wiring or enclosure selection. No software procedure for decoding the physical board revision is established here.

#### Support record {#hardware-development-hardware-revisions--support-record}

Record the following when requesting revision-dependent advice. Leave unavailable fields as `not recorded`; send serial/lot details through the appropriate support channel.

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

#### Integration checklist {#hardware-development-hardware-revisions--integration-checklist}

1. Record the physical PCB, assembly identifier and ordered SKU.
2. Keep the exact schematic and mechanical filenames with their SHA-256 checksums.
3. Confirm the matching BOM, engineering changes, MIPI routing and any accessory restrictions with InHand.
4. Revalidate the affected interface, power or mechanical fit on the target revision.

See [Schematics](#hardware-development-schematics), [Mechanical](#hardware-development-mechanical) and [Resource download](#resource-download) for the referenced files.

## Compliance — Mo 68A {#compliance}

Certification and regulatory information for the Mo 68A.

- [Certifications](#compliance-certifications)
- [Declarations &amp; test reports](#compliance-declarations)
- [Integration notes](#compliance-integration-notes)
- [Regulatory &amp; safety information](#compliance-regulatory-and-safety)

### Certifications {#compliance-certifications}

The table lists the certification status of Mo 68A and the documents issued so far. All EMC tests were made to the Class A limits, which apply to commercial and industrial environments; the required notices are in [Regulatory &amp; safety information](#compliance-regulatory-and-safety).

| Certification | Status | Documents |
| --- | --- | --- |
| CE (EU) | In progress | Pending |
| FCC (US) | FCC Supplier's Declaration of Conformity (Part 15, Class A) | [Mo68A_fcc_sdoc_V1.0-20261207.pdf](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_fcc_sdoc_V1.0-20261207.pdf) · [Mo68A_fcc_test_report_V1.0-20261207.pdf](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_fcc_test_report_V1.0-20261207.pdf) |
| IC (Canada, ISED) | ICES-003 attestation of conformity (Class A) | [Mo68A_ised_attestation_V1.0-20261207.pdf](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_ised_attestation_V1.0-20261207.pdf) · [Mo68A_ised_test_report_V1.0-20261207.pdf](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_ised_test_report_V1.0-20261207.pdf) |
| RoHS | In progress | Pending |

- <strong>FCC (US):</strong> Part 15 Subpart B, Class A. Supplier's Declaration of Conformity with InHand Networks, Inc. as the responsible party, based on Bay Area Compliance Laboratories (BACL, Kunshan) report RKSA261105002-00A of December 7, 2026.
- <strong>IC (Canada, ISED):</strong> ICES-003 Issue 7, Class A. BACL attestation AOC RKSA261105002-08 and report RKSA261105002-08A of December 7, 2026.
- <strong>CE (EU):</strong> Tested by BACL to EN 55032:2015+A1:2020 (Class A), EN 55035:2017+A11:2020, EN IEC 61000-3-2:2019+A1:2021+A2:2024 and EN 61000-3-3:2013+A1:2019+A2:2021+AC:2022-01 for EMC (report RKSA261105002-01A), and to EN IEC 62368-1:2024+A11:2024 for safety (report RKSA261105002-SF). The attestations state that they do not replace the EU Declaration of Conformity and do not by themselves allow CE marking. CE remains in progress until InHand issues the EU Declaration of Conformity; the attestations and test reports are available on [Declarations &amp; test reports](#compliance-declarations).
- <strong>RoHS:</strong> in progress; no document yet.

An in-progress item is not a certificate or an approval number. All documents are listed on [Declarations &amp; test reports](#compliance-declarations), and their SHA-256 checksums on the [Resource download](#resource-download) page. See the [series certification overview](https://developer.inhand.com/hardware/#certifications) for both boards. Contact [InHand](https://developer.inhand.com/contact/) for certification documents your product or target market requires.

### Declarations & test reports {#compliance-declarations}

Declarations of conformity, attestations of conformity and test reports for the Mo 68A. All documents were issued by Bay Area Compliance Laboratories Corp. (Kunshan), BACL, for InHand Networks, Inc., for the model Mo68A.

| Document (PDF) | Reference |
| --- | --- |
| [FCC Supplier's Declaration of Conformity (Part 15, Class A)](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_fcc_sdoc_V1.0-20261207.pdf) | Report RKSA261105002-00A |
| [FCC Part 15 Subpart B test report (Class A)](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_fcc_test_report_V1.0-20261207.pdf) | RKSA261105002-00A |
| [ICES-003 attestation of conformity (Class A)](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_ised_attestation_V1.0-20261207.pdf) | AOC RKSA261105002-08 |
| [ICES-003 Issue 7 test report (Class A)](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_ised_test_report_V1.0-20261207.pdf) | RKSA261105002-08A |
| [EMC attestation of conformity](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_ce_emc_attestation_V1.0-20261207.pdf) | AOC RKSA261105002-02 |
| [EN 55032 / EN 55035 EMC test report (Class A)](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_ce_emc_test_report_V1.0-20261207.pdf) | RKSA261105002-01A |
| [Safety attestation of conformity](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_ce_safety_attestation_V1.0-20261209.pdf) | AOC RKSA261105002-10 |
| [EN IEC 62368-1:2024+A11:2024 safety test report](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_ce_safety_test_report_V1.0-20261207.pdf) | RKSA261105002-SF |

All documents were issued on December 7, 2026, except the safety attestation of conformity (December 9, 2026).

The <strong>EU Declaration of Conformity</strong> has not been issued yet. The BACL attestations of conformity are test laboratory statements; they do not replace the EU Declaration of Conformity, which InHand issues under its own responsibility.

SHA-256 checksums of all Mo 68A files are on the [Resource download](#resource-download) page and in `SHA256SUMS.txt`.

### Integration notes {#compliance-integration-notes}

This page is for customers who build the Mo 68A into their own product. It explains which compliance documents already exist, what they cover, what they do not cover, and what to prepare before you have your finished product assessed.

#### What the existing documents cover {#compliance-integration-notes--what-the-existing-documents-cover}

The following documents cover the Mo 68A board as tested. BACL (Kunshan) issued all of them on 2026-12-07:

| Item | Report number |
| --- | --- |
| FCC Part 15 Subpart B Class A — supplier's Declaration of Conformity and report | RKSA261105002-00A |
| ICES-003 Issue 7 Class A | RKSA261105002-08A |
| EN 55032 / EN 55035 EMC | RKSA261105002-01A |
| EN IEC 62368-1 safety | RKSA261105002-SF |

Copies are on the [Declarations &amp; test reports](#compliance-declarations) page.

The EU Declaration of Conformity has not been issued yet. CE marking and RoHS are still in progress.

#### Your product needs its own assessment {#compliance-integration-notes--your-product-needs-its-own-assessment}

These documents cover only the Mo 68A board that was tested. They do not cover your finished product. Adding an enclosure, using a different power supply, or attaching cables and expansion boards changes the EMC and safety results. The manufacturer of the finished product is responsible for its assessment.

#### No radio on the board {#compliance-integration-notes--no-radio-on-the-board}

The Mo 68A has no radio on board. It has no FCC ID of its own and no antenna requirements.

If you add a wireless adapter over USB or PCIe, the adapter keeps its own certification. Use the adapter vendor's certification documents and follow its integration instructions for antenna selection and labeling.

#### Labels and notices {#compliance-integration-notes--labels-and-notices}

The Mo 68A is a Class A device. Class A equipment is intended for commercial and industrial environments; in a residential area it may cause interference.

The full FCC, ICES and EN 55032 notice texts are on the [Regulatory &amp; safety information](#compliance-regulatory-and-safety) page. Your product needs its own notices, based on its own assessment.

#### Installation conditions {#compliance-integration-notes--installation-conditions}

Keep the finished product within these limits:

| Item | Value |
| --- | --- |
| Power input | USB Type-C, 5 V / 5 A |
| Maximum power rating | 25 W |
| Cooling | Active cooling required |
| Ambient temperature | 0 to 50 °C |
| Signal pins | 3.3 V |

Supply and cooling requirements are on the [Power &amp; thermal](#hardware-development-power-and-thermal) page. Board dimensions and mounting are on the [Mechanical](#hardware-development-mechanical) page. Signal pins and connector electrical requirements are on the [Hardware interfaces](#hardware-development-hardware-interfaces) page.

#### Before you go to a test lab {#compliance-integration-notes--before-you-go-to-a-test-lab}

Bring this information and these items to the assessment of your finished product:

1. The board model you use: Mo68A-4G-DC or Mo68A-8G-DC.
2. The PCB version: V1.1.
3. The firmware version.
4. The power supply you will ship.
5. A list of the cables and peripherals in your product.
6. Drawings of your enclosure.
7. Documentation for any wireless module you added.
8. A program that exercises all interfaces at the same time.

#### Related pages {#compliance-integration-notes--related-pages}

- [Certifications](#compliance-certifications)
- [Declarations &amp; test reports](#compliance-declarations)
- [Regulatory &amp; safety information](#compliance-regulatory-and-safety)
- [Power &amp; thermal](#hardware-development-power-and-thermal)

### Regulatory & safety information {#compliance-regulatory-and-safety}

Electromagnetic compatibility notices, safe use, RoHS / REACH, WEEE and battery information.

<a id="compliance-regulatory-and-safety--emc-class-a"></a>

#### Electromagnetic compatibility (Class A) {#compliance-regulatory-and-safety--electromagnetic-compatibility-class-a}

Mo 68A was tested to the Class A limits of FCC Part 15, ICES-003 and EN 55032 ([Certifications](#compliance-certifications)). Class A equipment is intended for commercial and industrial environments. The following notices apply.

<strong>United States (FCC)</strong>

> This device complies with part 15 of the FCC Rules. Operation is subject to the following two conditions: (1) This device may not cause harmful interference, and (2) this device must accept any interference received, including interference that may cause undesired operation.
>
> This equipment has been tested and found to comply with the limits for a Class A digital device, pursuant to part 15 of the FCC Rules. These limits are designed to provide reasonable protection against harmful interference when the equipment is operated in a commercial environment. This equipment generates, uses, and can radiate radio frequency energy and, if not installed and used in accordance with the instruction manual, may cause harmful interference to radio communications. Operation of this equipment in a residential area is likely to cause harmful interference in which case the user will be required to correct the interference at his own expense.
>
> Changes or modifications not expressly approved by the party responsible for compliance could void the user's authority to operate the equipment.

Responsible party: InHand Networks, Inc., 3650 Concorde Pkwy, Suite 200, Chantilly, VA 20151, USA.

<strong>Canada (ISED)</strong>

> CAN ICES-003(A) / NMB-003(A)

<strong>European Union (EN 55032)</strong>

> Warning: This equipment is compliant with Class A of EN 55032. In a residential environment this equipment may cause radio interference.

#### Other topics {#compliance-regulatory-and-safety--other-topics}

Safe use, RoHS / REACH, WEEE and battery information is being prepared. For product questions, use the [contact page](https://developer.inhand.com/contact/).

## Low-level development — Mo 68A {#low-level-development}

Build the firmware image from source, and reach the board over the debug serial console when display and network are unavailable.

- [Build from source](#low-level-development-build-from-source) — Mo 68A: Build the firmware image from the public Armbian build repository.
- [Serial console](#low-level-development-serial-console) — Mo 68A: Debug UART wiring and settings.

### Build from source {#low-level-development-build-from-source}

The Mo 68A firmware image is built with the [Armbian](https://armbian.com/) build framework. Everything needed to build it — board configuration, image customisation, TI SDK components and the source metadata for Armbian, the kernel and U-Boot — is in [https://github.com/inhandnet/mo68a-armbian](https://github.com/inhandnet/mo68a-armbian).

#### Build host {#low-level-development-build-from-source--build-host}

| Requirement | Value |
| --- | --- |
| Architecture | x86_64 |
| Operating system | Ubuntu 22.04 |
| Memory | 8 GB |
| Free disk | 50 GB |

#### Choose the distribution {#low-level-development-build-from-source--choose-the-distribution}

Armbian is Debian or Ubuntu for single board computers. The Mo 68A build supports two releases:

| `RELEASE` | Distribution |
| --- | --- |
| `trixie` | Debian 13 |
| `noble` | Ubuntu 24.04 LTS |

The board configuration ships as:

`userpatches/config-mo68a.conf`

```ini
RELEASE=trixie
DESKTOP_ENVIRONMENT=xfce
```

That combination is what InHand builds and tests.

#### Build the image {#low-level-development-build-from-source--build-the-image}

```bash
sudo apt install git git-lfs aria2
git lfs install

git clone https://github.com/inhandnet/mo68a-armbian
cd mo68a-armbian
./bootstrap.sh                 # downloads about 4 GB on the first run

cd build
./compile.sh mo68a
```

#### Output {#low-level-development-build-from-source--output}

Three files land in `build/output/images/`:

| File | Contents |
| --- | --- |
| `Armbian-Mo68A_<x.y.z>_Mo68a_<release>_vendor_<kernel>_xfce_desktop.img.xz` | The compressed image |
| `Armbian-Mo68A_<x.y.z>_Mo68a_<release>_vendor_<kernel>_xfce_desktop.img.xz.sha` | Its SHA256 checksum |
| `Armbian-Mo68A_<x.y.z>_Mo68a_<release>_vendor_<kernel>_xfce_desktop.img.txt` | Build manifest: vendor, revision, board, kernel version, build date and source revisions |

[Install the OS](#getting-started-install-os) covers writing the image to a card. Armbian Imager also offers its [Autoconfig profile](#getting-started-install-os--2-write-the-image-with-armbian-imager) for this image.

### Serial console {#low-level-development-serial-console}

The debug serial console shows the boot log and gives a login when display and network are unavailable, which makes it the way to set up a headless board and the first place to look when one does not boot.

#### Connector {#low-level-development-serial-console--connector}

J6 is a 3-pin JST SH connector, 1.0 mm pitch. Use a USB-to-UART adapter with <strong>3.3 V logic</strong> and a matching plug.

| Pin | Signal | Connect to |
| --- | --- | --- |
| 1 | RXD | the adapter's <strong>TX</strong> |
| 2 | GND | the adapter's <strong>GND</strong> |
| 3 | TXD | the adapter's <strong>RX</strong> |

On the board the console is `/dev/ttyS2` (UART8). Do not use that device for anything else.

#### Port settings {#low-level-development-serial-console--port-settings}

115200 baud, 8 data bits, no parity, 1 stop bit, no flow control.

```bash
# Linux
minicom -D /dev/ttyUSB0 -b 115200

# macOS
screen /dev/cu.usbserial-* 115200
```

On Windows the adapter appears as `COMx` — check Device Manager for the number, then open it with PuTTY or Tera Term. The device paths are examples; use the one your system assigns.

Open the terminal <strong>before</strong> applying power, or the early boot log is already gone by the time the port opens.

#### No output {#low-level-development-serial-console--no-output}

Work through these in order:

1. Check that the adapter is connected to J6 at one end and to the computer's USB port at the other.
2. Check that the adapter's TX is on pin 1 and its RX on pin 3.
3. Check that the terminal is open on the adapter's port, not another one.
4. Check the port settings above, in particular that flow control is off.
5. Power-cycle the board with the terminal already open.

## Accessories {#accessories}

Find power, cooling, camera, storage and display accessories in [Supported accessories](#accessories-supported-accessories). The list distinguishes tested selections from items still being prepared. Check each accessory's board compatibility and connector pinout before connecting it.

See [Hardware interfaces](#hardware-development-hardware-interfaces) for the board connections.

### Supported accessories {#accessories-supported-accessories}

The following selections are maintained by InHand. <strong>Tested</strong> means engineering has reported the selected item compatible; it does not establish every operating mode, performance rating, certification or retail availability. <strong>Selected</strong> means chosen for the board without a recorded compatibility test.

| Accessory | Specification | Status |
| --- | --- | --- |
| USB-C power supply | 5 V / 5 A; interchangeable CN / US / EU / UK AC plugs | Tested |
| microSD card | SanDisk 32 GB, Class 10 / U1 / A1 | Tested |
| Cooling fan | 3007 speed-controlled blower, silver type A; 5 V PWM, 4-pin | Tested |
| USB Wi-Fi adapter | MediaTek MT7921AU (EDUP EP-AX1678); USB 3.0 | Tested |
| RTC battery | CR2032, 2-pin 1.0 mm connector, 50 mm lead | Tested |
| TTL debug cable | USB to 3.3 V TTL UART, 1 m | Tested |
| mini DP cable | mini DisplayPort to DisplayPort, 1 m | Tested |
| Camera module | Waveshare IMX219-160, 160° field of view; matching FPC cable required | Tested |
| Active mini DP to HDMI cable | Active conversion, male-to-male, 1.8 m | Tested |
| DSI display | Raspberry Pi 7-inch IPS DSI panel; no touch | Tested |
| PCIe to M.2 E-key adapter board | Waveshare PCIe to M.2 E-key; 2230 A+E | Tested |
| PCIe Wi-Fi 6E card | Intel AX210, M.2 2230 A+E key (EDUP EP-AX210); two antennas | Tested |
| PCIe to M.2 NVMe adapter board | PCIe to M.2 M-key; 2230 / 2242 / 2280 | Tested |
| NVMe SSD | M.2 NVMe, PCIe Gen3 x1; KIOXIA KEG60ZNS1T02 | Tested |
| PoE HAT | 802.3af / at; 40-pin header | Tested |

The power adapter ships with interchangeable AC plugs; fit the one for your country. Its USB-C output must provide <strong>5 V / 5 A</strong> — a higher total USB-PD wattage alone does not establish that output.

Allow airflow around the cooler and check the fan connector's pin order. The RTC battery needs the correct connector polarity.

The camera entry identifies the module InHand tested, not every IMX219 board, lens or cable. Check the FPC width, contact orientation and board configuration.

Mini DisplayPort (J9) carries a DP signal only: an HDMI display needs an active Mini DP-to-HDMI adapter, one with a built-in DP-to-HDMI conversion chip.

PCIe devices reach J10 through an FPC cable, so each one also needs a breakout board. PCIe is off by default and appears only once its boot overlay is enabled.

Purchase availability is listed in the [InHand store](https://inhandgo.com/).

### 40-pin HAT compatibility {#accessories-hat-compatibility}

The Mo 68A has a 40-pin header for expansion boards. This page explains which HATs fit, which pins to check before you connect one, and how to enable the HAT's function in software.

#### What fits {#accessories-hat-compatibility--what-fits}

J11 is a 40-pin, 2.54 mm header with the standard HAT outline and pin numbering. Signal pins use 3.3 V logic; pins 2 and 4 supply 5 V.

The same outline and the same pin count do not mean a HAT is compatible. Check the electrical levels and the required software before you connect it.

#### Pins to check {#accessories-hat-compatibility--pins-to-check}

| Pins | Function |
| --- | --- |
| 3, 5 | I2C0 |
| 8, 10 | UART5 |
| 12, 35, 38, 40 | I2S |
| 19, 21, 23, 24, 26 | SPI5 |
| 32 | PWM (ECAP0) |
| 33 | PWM (PWM5_B) |
| 11, 15, 22 | WKUP GPIO |
| 27, 28 | WKUP I2C0 — shared with the power-management chip; do not connect devices to them and do not scan this bus |

!!! warning "warning"

    Signal pins are 3.3 V and do not tolerate 5 V. Pins 2 and 4 are 5 V outputs for powering an expansion board, not signal pins.

Before you map the pins of a HAT:

- HAT documentation often uses BCM numbers such as GPIO17. These are not Linux GPIO numbers. Look the pin up by its physical position in [GPIO &amp; peripherals](#application-development-gpio-and-peripherals).
- A HAT that needs a different pin function needs its own device tree overlay.
- Do not expect the board to detect the HAT automatically. We have no evidence that the system reads the HAT's identification EEPROM; you configure the overlay yourself.

#### Turn on the function {#accessories-hat-compatibility--turn-on-the-function}

Which software step a HAT needs depends on its type:

| HAT | What you need to do |
| --- | --- |
| Uses I2C0, UART5, SPI5 or PWM on the pins above | Nothing — these work by default |
| WM8960 I2S audio HAT | Add the overlay listed below |
| Uses all its signal pins as plain GPIO | Add `ti/k3-j721s2-mo68a-rpi-hdr-gpio.dtbo`; the header then carries no I2C0, UART5, I2S, SPI5 or PWM on those pins |

The image ships its overlays in `/boot/dtb/ti/`, and you write each one as `ti/<file name>`. All overlays go on a single `name_overlays` line in `/boot/uEnv.txt`. Keep `ti/k3-j721s2-vision-apps.dtbo` on that line — it is required for on-board AI inference.

1. Read the HAT documentation. Note which interfaces it uses and which overlay it needs.
2. Edit `name_overlays` in `/boot/uEnv.txt` as root. Add the overlay, keeping all names on the same line and `ti/k3-j721s2-vision-apps.dtbo` in place. For the WM8960 audio HAT:

```ini
name_overlays=ti/k3-j721s2-vision-apps.dtbo ti/k3-j721s2-mo68a-wm8960-audio-hat.dtbo
```

3. Save the file and run `sync`.
4. Power the board off.
5. Connect the HAT to J11.
6. Power on and boot the board.
7. Check that the HAT's function works, for example that its device is detected.

See [Device tree overlays](#system-configuration-device-tree-overlays) for the full procedure and the rest of the overlay set.

#### Add-ons that we have checked {#accessories-hat-compatibility--add-ons-that-we-have-checked}

| Add-on | Status | How to use it |
| --- | --- | --- |
| PoE HAT (802.3af/at) | Tested | The upstream switch or injector must support 802.3af or 802.3at, and the HAT's 4-pin header must align with J4 on the board. See [Network](#mo-os-network). |
| WM8960 I2S audio HAT | Overlay included | Add `ti/k3-j721s2-mo68a-wm8960-audio-hat.dtbo` to `name_overlays` |
| Other HATs | Not tested | Check pins and overlay support yourself |

We have not tested any HAT beyond the two listed. An unlisted HAT may work, but we cannot confirm it.

#### Before you connect a HAT {#accessories-hat-compatibility--before-you-connect-a-hat}

Work through this list:

1. Check the HAT's pin use. If it drives pins 27 or 28, do not use it with this board.
2. Plan for cooling. The board needs active cooling, and the fan sits above the board. Leave enough height and airflow for both, and confirm against the drawings on the [Mechanical](#hardware-development-mechanical) page.
3. Power the board off before you connect or disconnect the HAT.
4. Budget the 5 V supply. The 5 V on pins 2 and 4 is shared with the whole board, so count the HAT's consumption against the total 5 V / 5 A input.

#### Related pages {#accessories-hat-compatibility--related-pages}

- [Accessories](#accessories)
- [GPIO &amp; peripherals](#application-development-gpio-and-peripherals)
- [Device tree overlays](#system-configuration-device-tree-overlays)

## FAQ — Mo 68A {#faq}

Quick answers to common questions about the Mo 68A. Each answer links to the page with the details.

### The display stays black {#faq--the-display-stays-black}

J9 is a mini DisplayPort connector and outputs DisplayPort signals only. An HDMI monitor needs an active Mini DisplayPort to HDMI cable with a conversion chip; a passive adapter does not work. If you have enabled the DSI overlay but connected no display to J24, the mini DisplayPort output is off as well. See [Display &amp; audio](#mo-os-display-and-audio).

### My NVMe drive or PCIe network card is not found {#faq--my-nvme-drive-or-pcie-network-card-is-not-found}

PCIe is disabled by default. The SoC has one 4-lane SerDes, and eDP, PCIe and USB 3.0 can be enabled at most two at a time. Add one of these two overlays to `name_overlays` in `/boot/uEnv.txt` — at most one of them:

- `ti/k3-j721s2-mo68a-disable-usbss-for-pcie.dtbo` — gives up USB 3.0 SuperSpeed, keeps the mini DisplayPort output.
- `ti/k3-j721s2-mo68a-disable-edp-for-pcie.dtbo` — gives up the mini DisplayPort output, keeps USB 3.0 SuperSpeed.

Save, then reboot for the change to take effect. J10 is a 16-pin FPC connector, so an NVMe drive or PCIe card also needs an adapter board. See [SerDes: eDP, PCIe and USB 3.0](#system-configuration-serdes).

### Is there Wi-Fi or Bluetooth on the board? {#faq--is-there-wi-fi-or-bluetooth-on-the-board}

No, the board has no wireless. The adapters we have verified are the USB MediaTek MT7921AU (EDUP EP-AX1678) and the PCIe Intel AX210; the firmware for both is already in the image. See [Network](#mo-os-network) and [Supported accessories](#accessories-supported-accessories).

### Can I connect two MIPI cameras? {#faq--can-i-connect-two-mipi-cameras}

No, not on the current boards. On the current Mo68A-4G-DC and Mo68A-8G-DC, J24 is DSI and J25 is CSI-2; board resistors decide this, and an overlay cannot change it. Run this to see which model your board is:

```bash
sudo onie-tlv-read
```

The second camera input can be a USB camera. See [Camera &amp; video](#application-development-camera-and-video).

### Inference fails as soon as I create a session: "Create state function failed. Return value:-1" {#faq--inference-fails-as-soon-as-i-create-a-session-create-state-function-failed-return-value-1}

There are two common causes. You did not run with `sudo` — C7x-MMA inference needs root — or the model was compiled with a different edgeai-tidl-tools version. Recompile the model with the tag listed as `TIDL_TAG` in `/etc/inhand-release`. See [Known issues &amp; error reference](#application-development-ai-known-issues).

### Which edgeai-tidl-tools version should I use? {#faq--which-edgeai-tidl-tools-version-should-i-use}

Run `cat /etc/inhand-release` and read `TIDL_TAG`; firmware V1.1.1 uses `11_02_17_00`. Use the same tag on your computer, set `SOC` to `J721S2`, and work on Ubuntu 22.04 with Python 3.10. See [Set up the toolchain](#application-development-ai-toolchain).

### Is 8 TOPS delivered by two inference cores? {#faq--is-8-tops-delivered-by-two-inference-cores}

No. The TI TDA4VE88 has two C7x DSPs, but only one of them has MMA, and the 8 TOPS come from that one. TIDL models run on C7x_1/MMA; the second DSP is not a second equivalent inference engine. See [Inference APIs](#application-development-ai-inference-apis).

### Which power supply should I use? {#faq--which-power-supply-should-i-use}

A USB Type-C adapter that delivers 5 V / 5 A. Check the current the adapter provides on its 5 V setting, not just its total wattage. See [Power &amp; thermal](#hardware-development-power-and-thermal).

### Do I need a fan? {#faq--do-i-need-a-fan}

Yes. The specification requires active cooling, and the fan connects to J7 (5 V, 4-pin). The kernel controls the fan speed automatically. In our tests, with both DSPs and both CPU cores fully loaded, we recorded a chip temperature of 101.76 °C; the allowed ambient temperature range is 0 to 50 °C. See [Power &amp; thermal](#hardware-development-power-and-thermal).

### How do I log in for the first time? {#faq--how-do-i-log-in-for-the-first-time}

On first boot the serial console logs you in as root automatically and asks you to set a new password. For Armbian's default, see the [official first-login instructions](https://developer.inhand.com/docs/mo-68a/getting-started/first-boot/#without-a-profile-you-answer-the-setup-at-the-first-login); you then create your own user. The Autoconfig profile in Armbian Imager lets you set this up before the first boot. See [First boot](#getting-started-first-boot) and [Serial console](#low-level-development-serial-console).

### Is Docker installed? {#faq--is-docker-installed}

No. Install it with `sudo apt install docker.io`; it works without kernel changes. See [Containers](#application-deployment-containers).

### Can I put 5 V signals on the 40-pin header? {#faq--can-i-put-5-v-signals-on-the-40-pin-header}

No. The signal pins are 3.3 V and do not tolerate 5 V. Pins 2 and 4 are 5 V outputs for powering an expansion board. See [40-pin HAT compatibility](#accessories-hat-compatibility).

### Where is the system installed? {#faq--where-is-the-system-installed}

The microSD card is both the boot medium and the root filesystem. The board has no eMMC. See [Storage &amp; boot](#system-configuration-storage-and-boot).

### What should I send when I ask for support? {#faq--what-should-i-send-when-i-ask-for-support}

Send the contents of `/etc/inhand-release`, the serial boot log, and your board model and PCB version. See [Serial console](#low-level-development-serial-console). You can also reach us through the [contact page](https://developer.inhand.com/contact/).

### Knowledge base {#faq-knowledge-base}

Each entry describes one problem: what you see, why it happens and how to fix it.

#### An HDMI monitor stays dark {#faq-knowledge-base--an-hdmi-monitor-stays-dark}

<strong>What you see:</strong> The board has booted and you can log in over SSH or the serial console, but the HDMI monitor connected to J9 through an adapter shows nothing.

<strong>Cause:</strong> J9 is a mini DisplayPort. It carries a DP signal only, so a passive mini DP-to-HDMI adapter cannot drive the monitor.

<strong>Check:</strong> Run this on the board:

```bash
cat /sys/class/drm/card*/card*-DP-*/status
```

`connected` means the board has detected the monitor.

<strong>Fix:</strong> Use an active mini DP-to-HDMI adapter, one with a built-in conversion chip, or connect a DisplayPort monitor with a mini DP-to-DP cable. [Display &amp; audio](#mo-os-display-and-audio) covers the cable options; the 1.8 m adapter in the accessories list is tested (see [Supported accessories](#accessories-supported-accessories)).

If the screen stays dark after you change the cable, check `name_overlays` in `/boot/uEnv.txt`. The overlay `ti/k3-j721s2-mo68a-disable-edp-for-pcie.dtbo` turns J9 off to enable PCIe. [SerDes: eDP, PCIe and USB 3.0](#system-configuration-serdes) explains the combinations. A DSI overlay can also blank J9; see the next entry.

#### The mini DisplayPort output stops after you turn on the DSI display {#faq-knowledge-base--the-mini-displayport-output-stops-after-you-turn-on-the-dsi-display}

<strong>What you see:</strong> You added `ti/k3-j721s2-mo68a-dsi-rpi-7inch-panel-mipi0.dtbo` to `name_overlays` in `/boot/uEnv.txt` and rebooted. Now the monitor on J9 shows nothing.

<strong>Cause:</strong> The DSI overlay is enabled but no panel is connected to J24. The display subsystem fails to initialise, and the mini DisplayPort output stops with it.

<strong>Check:</strong> Open `/boot/uEnv.txt` and look for that overlay on the `name_overlays` line.

<strong>Fix:</strong> Pick one:

1. Power the board off, connect the panel to J24, power on, and check the display.
2. Log in over SSH or the [serial console](#low-level-development-serial-console); the monitor is not usable at this point. Edit `/boot/uEnv.txt` as root, delete the DSI overlay from the `name_overlays` line, and keep the other overlays, especially `ti/k3-j721s2-vision-apps.dtbo`. Save the file, run `sync`, and reboot.

[Device tree overlays](#system-configuration-device-tree-overlays) covers how to edit `name_overlays`. [Display &amp; audio](#mo-os-display-and-audio) describes the DSI panel setup and the J9 behaviour.

## Resource download — Mo 68A {#resource-download}

### Hardware files {#resource-download--hardware-files}

| Document | Download |
| --- | --- |
| Datasheet | [Mo68A_datasheet_V1.2-20261218.pdf](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_datasheet_V1.2-20261218.pdf) 2.6 MB |
| User manual (PDF) | [Mo68A_user_manual_V1.0-20261229.pdf](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_user_manual_V1.0-20261229.pdf) 2.7 MB |
| Schematics | [Mo68A_schematic_V1.1-20261021.pdf](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_schematic_V1.1-20261021.pdf) 1018 KB |
| 40-pin header pinout | [Mo68A_pinout_V1.0-20261028.pdf](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_pinout_V1.0-20261028.pdf) 80 KB<br>Generated from the Mo 68A User manual V1.0, section 14. |
| Mechanical drawing (2D) | [Mo68A_mechanical_drawing_V1.1-20261029.pdf](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_mechanical_drawing_V1.1-20261029.pdf) 156 KB<br>Hardware engineering V1.1 drawing supplied on 2026-10-29; original PDF, with dimensioned and side views. |
| Mechanical drawing (DXF) | [Mo68A_2d_dxf_V1.1-20261029.dxf](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_2d_dxf_V1.1-20261029.dxf) 3.0 MB<br>Hardware engineering V1.1 dimensioned mechanical drawing; original DXF. |
| 3D model (STEP) | [Mo68A_3d_model_V1.1-20261029.stp.zip](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_3d_model_V1.1-20261029.stp.zip) 17.3 MB<br>ZIP containing MO_68a_pcb_mb_v1_1.stp (123,006,892 bytes); supplied V1.1 assembly model, STEP content unchanged. |
| Component placement | [Mo68A_component_placement_V1.1-20260506.pdf](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_component_placement_V1.1-20260506.pdf) 295 KB |
| FCC Supplier's Declaration of Conformity (Part 15, Class A) | [Mo68A_fcc_sdoc_V1.0-20261207.pdf](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_fcc_sdoc_V1.0-20261207.pdf) 819 KB<br>Issued by BACL (Kunshan) for InHand Networks, Inc.; report RKSA261105002-00A. |
| FCC Part 15 Subpart B test report (Class A) | [Mo68A_fcc_test_report_V1.0-20261207.pdf](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_fcc_test_report_V1.0-20261207.pdf) 3.4 MB<br>BACL report RKSA261105002-00A, revision R1V1 (initial release). |
| ICES-003 attestation of conformity (Class A) | [Mo68A_ised_attestation_V1.0-20261207.pdf](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_ised_attestation_V1.0-20261207.pdf) 511 KB<br>BACL attestation AOC RKSA261105002-08. |
| ICES-003 Issue 7 test report (Class A) | [Mo68A_ised_test_report_V1.0-20261207.pdf](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_ised_test_report_V1.0-20261207.pdf) 3.4 MB<br>BACL report RKSA261105002-08A, revision R1V1 (initial release). |
| EMC attestation of conformity (EN 55032 Class A, EN 55035, EN IEC 61000-3-2, EN 61000-3-3) | [Mo68A_ce_emc_attestation_V1.0-20261207.pdf](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_ce_emc_attestation_V1.0-20261207.pdf) 548 KB<br>BACL attestation AOC RKSA261105002-02. Not an EU Declaration of Conformity. |
| EN 55032 / EN 55035 EMC test report (Class A) | [Mo68A_ce_emc_test_report_V1.0-20261207.pdf](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_ce_emc_test_report_V1.0-20261207.pdf) 7.4 MB<br>BACL report RKSA261105002-01A, revision R1V1 (initial release). |
| Safety attestation of conformity (EN IEC 62368-1:2024+A11:2024) | [Mo68A_ce_safety_attestation_V1.0-20261209.pdf](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_ce_safety_attestation_V1.0-20261209.pdf) 636 KB<br>BACL attestation AOC RKSA261105002-10. Not an EU Declaration of Conformity. |
| EN IEC 62368-1:2024+A11:2024 safety test report | [Mo68A_ce_safety_test_report_V1.0-20261207.pdf](https://developer.inhand.com/docs/downloads/hardware/mo68a/Mo68A_ce_safety_test_report_V1.0-20261207.pdf) 1.8 MB<br>BACL report RKSA261105002-SF. |

Every file's SHA-256 is in [SHA256SUMS.txt](https://developer.inhand.com/docs/downloads/hardware/mo68a/SHA256SUMS.txt); check downloads with `sha256sum -c SHA256SUMS.txt --ignore-missing`. Withdrawn versions are not listed.

### Software and source {#resource-download--software-and-source}

| Document | Download |
| --- | --- |
| OS image | [V1.1.1 →](https://developer.inhand.com/software/#mo-68a-images) |
| mo-models | [Board resources →](https://developer.inhand.com/models/#mo-68a) |
| mo-tools | [Board resources →](https://developer.inhand.com/tools/#mo-68a) |
| mo-examples | [Board resources →](https://developer.inhand.com/examples/#mo-68a) |
| Source code (SDK, BSP) | [github.com/inhandnet/mo68a-armbian](https://github.com/inhandnet/mo68a-armbian) |
| Certifications | [Status and documents →](https://developer.inhand.com/hardware/#certifications) |

See also the [release notes](#resource-download-release-notes) and [version map](#resource-download-version-map).

### Release notes {#resource-download-release-notes}

Firmware releases for Mo 68A, newest first. [Resource download](#resource-download) has the image and its checksum; [Version map](#resource-download-version-map) shows which component versions make up a release.

#### 1.1.1 - 2026-12-17 {#resource-download-release-notes--111---2026-12-17}

<em>One image now serves Mo68A-8G-DC and Mo68A-4G-DC.</em>

##### Added {#resource-download-release-notes--added}

- Support Mo68A-4G-DC.

#### 1.1.0 - 2026-12-08 {#resource-download-release-notes--110---2026-12-08}

<em>First official release.</em>

### Version map {#resource-download-version-map}

A Mo 68A image ships a bootloader, a kernel, a Debian desktop system, and TI's device firmware and TIDL runtime, all under a single firmware version.

#### Read the versions off Mo 68A {#resource-download-version-map--read-the-versions-off-mo-68a}

`/etc/inhand-release` holds the firmware version, the TI SDK release, the TIDL tag, and the sources the image was built from:

```bash
cat /etc/inhand-release
```

```text
# PLEASE DO NOT EDIT THIS FILE
MODEL_NAME=Mo68A
FIRMWARE_VERSION=1.1.1
BUILD_TIMESTAMP=2026-12-15T11:34:55Z
TI_SDK_VERSION=11.01.00.03
TIDL_TAG=11_02_17_00
ARMBIAN_UPSTREAM_COMMIT=1890d7f6566a65202f73730b469d024c20f863b8
MO68A_ARMBIAN_COMMIT=23b0e3852c93077d9009c5e46134f391536b2f63
TI_SDK_ARTIFACT_SHA256=e55872b726cfffd79f8f6f9184e2250f5176898a3268d016a3f199afdd4679ec
```

The last three lines name what the image was built from: the Armbian upstream commit, the Mo 68A build repository commit, and the checksum of the TI SDK artifact unpacked into it.

The kernel version:

```bash
uname -r
```

The distribution release:

```bash
cat /etc/os-release
```

The Armbian release:

```bash
cat /etc/armbian-release
```

The U-Boot release:

```bash
strings /proc/device-tree/chosen/u-boot,version
```

Together they describe one image. Firmware V1.1.1 reports:

| Component | Value |
| --- | --- |
| Firmware | `1.1.1` |
| TI SDK release | `11.01.00.03` |
| TIDL tag | `11_02_17_00` |
| Kernel | `6.12.35-vendor-k3-mo68a` |
| Distribution release | `13 (trixie)` |
| Armbian release | `26.02.0-trunk` |
| Bootloader | U-Boot `2025.01` |

#### TIDL_TAG is the edgeai-tidl-tools tag your PC must use to compile models {#resource-download-version-map--tidl_tag-is-the-edgeai-tidl-tools-tag-your-pc-must-use-to-compile-models}

On your PC you use `edgeai-tidl-tools` to compile models, then run inference on Mo 68A. You must check it out at the same tag as the `TIDL_TAG` in `/etc/inhand-release`. Compile with any other tag and the model will not load. [Set up the toolchain](#application-development-ai-toolchain) covers installing `edgeai-tidl-tools` on the PC at that tag.
