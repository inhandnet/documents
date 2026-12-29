# Mo 68A Quick Start Guide {#getting-started}

From unboxing the Mo 68A to your first AI inference in about 10 minutes.

- [Preparation](#getting-started-preparation) — Mo 68A: Power, required cooling, SD card, access options and optional accessories.
- [Install the OS](#getting-started-install-os) — Mo 68A: Write the Debian image to a microSD card.
- [First boot](#getting-started-first-boot) — Mo 68A: Finish the Armbian setup and connect over SSH.
- [Run your first NPU demo](#getting-started-first-npu-demo) — Mo 68A: Run the TIDL example models on the C7x-MMA.
- [Next steps](#getting-started-next-steps) — Mo 68A: Where to go once the board is up.

## Preparation {#getting-started-preparation}

Mo 68A boots from a microSD card. Decide how you will reach the board for its first login, then gather the items for that choice.

### Choose your use case {#getting-started-preparation--choose-your-use-case}

First-login setup runs once, on the console you are connected to — unless an Armbian Imager first-boot profile already answered it when you wrote the card.

| Use case | What you connect | Where you run first-login setup |
| --- | --- | --- |
| <strong>Desktop</strong> | Monitor, USB keyboard and mouse | On the board's own screen |
| <strong>Headless</strong> | USB-to-UART adapter to your computer | In a serial terminal on your computer |

Either way, SSH is enabled by default once the board is on the network.

### Required items {#getting-started-preparation--required-items}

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

### Display options {#getting-started-preparation--display-options}

Mini DisplayPort (J9) carries a DP signal only, so the cable you buy depends on the input your monitor has.

| Monitor input | What to use |
| --- | --- |
| DisplayPort | A Mini DP-to-DP cable |
| HDMI | An <strong>active</strong> Mini DP-to-HDMI adapter, with a built-in DP-to-HDMI conversion chip |

!!! note "note"

    A passive Mini DP-to-HDMI adapter does not work on Mo 68A. If an HDMI monitor stays dark, check this first.

### Choosing a microSD card {#getting-started-preparation--choosing-a-microsd-card}

<strong>16 GB</strong> is the minimum, rated <strong>Class 10 / UHS-I</strong>. A larger card leaves room for updates, AI models and your own data. Writing the image erases the card, so copy off anything you want to keep.

### Preparing the serial console {#getting-started-preparation--preparing-the-serial-console}

For a headless setup, install a serial terminal before you power the board on, so that you capture the whole boot log.

<strong>Port settings:</strong> 115200 baud, 8 data bits, no parity, 1 stop bit, no flow control.

```bash
# Linux
minicom -D /dev/ttyUSB0 -b 115200

# macOS
screen /dev/cu.usbserial-* 115200
```

The device paths are examples; use the one your system assigns. On Windows, use PuTTY or Tera Term and select the adapter's COM port.

### Optional accessories {#getting-started-preparation--optional-accessories}

Prepare these only if you need them.

| Accessory | Specification | What it is for |
| --- | --- | --- |
| RTC battery | CR2032, 2-pin JST SH plug, 1.0 mm pitch | Keeps the clock while the board is powered off |
| Camera module | MIPI CSI-2, such as IMX219 | The camera and AI examples |
| USB Wi-Fi adapter | Wi-Fi 6, MediaTek MT7921AU chipset | Wireless networking without an Ethernet cable |

#### PCIe expansion {#getting-started-preparation--pcie-expansion}

PCIe reaches the board through J10, an FPC connector, so each device also needs a breakout board.

| Accessory | Specification | What it is for |
| --- | --- | --- |
| PCIe M.2 breakout board | Connects to J10 by FPC cable | Carries the M.2 card |
| NVMe SSD | M.2, PCIe Gen3 x1 | Storage beyond the microSD card |
| Wi-Fi 6E card | M.2 2230 A+E key, such as Intel AX210, plus two antennas | Wireless networking over PCIe |

PCIe is off by default, and turning it on means giving up Mini DisplayPort or USB 3.0. [SerDes](https://developer.inhand.com/docs/mo-68a/system-configuration/serdes/) covers the three combinations and how to switch between them.

[Accessories](https://developer.inhand.com/docs/mo-68a/accessories/) lists the part InHand tested for each item here and above.

## Install the OS {#getting-started-install-os}

Mo boards boot from a microSD card. You write the OS image to the card on your computer, then put the card in the board.

!!! warning "warning"

    Writing the image erases everything on the card.

### 1. Download the image {#getting-started-install-os--1-download-the-image}

Get the latest image from the [InHand Resource Center](https://www.inhand.com/en/resources-center/#/IndustrialDigitalization/AISingleBoardComputer/MO68A).

Check the download before you write it. Print its SHA-256. This example uses firmware V1.1.0:

```bash
sha256sum Armbian-Mo68A_1.1.0_Mo68a_trixie_vendor_6.12.35_xfce_desktop.img.xz
```

It must match the SHA-256 published for that release on [Software](https://developer.inhand.com/software/#mo-68a-images), under <strong>File details and verification</strong>. If it does not, the download is incomplete or damaged — download it again.

### 2. Write the image with Armbian Imager {#getting-started-install-os--2-write-the-image-with-armbian-imager}

1. Download and install [Armbian Imager](https://imager.armbian.com/) (choose the version for your operating system: Windows, macOS or Linux).

    ![Downloading and installing Armbian Imager on Windows](images/mo68a-quick-c50298bbf52a826a.gif)

2. Click <strong>Use Custom Image</strong>, select the downloaded OS image, then click <strong>Open</strong>.

    ![Armbian Imager: click Use Custom Image, select the Mo 68A OS image, and click Open](images/mo68a-quick-1b02d6357917477e.gif)

3. Insert the microSD card into a card reader and connect the reader to your computer. In <strong>Storage</strong>, select your microSD card. Check the device name and capacity to make sure you choose the correct card.

    ![Armbian Imager: select the microSD card, review Confirm Selection and pick an Autoconfig profile](images/mo68a-quick-7b5ebb86ac132767.gif)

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

    ![Armbian Imager: write and verify the microSD card, then click Done](images/mo68a-quick-37cfa4a1f58a4c15.gif)

5. Remove the card safely.

With the card written, continue at [First boot](#getting-started-first-boot) — connect the board, power it on and finish the setup.

To create an image from source, see [Build from source](https://developer.inhand.com/docs/mo-68a/low-level-development/build-from-source/).

## First boot {#getting-started-first-boot}

With the image written, choose how you will run the board, connect it, power it on and finish the setup — from the Armbian Imager first-boot profile on the card, or by hand at the first login.

### 1. Choose your use case {#getting-started-first-boot--1-choose-your-use-case}

The board can run as a desktop computer or a headless computer. That choice decides what you connect, where you finish the setup and how you use the board afterwards.

#### Run as a desktop computer {#getting-started-first-boot--run-as-a-desktop-computer}

- <strong>Connect</strong> a monitor, a keyboard, a mouse and an Ethernet cable; optionally a USB-to-UART adapter to watch the boot log.
- <strong>Finish the setup</strong> at the board's own console — skipped if the card carries a complete first-boot profile.
- <strong>Work</strong> in its Xfce desktop environment.

#### Run as a headless computer {#getting-started-first-boot--run-as-a-headless-computer}

- <strong>Connect</strong> a USB-to-UART adapter and an Ethernet cable.
- <strong>Finish the setup</strong> over the serial console — skipped if the card carries a complete first-boot profile.
- <strong>Access</strong> the board over SSH from another computer.

### 2. Connect the board {#getting-started-first-boot--2-connect-the-board}

Connect everything before power — plugging a peripheral into a powered board can damage the board or the peripheral.

![Mo 68A board from above with every connector labelled by its reference designator: J7 fan, J23 microSD, J9 mini DisplayPort, J2 and J3 USB, J1 Ethernet, J6 debug UART, J5 USB-C power](images/mo68a-quick-6e982a39e3500686.webp)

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

If you connected the adapter, open the serial terminal before power too, or the early boot log is gone by the time the port opens; see [Serial console](https://developer.inhand.com/docs/mo-68a/low-level-development/serial-console/) for the settings.

### 3. Power on {#getting-started-first-boot--3-power-on}

Plug the adapter into J5, then into mains. The LED (D1) turns red immediately and goes solid green once the system is ready.

### 4. Finish the setup {#getting-started-first-boot--4-finish-the-setup}

#### With a complete first-boot profile, there is no setup to do {#getting-started-first-boot--with-a-complete-first-boot-profile-there-is-no-setup-to-do}

A profile that carries the root password, the user account, the locale and the timezone completes the setup on its own, and the board is ready to use.

As a desktop computer the board comes straight up on the Xfce desktop.

As a headless computer it comes up at a root shell on the serial console, with SSH ready — continue at [Connect over SSH](#getting-started-first-boot--5-connect-over-ssh) with the account from the profile.

#### Without a profile, you answer the setup at the first login {#getting-started-first-boot--without-a-profile-you-answer-the-setup-at-the-first-login}

On the first boot the console logs in as `root` by itself and Armbian's setup runs straight away. The keyboard is a QWERTY layout at this stage. The setup asks you to:

1. Set a new root password. For Armbian's published default, see the [official first-login instructions](https://developer.inhand.com/docs/mo-68a/getting-started/first-boot/#without-a-profile-you-answer-the-setup-at-the-first-login).
2. Choose the default shell, `bash` or `zsh`.
3. Create a regular user account with `sudo` rights — use it for day-to-day work and keep `root` for administration.
4. Set the system locale and timezone.

Once it finishes, as a desktop computer the board starts the Xfce desktop. As a headless computer it leaves you at a shell prompt on the serial console, with SSH ready — continue at [Connect over SSH](#getting-started-first-boot--5-connect-over-ssh) with the account you just created.

### 5. Connect over SSH {#getting-started-first-boot--5-connect-over-ssh}

SSH is enabled by default, and the board takes its address over DHCP unless a first-boot profile gave it a fixed one. Find the address on the board:

```bash
ip addr show
```

Then from your computer:

```bash
ssh "${BOARD_USER:?Set BOARD_USER}@${BOARD_IP:?Set BOARD_IP}"
```

Set both variables on your computer first: `BOARD_USER` is the account from the setup or from the first-boot profile, and `BOARD_IP` is the address from the previous step. If either variable is unset, the command stops and names the variable you still have to set.

### 6. Check the system {#getting-started-first-boot--6-check-the-system}

These report what the board is running:

```bash
uname -r                  # kernel version
cat /etc/inhand-release   # model and versions
lsblk                     # partitions
ip addr show              # network interfaces and addresses
timedatectl status        # time and timezone
```

With the board up, continue at [Run your first NPU demo](#getting-started-first-npu-demo).

## Run your first NPU demo {#getting-started-first-npu-demo}

This runs TI's example models on Mo 68A and reports how much of each one TIDL offloaded to the C7x-MMA. It is the quickest way to confirm the accelerator works end to end before you put your own model on it.

Compile the models on an x86 PC first, then transfer them and their compiled model artifacts to Mo 68A for on-device inference. [Set up the toolchain](https://developer.inhand.com/docs/mo-68a/application-development/ai/toolchain/) and [Compile your own model](https://developer.inhand.com/docs/mo-68a/application-development/ai/compile-your-own-model/) cover those steps.

### 1. Clone edgeai-tidl-tools on Mo 68A {#getting-started-first-npu-demo--1-clone-edgeai-tidl-tools-on-mo-68a}

The image ships with the TIDL runtime libraries preinstalled, but not the repository. Read `TIDL_TAG` off Mo 68A and check out that tag:

```bash
cat /etc/inhand-release
```

Set `TIDL_TAG` yourself to the tag the file shows, then run the commands. The check stops the block while the variable is empty:

```bash
: "${TIDL_TAG:?Set TIDL_TAG first}" && cd ~ && git clone https://github.com/TexasInstruments/edgeai-tidl-tools.git && cd edgeai-tidl-tools && git checkout "$TIDL_TAG"
```

### 2. Setup environment variables {#getting-started-first-npu-demo--2-setup-environment-variables}

```bash
export SOC=J721S2
```

### 3. Transfer compiled model artifacts {#getting-started-first-npu-demo--3-transfer-compiled-model-artifacts}

Run this on the PC, where the models were compiled. Set `BOARD_USER` yourself to the account you created for the board and `BOARD_IP` to its address. The checks stop the pipeline while either variable is empty:

```bash
: "${BOARD_USER:?Set BOARD_USER first}" && \
: "${BOARD_IP:?Set BOARD_IP first}" && \
cd ~/edgeai-tidl-tools/runtimes/examples && \
tar -czf - data/ model-artifacts/ \
  | ssh "$BOARD_USER@$BOARD_IP" \
      "cd ~/edgeai-tidl-tools/runtimes/examples && tar -xzf -"
```

### 4. Run the example models {#getting-started-first-npu-demo--4-run-the-example-models}

On Mo 68A, run inference with each runtime. Inference on the C7x-MMA needs root:

```bash
cd ~/edgeai-tidl-tools/runtimes/examples/python/basic_example
sudo python3 basic_example.py --config ./config.yaml -r onnxrt   --infer
sudo python3 basic_example.py --config ./config.yaml -r tflitert --infer
```

Outputs will be saved in `~/edgeai-tidl-tools/runtimes/examples/python/basic_example/outputs/{model_name}/offload/frame_{frame_num}/`.

### 5. Check how much was offloaded {#getting-started-first-npu-demo--5-check-how-much-was-offloaded}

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

## Next steps {#getting-started-next-steps}

Getting started ends here. Where you go next depends on what you are building:

| You want to | Start at |
| --- | --- |
| Run pre-compiled models | [Pre-compiled models](https://developer.inhand.com/docs/mo-68a/application-development/ai/model-hub/) — object and face detection, human pose and semantic segmentation, under `/opt/model_zoo` |
| Build an application around a model | [YOLO: from detections to business events](https://developer.inhand.com/docs/mo-68a/application-development/ai/tutorial-yolo/) — detecting people in a video clip and emitting zone-occupancy events |
| Call a model from your own code | [Inference APIs](https://developer.inhand.com/docs/mo-68a/application-development/ai/inference-apis/) — TIDL from Python, through ONNX Runtime or TFLite Runtime |
| Compile a model of your own | [Set up the toolchain](https://developer.inhand.com/docs/mo-68a/application-development/ai/toolchain/), then [Compile your own model](https://developer.inhand.com/docs/mo-68a/application-development/ai/compile-your-own-model/) — both run on an x86 PC |
| See how fast a model runs | [Performance &amp; benchmarks](https://developer.inhand.com/docs/mo-68a/application-development/ai/benchmarks/) — measured times for every model the image ships, and how to benchmark your own |
| Capture from a camera | [Camera &amp; video](https://developer.inhand.com/docs/mo-68a/application-development/camera-and-video/) — CSI-2 capture, sensor setup and GStreamer preview |
| Use the 40-pin header | [GPIO &amp; peripherals](https://developer.inhand.com/docs/mo-68a/application-development/gpio-and-peripherals/) — two GPIO domains, SPI, UART, I2C and PWM |
| Turn on a peripheral that is off by default | [Device tree overlays](https://developer.inhand.com/docs/mo-68a/system-configuration/device-tree-overlays/) — the overlays the image ships and how to enable one |
| Add an NVMe SSD or a PCIe Wi-Fi card | [SerDes](https://developer.inhand.com/docs/mo-68a/system-configuration/serdes/) — PCIe is off by default; turning it on means giving up Mini DisplayPort or USB 3.0 |
| Get on the network | [Network](https://developer.inhand.com/docs/mo-68a/mo-os/network/) — Ethernet, PoE and Wi-Fi adapters |
| Run containers | [Containers](https://developer.inhand.com/docs/mo-68a/application-deployment/containers/) — installing and running Docker |
| Build the image yourself | [Build from source](https://developer.inhand.com/docs/mo-68a/low-level-development/build-from-source/) — the Armbian build, on an x86_64 Ubuntu 22.04 host |
