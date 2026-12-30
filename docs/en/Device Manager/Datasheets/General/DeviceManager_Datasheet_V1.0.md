<div style="width: 100%;height: 100%;background: url(images/DM.jpg); background-size: 100% 100%;">
  <div style="height:75%;">
    <div style="width:35%; padding: 40px 40px">
      <img src="images/logo.png" alt="logo" />
    </div>
    <div style="font-size: 28px; font-weight: bold; color:#000;text-align: center; margin-bottom: 60px;">
      Simple and efficient device management solution
    </div>
  </div>
  <div style="padding-left: 40px;">
    <div style="font-size: 40px; font-weight: bold; color:#000;margin-bottom: 30px;">
      Device Manager Platform
    </div>
    <div style="text-align: center;">
      <div style="display: flex; flex-wrap: wrap; gap: 16px; ">
        <div style="width: 200px;background-color: #4CAF50; color: white; padding: 8px 8px; border-radius: 6px; font-size: 18px;">· MQTT Access</div>
        <div style="width: 200px;background-color: #4CAF50; color: white; padding: 8px 8px; border-radius: 6px; font-size: 18px;">· Massive Devices</div>
      </div>
      <div style="display: flex; flex-wrap: wrap; gap: 16px;margin-top:16px">
        <div style="width: 200px;background-color: #4CAF50; color: white; padding: 8px 8px; border-radius: 6px; font-size: 18px;">· RESTful API</div>
        <div style="width: 200px;background-color: #4CAF50; color: white; padding: 8px 8px; border-radius: 6px; font-size: 18px; ">· Secure Encryption</div>
      </div>
    </div>
  </div>
</div>

<div style="page-break-after: always;"></div>

# <span style="color: green;">1. Product Overview</span>

Device Manager is a next-generation IoT device management cloud platform independently developed and operated by InHand Networks. Through a visual user interface and simple workflows, the Device Manager platform enables users to conveniently manage and monitor InHand hardware devices such as routers and gateways, achieve rapid device integration, and perform one-click management of massive device fleets. Device Manager provides a public cloud SaaS service by default (China: iot.inhand.com.cn; international: iot.inhandnetworks.com) and also supports on-premises/dedicated deployment. For specific server resource configurations and delivery plans, please contact sales. Cloud deployment provides an easy "use-and-go" experience, allowing users to focus on core business and empowering enterprise growth.

## <span style="color: green;">Core Value</span>

- **Rich Device Management**: Device Manager provides rich capabilities suitable for a wide range of industry scenarios.
- **Worldwide Remote Management**: Manage InHand hardware devices distributed globally without leaving your office, saving time and effort.
- **Multi-Role Permission Control**: Allows IT and OT teams to collaborate efficiently from anywhere.
- **MQTT Protocol Access**: The platform supports MQTT only for device access.
- **Low-Bandwidth & Massive Scale**: Suitable for field environments with low bandwidth and high latency; supports massive device access and cloud-based management.
- **RESTful API Integration**: Provides RESTful API interfaces for secondary development and rapid integration with other service systems.
- **End-to-End Security**: CA certification, data encryption, user authentication, and access control, together with multiple integrated security mechanisms on both platform and devices, ensure network and data transmission security.

<div style="page-break-after: always;"></div>


# <span style="color: green;">2. Software Specifications</span>

| Category/Parameter | Specification |
| --- | --- |
| <span style="color: green;">**Device Management**</span> | |
| Information Management | Device serial number, model, firmware version, configuration status, signal strength, IMSI, IMEI, ICCID, etc. |
| Configuration Update | Single-device/batch remote configuration, task distribution management, and remote device reboot control |
| Firmware Upgrade | Single-device/batch firmware upgrades and upgrade task management |
| Remote Operations | Single-device/batch remote configuration (including configuration templates and export), batch firmware upgrade (progress, cancel, failure retry), reboot, forced offline, Remote Web, and tunnel (tunnel availability by plan, subject to sales confirmation) |
| Remote Web | Remote access to routers and remote router configuration modification |
| Edge Computing | Edge SDK installation, edge application installation, and remote updates of application configurations |
| Log Viewing | View device logs |
| <span style="color: green;">**Device Monitoring**</span> | |
| Statistical Analysis | Device traffic usage analysis, device online status analysis, and multi-dimensional cellular signal quality analysis |
| Event Alerts | Alert push for device online/offline events, traffic alarms, dual-SIM switching, link backup, and port status events |
| GIS Map | Manage and track device locations |
| Task Tracking | Manage system runtime tasks of all devices and track task status and progress online |
| Group Management | Group and manage devices on demand |
| <span style="color: green;">**System Management**</span> | |
| User Management | Manage system user accounts and support multi-user device management |
| Permission Management | Customize user device permissions for secure device management |
| Integration Services | Rapid integration with third-party services |
| System Settings | Personal information settings |
| System Logs | Online tracking of system logs |

## <span style="color: green;">Platform Capacity and Limits</span>

- **Device limit:** No per-organization device limit is set. Deployments such as 1,200 devices are within the platform design scope (the platform design target is million-level access).
- **Batch task scale:** Batch configuration and batch firmware upgrade have no device-count limit. Tasks enter the platform task queue and are dispatched in batches: 200 devices per batch are written to the database, up to 300 devices execute concurrently, and 20 devices are started per second.
- **Failure retry:** Failed tasks are scanned and retried every 60 seconds for up to about 10 times; after that, they can be retried manually in the task list.
- **Task timeouts:** The default timeout is 3 minutes per device for configuration delivery and 30 minutes per device for firmware upgrade.
- **Offline devices:** Offline devices do not occupy concurrency; delivery resumes automatically after they come online.
- **Batch query:** A single batch query of device configurations supports up to 100 devices.

## <span style="color: green;">License and Technical Support</span>

- The platform currently has no License authorization mechanism; it is not licensed by device count or feature module, and licenses do not expire.
- Fees for License, technical support, and upgrade services are subject to a sales quote.

## <span style="color: green;">Upgrade and Task Behavior (Platform Side)</span>

- When a firmware upgrade fails, the platform scans failed tasks and retries automatically every 60 seconds for up to about 10 times. After that, tasks can be retried manually in the task list; a task that finally fails is marked as failed.
- The platform does not provide automatic rollback. A failed task does not automatically deliver an upgrade task to roll the device back to the previous version.
- Devices that are offline or disconnected are not marked as failed; delivery continues about 10 seconds after the device comes online again.
- When the service restarts, unfinished tasks are rescheduled, and tasks that remain in the upgrading state for more than 30 minutes are reconciled with the task service to be finalized.

# <span style="color: green;">3. Compatible Hardware Products</span>

- Supports access to InHand InRouter200, InRouter300, InRouter600, InRouter900, InGateway101, InGateway500, InGateway900, InVehicle G710, and InVehicle G814 series products.
- Access scale: 400,000+ (platform-wide aggregate access scale; the platform does not set a per-organization device limit)
- Access protocol: MQTT only.
- Device registration: Devices call the registration API with SN + signature; after verification, the platform issues connection credentials. No activation code is required. A new device is automatically assigned to the registering user's organization; a device that already belongs to another organization must be deleted by the original organization before it can be registered again.
- Device import: Manual creation and Excel batch import are supported.

# <span style="color: green;">4. Contact Us</span>

- **Website:** [InHand Networks](https://www.inhand.com)
- **Copyright Notice:** © InHand Networks. All rights reserved.
