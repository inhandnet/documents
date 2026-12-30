# EC3000 Burning Guide

## 1. Required Tools and Accessories

### 1.1. USB Type-C Cable

<p align="center"><img src="./img/en/01-usb-type-c-cable.png" alt="USB Type-C Cable" width="50%"></p>

### 1.2. Phillips Screwdriver

<p align="center"><img src="./img/en/02-screwdriver.png" alt="Phillips Screwdriver" width="50%"></p>

### 1.3. 2-Pin Header

<p align="center"><img src="./img/en/03-pin-header.png" alt="2-Pin Header" width="50%"></p>

### 1.4. Rockchip USB Driver

`DriverAssitant_v5.14.zip`

### 1.5. Rockchip Flashing Tool

`RKDevTool_Release_v3.18.zip`

## 2. Remove the Device Top Cover

> **Note**: Disconnect the power supply from the device before removing the cover.

### 2.1. Remove the Front Panel Screws

<p align="center"><img src="./img/en/04-front-panel-screws.png" alt="Remove the Front Panel Screws" width="70%"></p>

### 2.2. Remove the Rear Panel Screws

<p align="center"><img src="./img/en/05-rear-panel-screws.png" alt="Remove the Rear Panel Screws" width="70%"></p>

### 2.3. Remove the Top Cover

<p align="center"><img src="./img/en/06-top-cover.png" alt="Remove the Top Cover" width="70%"></p>

## 3. Enter Flashing Mode

### 3.1. Install the Driver

Extract `DriverAssitant_v5.14.zip`, open the `DriverAssitant_v5.14` folder, and double-click `DriverInstall.exe`.

<p align="center"><img src="./img/en/07-driver-folder.png" alt="Install the Driver" width="408"></p>

<p align="center"><img src="./img/en/08-driver-install.png" alt="Install the Driver" width="399"></p>

### 3.2. Connect the USB Cable

Use a USB Type-C cable to connect the EC3000 device to a Windows PC.

<p align="center"><img src="./img/en/09-usb-connection.png" alt="Connect the USB Cable" width="70%"></p>

### 3.3. Short the Hardware Watchdog Jumper

Insert the jumper onto J1.

<p align="center"><img src="./img/en/10-j1-jumper.png" alt="Short the Hardware Watchdog Jumper" width="70%"></p>

### 3.4. Launch the Flashing Tool

Extract `RKDevTool_Release_v3.18.zip`, open the `RKDevTool_v3.18_for_window` folder, and double-click `RKDevTool.exe`.

<p align="center"><img src="./img/en/11-rkdevtool-folder.png" alt="Launch the Flashing Tool" width="397"></p>

<p align="center"><img src="./img/en/12-rkdevtool-start.png" alt="Launch the Flashing Tool" width="100%"></p>

### 3.5. Press and Hold K1

Press and hold K1, then connect the power supply to the device.

<p align="center"><img src="./img/en/13-press-k1.png" alt="Press and Hold K1" width="70%"></p>

### 3.6. Enter Loader Mode

After the device is powered on, the flashing tool will display Found One LOADER Device.

<p align="center"><img src="./img/en/14-loader-device-found.png" alt="Enter Loader Mode" width="100%"></p>

## 4. Flash the Firmware

### 4.1. Erase (Optional)

> **WARNING**: EraseAll deletes the serial number, MAC addresses, model, and module information of the device. You cannot restore this information yourself, and functions such as cellular communication will be affected. Erase the device only when it is really necessary, for example before flashing firmware that you built from the SDK. For normal flashing, skip this step.

Click Advanced Function, and then click EraseAll. After a complete erase, the device will no longer contain its factory provisioning information.

<p align="center"><img src="./img/en/15-advanced-function.png" alt="Erase (Optional)" width="100%"></p>

<p align="center"><img src="./img/en/16-erase-all.png" alt="Erase (Optional)" width="100%"></p>

<p align="center"><img src="./img/en/17-erase-done.png" alt="Erase (Optional)" width="100%"></p>

### 4.2. Select the Firmware Image

If the downloaded firmware package is a `.zip` archive, extract it first to obtain the `EC3000-BURN-*.img` file.

Click Upgrade Firmware, then click Firmware, and select the extracted `EC3000-BURN-*.img`.

<p align="center"><img src="./img/en/18-upgrade-firmware-tab.png" alt="Select the Firmware Image" width="100%"></p>

<p align="center"><img src="./img/en/19-select-firmware.png" alt="Select the Firmware Image" width="100%"></p>

<p align="center"><img src="./img/en/20-firmware-files.png" alt="Select the Firmware Image" width="418"></p>

<p align="center"><img src="./img/en/21-firmware-loaded.png" alt="Select the Firmware Image" width="100%"></p>

### 4.3. Flash the Firmware

Click Upgrade and wait for the flashing process to complete.

<p align="center"><img src="./img/en/22-upgrade.png" alt="Flash the Firmware" width="100%"></p>

<p align="center"><img src="./img/en/23-upgrade-done.png" alt="Flash the Firmware" width="100%"></p>

### 4.4. Finish the Flashing Process

After flashing is complete, disconnect the power supply and the USB cable from the device, remove the jumper from J1, and then reinstall the top cover.

> **Note**: If the jumper is left on J1, the hardware watchdog remains disabled.
