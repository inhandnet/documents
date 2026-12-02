# InFMS Cloud Platform User Manual

## Front Matter

### Declaration

Thank you for choosing our product! Before use, read this user manual carefully and observe the following statements, which will help protect intellectual property, ensure legal compliance, and keep your experience consistent with the latest product information. For any questions or written permission requests, contact our technical support team.

- Copyright Statement

This user manual contains copyrighted content. The copyright belongs to Beijing InHand Networking Technology Co., Ltd. and its licensors. Without written permission, no organization or individual may excerpt or copy part or all of this manual, or distribute it in any form.

- Disclaimer

As product technologies and specifications are continuously updated, the company cannot guarantee that the materials in this user manual are fully consistent with the actual product, and assumes no liability for any dispute arising from inconsistencies between actual technical parameters and this manual. Product changes may be made without prior notice, and the company reserves the right of final interpretation.

- Copyright Information

The content of this user manual is protected by copyright law and belongs to Beijing InHand Networking Technology Co., Ltd. and its licensors. All rights reserved. Without written permission, the content of this manual may not be used, copied, or distributed.

### Graphic Conventions

| Symbol | Meaning | Example |
|------|------|------|
| `< >` | A variable or parameter to be replaced with an actual value | `<IP address>` indicates a specific IP address |
| `" "` | A text label on the interface | Click the "Save" button |
| `→` | Menu hierarchy or operation sequence | 【Refrigerator】→【Refrigerator Management】 |
| `【 】` | A menu or page name | Go to the 【System Management】 page |

### Technical Support

**Beijing InHand Networking Technology Co., Ltd. (Headquarters)**

Tel: 010-8417 0010

Address: 5F, Building 3, No. 18 Ziyue Road, Chaoyang District, Beijing

**Chengdu Office**

Tel: 028-8679 8244

Address: 14F, Taiping Financial Tower, No. 1777 Tianfu Avenue North Section, Wuhou District, Chengdu, Sichuan

**Guangzhou Office**

Tel: 020-8562 9571

Address: Unit B-130, Yuanyang Creative Park, No. 5 Tangdong East Road, Tianhe District, Guangzhou

**Wuhan Office**

Tel: 027-8716 3566

Address: Room 2001, Building 11, Bali Haoting, No. 2 Luoyu East Road, Hongshan District, Wuhan, Hubei

**Shanghai Office**

Tel: 021-5480 8501

Address: Room 1103, No. 18 Shunyi Road, Putuo District, Shanghai

### How to Use This Manual

**Reading paths**

- First-time users: read in the order "Product Introduction" → "Quick Start Guide" → "Login and Account System" → "Refrigerator Deployment and Binding"
- Users with an existing account: go directly to "Core Functions" or "Appendix Troubleshooting"
- Administrator users: focus on the permission model in "Login and Account System" and on "System Management"

**Quick task navigation**

| Task | Section | Estimated Time |
|------|----------|----------|
| Apply for a login account | [Account Application](#32-account-application) | As needed |
| Retrieve a login password | [Logging In to the Platform](#31-logging-in-to-the-platform) | About 5 minutes |
| Deploy a new refrigerator | [Creating a Refrigerator Binding](#43-creating-a-refrigerator-binding) | About 5 minutes |
| Move a refrigerator to another store | [Modifying a Refrigerator Binding](#44-modifying-a-refrigerator-binding) | About 5 minutes |
| Set cabinet temperature and work mode in batch | [Batch Remote Settings](#53-batch-remote-settings) | About 5 minutes |
| Check refrigerator position offset | [Overview Dashboard](#51-overview-dashboard) | About 2 minutes |
| Query refrigerator alarms | [Alarm Management](#54-alarm-management) | About 2 minutes |
| Configure KPI assessment | [KPI Management](#56-kpi-management) | About 5 minutes |
| Upgrade the controller program | [Version and Upgrade](#58-version-and-upgrade) | As needed |

## Chapter 1 Product Introduction

### 1.1 Product Overview and Positioning

The InFMS cloud platform is a web platform for refrigerator asset operation management. Working with the intelligent refrigerator controller, it provides unified management of refrigerators deployed in stores. The platform offers refrigerator deployment binding, operating status monitoring, remote parameter settings, position offset monitoring, alarm management, product (SKU) proportion analysis, KPI assessment, and statistical analysis. Operation personnel can use a browser to check refrigerator operating status and in-cabinet merchandise display, and make business decisions accordingly.

### 1.2 Core Functions and Application Scenarios

| Function | Description | Application Scenario |
|------|------|----------|
| Overview Dashboard | Dashboard and map modes showing refrigerator quantity, online status, KPI achievement rate, and refrigerator positions | Daily inspection and global status check |
| Refrigerator Deployment and Binding | Bind the controller SN, refrigerator number, and store to complete deployment | New refrigerator launch, store transfer |
| Batch Remote Settings | Batch delivery of work mode, cabinet temperature, and lighting mode; device restart | Unified operation policies, seasonal adjustments |
| Position Offset Monitoring | Red icon when the reported position deviates from the store address by more than 2 km | Preventing refrigerator loss |
| Alarm Management | Leveled alarms such as power outage, sensor faults, and weak signal | Fault detection and handling |
| Product Management | Maintain the library of identifiable products (SKUs) | Base data for display proportion analysis |
| KPI Management | Daily or monthly assessment requirements on in-cabinet SKU proportion | Channel display assessment |
| Statistical Analysis | Aggregated SKU proportion and Top rankings of all refrigerators under the account | Business decision support |
| Version and Upgrade | Controller upgrade program management and remote upgrade task management | Controller program maintenance |

### 1.3 Glossary

| Term | Plain-Language Explanation | Where It Appears |
|------|----------|----------|
| SKU | The smallest management unit of a product. The platform performs proportion analysis only on identifiable SKUs | Product Management, SKU Analysis, KPI Assessment |
| KPI | An assessment requirement on the SKU proportion inside refrigerators, set by day or month | KPI Management, Overview Dashboard |
| Controller SN | Serial number of the refrigerator controller, required when creating a binding | Refrigerator Deployment and Binding |
| Position offset | The reported refrigerator position deviates from the pre-recorded store address by more than 2 km | Map Mode, Position Offset Alarm |
| Work Mode | The operating mode of a refrigerator: Refrigeration mode, Normal temperature mode, or Energy-saving mode | Refrigerator List, Batch Remote Settings |
| Power Supply Mode | How the refrigerator controller is powered: Battery power or Mains power | Refrigerator List |
| Store | Where the refrigerator is deployed; store information must include location and owner information | Store Management, Deployment and Binding |
| Organizational Structure | The company organization hierarchy; data is not shared between different organizations at the same level | System Management |

## Chapter 2 Quick Start Guide

### 2.1 Prerequisites

| Item | Requirement |
|------|------|
| Platform address | http://fms.inhandnetworks.com/ |
| Browser | Google Chrome recommended |
| Account | An approved platform account (see [Account Application](#32-account-application)) |
| Store information | Configured under 【Refrigerator】→【Store Management】, including location and owner information |
| Refrigerator and controller | Installed and powered on (battery power / mains power) |
| Network | The controller can report data to the platform over the network |

### 2.2 Three-Step Quick Start

#### Step 1: Log In to the Platform

1. Open a browser on a computer and visit `http://fms.inhandnetworks.com/`.
2. Enter the account and password to log in.

**Verification**: The overview summary page is displayed after login.

<p align="center"><img src="images/001.png" alt="InFMS cloud platform login page"></p>

<p align="center"><strong>Figure 2-1 InFMS Cloud Platform Login Page</strong></p>

#### Step 2: Deploy a Refrigerator (Create a Binding)

1. Go to 【Refrigerator】→【Refrigerator Management】 and click "+New".
2. Enter the refrigerator number, store name, and controller SN.
3. Confirm the submission to complete the binding among the controller, refrigerator, and store.

**Verification**: The refrigerator appears in the refrigerator list with a green (online) status.

<p align="center"><img src="images/007.png" alt="Create a refrigerator binding"></p>

<p align="center"><strong>Figure 2-2 Creating a Refrigerator Binding</strong></p>

#### Step 3: Check Refrigerator Status

1. On the overview page, check the total number of refrigerators, online quantity, and other summary information.
2. Go to 【Refrigerator】→【Refrigerator Management】 to check the cabinet temperature, daily opening times, footfall, and other statuses of each refrigerator.
3. Click "Details" to view the complete refrigerator information.

**Verification**: Refrigerator status data is displayed correctly.

<p align="center"><img src="images/004.png" alt="Overview dashboard mode"></p>

<p align="center"><strong>Figure 2-3 Overview Dashboard Mode</strong></p>

### 2.3 Common Onboarding Issues

| Issue | Possible Cause | Solution |
|------|----------|----------|
| The login page cannot be opened | Incompatible browser or network issue | Switch to Google Chrome; check that the platform address is entered correctly |
| No account to log in | Account not applied for | Contact the sales representative to apply for an account |
| No store available when creating a binding | Store information not configured in advance | Configure stores under 【Refrigerator】→【Store Management】 first |
| Refrigerator offline after binding | Controller not powered, or weak network signal | Check the controller power supply; check the Alarm page for power outage or weak signal alarms |

## Chapter 3 Login and Account System

### 3.1 Logging In to the Platform

1. Visit the InFMS cloud platform in a computer browser: `http://fms.inhandnetworks.com/`. Google Chrome is recommended.
2. Enter the account and password to log in.

<p align="center"><img src="images/001.png" alt="Login page"></p>

<p align="center"><strong>Figure 3-1 Login Page</strong></p>

If the password is forgotten, click the "Forgot Password" link on the login page to retrieve it.

<p align="center"><img src="images/002.png" alt="Forgot password entry"></p>

<p align="center"><strong>Figure 3-2 Forgot Password Entry</strong></p>

### 3.2 Account Application

A platform account must be applied for through the corresponding sales representative. The following information is required:

1. Company name
2. Contact name
3. Contact phone number
4. Email

After a successful application, an email is received. Log in with the email address and password provided during application.

### 3.3 Organization and Account Management

The platform manages accounts with the "role + organizational structure" permission model:

- **Page browsing permission**: Determined by the role. After a role is set, the pages the role can browse can be assigned to it.
- **Data access permission**: Determined by the organizational structure. After the organization tree is configured, data is not shared between different organizations at the same level. For example, Branch B users cannot access the stores (refrigerators) and KPIs of Branch A.

For management operations on the organizational structure, roles, and users, see [System Management](#chapter-6-system-management).

### 3.4 Account Permissions and Roles

| Item | Description |
|------|------|
| Permission assignment | Page browsing and data access permissions are assigned to users based on the "role + organizational structure" model |
| Page browsing permission | Browsable pages are assigned to a role in role settings |
| Data access permission | Determined by the organization the user belongs to; data is not shared across organizations |
| Predefined role list | None |

### 3.5 Personal Information and System Settings

Instructions for modifying personal information and adjusting system settings:

## Chapter 4 Refrigerator Deployment and Binding

### 4.1 Deployment Process

Complete the following preparation before deploying a refrigerator:

1. Configure store information under 【Refrigerator】→【Store Management】. Store information must include location information (used to determine whether a refrigerator is lost) and owner information (used to assign owner management accounts).
2. Make sure the refrigerator controller is installed and powered on (battery power / mains power) and can report data to the platform over the network.

The deployment process is as follows:

1. Configure store information, see [Store Management](#42-store-management).
2. Create the refrigerator binding to bind the controller SN, refrigerator number, and store, see [Creating a Refrigerator Binding](#43-creating-a-refrigerator-binding).
3. Confirm that the refrigerator is online (green status) in the refrigerator list.
4. Run Batch Remote Settings as needed to configure the work mode, cabinet temperature, and other parameters, see [Batch Remote Settings](#53-batch-remote-settings).

### 4.2 Store Management

**Overview**: Store Management maintains the store information required for refrigerator deployment, and must be configured before deployment.

**Application Scenarios**:

- Building store records before refrigerator deployment
- Assigning store owner management accounts

**Operation Steps**:

1. Go to 【Refrigerator】→【Store Management】 to view the store list.
2. Create and edit store information.

**Precautions**:

- Store information must include location information, which is used to determine whether a refrigerator is lost (position offset).
- Store information must include owner information, which is used to assign owner management accounts.

<p align="center"><img src="images/010.png" alt="Store management page"></p>

<p align="center"><strong>Figure 4-1 Store Management Page</strong></p>

### 4.3 Creating a Refrigerator Binding

**Overview**: When a new refrigerator needs to be deployed, click "+New" to bind the refrigerator controller SN with the refrigerator number and the corresponding store, completing the deployment.

**Application Scenarios**:

- Launching a new refrigerator
- Associating a controller with a refrigerator and a store

**Operation Steps**:

1. Go to 【Refrigerator】→【Refrigerator Management】 and click "+New".
2. Enter the following information:

| Field | Description |
|------|------|
| Refrigerator Number | The refrigerator number pre-entered in the system |
| Store Name | Name of the store where the refrigerator is deployed |
| Controller SN | Serial number of the refrigerator controller |

3. Confirm the submission to complete the deployment.

**Precautions**:

- Store information must be configured in Store Management in advance; otherwise, no store can be selected.

<p align="center"><img src="images/007.png" alt="Create a refrigerator binding"></p>

<p align="center"><strong>Figure 4-2 Creating a Refrigerator Binding</strong></p>

### 4.4 Modifying a Refrigerator Binding

**Overview**: When the store of a refrigerator or other binding information needs to be changed, use the "Modify" function to adjust the binding.

**Application Scenarios**:

- Relocating a refrigerator to another store
- Updating basic refrigerator information

**Operation Steps**:

1. Find the target refrigerator in the refrigerator list and click "Modify".
2. Adjust the corresponding parameters on the modification page.
3. Save to complete the modification.

<p align="center"><img src="images/008.png" alt="Modify a refrigerator binding"></p>

<p align="center"><strong>Figure 4-3 Modifying a Refrigerator Binding</strong></p>

### 4.5 Deleting Refrigerators

In the refrigerator list, use "Batch Deletion" to delete the information of multiple refrigerators at a time.

## Chapter 5 Core Functions

### 5.1 Overview Dashboard

**Overview**: After a successful login, the overview summary page is displayed by default, and users can enter different menus as needed. The overview provides two modes: dashboard mode shows key system statistics, and map mode shows positions reported by refrigerators over the network.

**Application Scenarios**:

- Quickly checking the total number of refrigerators, online status, and KPI achievement
- Checking whether a refrigerator position is offset

#### 5.1.1 Dashboard Mode

In dashboard mode, the following key information can be viewed: the total number of refrigerators, the number of refrigerators online, the number of refrigerators deployed today, the number of KPIs in operation, the KPI achievement rate curve, and the SKU proportion ranking.

<p align="center"><img src="images/003.png" alt="Overview summary page after login"></p>

<p align="center"><strong>Figure 5-1 Overview Summary Page After Login</strong></p>

<p align="center"><img src="images/004.png" alt="Overview dashboard mode"></p>

<p align="center"><strong>Figure 5-2 Overview Dashboard Mode</strong></p>

| Metric | Description |
|------|------|
| Refrigerator Quantity | Number of refrigerators authorized to the platform account |
| Online Quantity | Total number of online refrigerators under the account permission |
| New Quantity Today | Total number of refrigerators newly online today under the account permission |
| Number of KPIs | Number of KPIs being executed under the account permission |
| KPI Achievement Rate | Percentage of KPI targets achieved, by day/month (curve chart) |
| Top 5 Product Layout | Top five products ranked by SKU proportion |

#### 5.1.2 Map Mode

In map mode, the positions of refrigerators reported over the network can be viewed. If a device is offline, the latest position before going offline is displayed.

**Icon color rules**:

| Icon Color | Meaning |
|----------|------|
| Green | The refrigerator is not offset |
| Red | The refrigerator deviates from the store address pre-recorded on the platform by more than 2 km; check whether the refrigerator is lost |

<p align="center"><img src="images/005.png" alt="Overview map mode"></p>

<p align="center"><strong>Figure 5-3 Overview Map Mode</strong></p>

**Refrigerator list**:

Users can filter the refrigerators they want to check in the list. After a refrigerator is selected, its specific position is displayed on the map on the right.

| Item | Description |
|------|------|
| Filter conditions | Online status (Online/Offline), refrigerator number, store name, offset (more than 2 km from the store / less than 2 km from the store) |
| Check box | Select a refrigerator and click Query to view its real-time position on the map |
| Online status | Green indicates online, and gray indicates offline |
| Refrigerator number | The refrigerator number pre-entered in the system |
| Store name | Name of the store where the refrigerator is deployed |

### 5.2 Refrigerator Management

**Overview**: The refrigerator management list provides refrigerator binding, remote settings, and details viewing, and is the main page for daily refrigerator management.

**Application Scenarios**:

- Checking refrigerator operating status and in-cabinet data
- Modifying refrigerator binding information
- Delivering parameters in batch or deleting refrigerators in batch

#### 5.2.1 Refrigerator List

<p align="center"><img src="images/006.png" alt="Refrigerator management list"></p>

<p align="center"><strong>Figure 5-4 Refrigerator Management List</strong></p>

| Field | Description |
|------|------|
| Online status | Online or offline status of the device; green indicates online, and gray indicates offline |
| Refrigerator Number | The number assigned to the refrigerator by the system, customizable |
| Store Name | Name of the store where the refrigerator is located; store information must be set in advance and bound when the refrigerator is added |
| Power Supply Mode | How the refrigerator controller is powered: Battery power / Mains power |
| Work Mode | Refrigeration mode / Normal temperature mode / Energy-saving mode |
| Cabinet Temperature (℃) | Current in-cabinet temperature |
| Daily Opening Times | Number of times the refrigerator has been opened today |
| Daily Footfall | Number of people who approached the refrigerator today |
| Last SKU Analysis | Photo of the latest refrigerator display |
| Operation | Modify: modify basic refrigerator information; Details: view refrigerator details |

Batch operations above the list:

| Operation | Description |
|------|------|
| Batch Remote Settings | Deliver parameters to multiple refrigerators in batch, see [Batch Remote Settings](#53-batch-remote-settings) |
| Batch Deletion | Delete the information of multiple refrigerators in the list at a time |
| +New | Create a basic refrigerator information binding, see [Creating a Refrigerator Binding](#43-creating-a-refrigerator-binding) |

#### 5.2.2 Refrigerator Details

Click "Details" in the refrigerator management list to view more detailed information about a refrigerator.

<p align="center"><img src="images/009.png" alt="Refrigerator details page"></p>

<p align="center"><strong>Figure 5-5 Refrigerator Details Page</strong></p>

| Information Block | Content |
|----------|------|
| Basic Information | Refrigerator operating mode, temperature, and other basic information |
| Controller Information | Basic controller information and network status |
| Store Information | Basic store information and location |
| Alarm Information | Alarms generated by the refrigerator |
| SKU Proportion Analysis | Latest SKU proportion report of the refrigerator |
| KPI Report | KPI assessment requirements of the refrigerator |
| Identify Pictures | Photos of the SKU display inside the refrigerator cabinet |

### 5.3 Batch Remote Settings

**Overview**: Batch Remote Settings delivers work mode, cabinet temperature, lighting mode, and other parameters to multiple refrigerators in batch, and supports device restart.

**Application Scenarios**:

- Adjusting refrigeration parameters of multiple refrigerators uniformly by season or operation policy
- Adjusting in-cabinet lighting in batch
- Restarting refrigerator controllers remotely

**Operation Steps**:

1. Go to 【Refrigerator】→【Refrigerator Management】 and select the refrigerators to be configured in the list.
2. Click "Batch Remote Settings".
3. Configure the parameters to be delivered (see the table below).

**Configurable Parameters**:

| Parameter | Options |
|------|--------|
| Refrigerated cabinet work mode | Refrigeration modes: 【Hi-Cool】 (fast cooling), 【Ld-Cool】 (weak cooling), 【nonstop】 (non-stop); Normal temperature mode; Energy-saving mode |
| Energy-saving mode options | Off; By time period (set by time); By week (set by weekday); Mixed (time period and weekday both take effect) |
| Cabinet temperature | Cabinet temperature (℃, target temperature); Temperature deviation (℃, deviation from the target temperature) |
| Lighting mode | Always off; Always on; Auto |
| Device restart | Restart the refrigerator controller |

**Precautions**:

> A device restart reboots the refrigerator controller. Confirm the selection scope before batch operations.

### 5.4 Alarm Management

**Overview**: The Alarm page records all refrigerator exceptions and alarms.

**Application Scenarios**:

- Troubleshooting faults such as refrigerator offline and temperature anomalies
- Tracking the generation and recovery of alarms

**Operation Steps**:

1. Go to 【Refrigerator】→【Alarm】.
2. Filter by alarm level, alarm status, and alarm type.
3. View the alarm content and alarm duration.

<p align="center"><img src="images/011.png" alt="Alarm page"></p>

<p align="center"><strong>Figure 5-6 Alarm Page</strong></p>

| Item | Description |
|------|------|
| Alarm level | Level 1 alarm (critical), Level 2 alarm (major), Level 3 alarm (general) |
| Alarm status | Active (uncleared alarm), Recovered (cleared alarm) |
| Alarm type | Sensor anomaly, Temperature sensor fault, Power outage, Light strip fault, Equipment power failure, Weak signal, Door switch anomaly, Temperature/humidity sensor fault, Infrared sensor fault, Defrost anomaly, Evaporator sensor fault, Position offset |
| Alarm content | Details about the alarm |
| Alarm duration | How long the alarm has lasted |

### 5.5 Product Management

**Overview**: Product Management maintains the products that the system can identify. Only identifiable SKUs can be included in proportion analysis.

**Application Scenarios**:

- Maintaining the product library to ensure accurate SKU proportion analysis
- Setting market positioning for products (New product, Best seller, Competitive product)

**Operation Steps**:

1. Go to 【Product Management】→【Product】 to view the product list, which includes the product number, product name, product brand, and product market positioning.
2. Click "Import" to import the required products.
3. If a required product is not in the system, apply to the system service provider to add it.

<p align="center"><img src="images/012.png" alt="Product management page"></p>

<p align="center"><strong>Figure 5-7 Product Management Page</strong></p>

### 5.6 KPI Management

**Overview**: The KPI list is used to set assessment requirements on the SKU proportion inside refrigerator cabinets, assessed by day or month. After an assessment period ends, the system calculates the average SKU proportion during the period. A refrigerator that does not meet the KPI requirements does not pass the KPI assessment.

**Application Scenarios**:

- Setting assessment standards for in-store refrigerator merchandise display
- Viewing the compliance rate of the last cycle and the KPI report

**Operation Steps**:

1. Go to 【KPI Management】→【KPI List】.
2. View the list fields: Store Number, Compliance Rate of Last Cycle, Assessment Object Type, and KPI Report.
3. Click "KPI Report" to view the assessment details.

**Precautions**:

- Creating KPIs and configuring assessment requirements.

<p align="center"><img src="images/013.png" alt="KPI list page"></p>

<p align="center"><strong>Figure 5-8 KPI List Page</strong></p>

### 5.7 Statistical Analysis

**Overview**: SKU Analysis shows the SKU proportion of all refrigerators under the account and of each refrigerator, helping users understand the current SKU proportion and make business decisions accordingly.

**Application Scenarios**:

- Understanding the overall merchandise display structure of the account
- Analyzing the performance of key products, brands, and market positioning

**Statistical Content**:

| Item | Description |
|--------|------|
| Noodle proportion analysis | Noodle SKU proportion of all refrigerators under the account |
| SKU Top 3 | Top three SKUs by proportion |
| Top 3 Brands | Top three brands by proportion |
| Market Positioning Top 3 | Top three market positionings by proportion |

**Operation Steps**:

1. Go to 【Statistical Analysis】→【SKU Analysis】.
2. View the proportion analysis results and Top rankings.

<p align="center"><img src="images/014.png" alt="SKU analysis page"></p>

<p align="center"><strong>Figure 5-9 SKU Analysis Page</strong></p>

### 5.8 Version and Upgrade

**Overview**: The Function Center provides controller upgrade program management (Version) and remote upgrade task management (Upgrade).

#### 5.8.1 Version Management

Controller upgrade program management.

<p align="center"><img src="images/015.png" alt="Version management page"></p>

<p align="center"><strong>Figure 5-10 Version Management Page</strong></p>

| Field | Description |
|------|------|
| Version type | Type of the upgrade program |
| Software quantity | Number of software items included in the version |
| Description | Version description |
| Upgrade | Initiate an upgrade |

#### 5.8.2 Upgrade Tasks

Controller remote upgrade task management.

<p align="center"><img src="images/016.png" alt="Upgrade task page"></p>

<p align="center"><strong>Figure 5-11 Upgrade Task Page</strong></p>

| Field | Description |
|------|------|
| Push mode | How the upgrade task is pushed |
| Upgrade type | Type of the upgrade task |
| Device quantity | Number of devices involved in the task |
| Success quantity | Number of devices upgraded successfully |
| Progress bar | Task execution progress |
| Operation | Click "Retry" for failed upgrade tasks |

**Precautions**:

> Avoid powering off the related refrigerator controllers during upgrade tasks.

## Chapter 6 System Management

### 6.1 Organizational Structure

**Overview**: Sets the organization structure of the company for refrigerator management.

After the organization tree is configured, data is not shared between different organizations at the same level. For example, Branch B users cannot access the stores (refrigerators) and KPIs of Branch A.

The following data must be set under the headquarters organization:

1. Stores
2. O&M personnel
3. Store owners
4. Users
5. Color (as in the source document)

<p align="center"><img src="images/017.png" alt="Organizational structure page"></p>

<p align="center"><strong>Figure 6-1 Organizational Structure Page</strong></p>

### 6.2 Roles

**Overview**: After a role is set, page browsing permissions can be assigned to it.

<p align="center"><img src="images/018.png" alt="Role page"></p>

<p align="center"><strong>Figure 6-2 Role Page</strong></p>

### 6.3 Users

**Overview**: Page browsing and data access permissions are assigned to users based on the "role + organizational structure" model.

<p align="center"><img src="images/019.png" alt="User page"></p>

<p align="center"><strong>Figure 6-3 User Page</strong></p>

### 6.4 Log Query and Audit

Operating instructions for log query and audit.

### 6.5 License Management

Operating instructions for license management.

### 6.6 Features Not Yet Available

The following functions in System Management are not yet available:

| Function | Status |
|------|------|
| O&M personnel | Not yet available |
| Store Management | Not yet available |

<p align="center"><img src="images/020.png" alt="O&M personnel page"></p>

<p align="center"><strong>Figure 6-4 O&M Personnel Page (Not Yet Available)</strong></p>

<p align="center"><img src="images/021.png" alt="Store management page (System Management)"></p>

<p align="center"><strong>Figure 6-5 Store Management Page (System Management, Not Yet Available)</strong></p>

## Appendix Troubleshooting

### 1 Login Issues

| Symptom | Possible Cause | Troubleshooting Steps | Section |
|------|----------|----------|----------|
| The login page cannot be opened | Incompatible browser | 1. Switch to another browser (Google Chrome recommended)<br>2. Clear the browser cache and retry | [Logging In to the Platform](#31-logging-in-to-the-platform) |
| The login page cannot be opened | Network connection issue | 1. Check the computer's network connection<br>2. Make sure the platform address `http://fms.inhandnetworks.com/` is entered correctly | [Logging In to the Platform](#31-logging-in-to-the-platform) |
| Login fails | Account not applied for | 1. Contact the sales representative<br>2. Provide the company name, contact name, phone number, and email to apply for an account | [Account Application](#32-account-application) |
| Login fails | Forgotten password | 1. Click "Forgot Password" on the login page<br>2. Retrieve the password as prompted | [Logging In to the Platform](#31-logging-in-to-the-platform) |
| Some pages or data are invisible | Organization data isolation | 1. Confirm the organization<br>2. Contact the administrator to check the role and organization configuration | [Organizational Structure](#61-organizational-structure) |

### 2 Refrigerator Deployment and Status Issues

| Symptom | Possible Cause | Troubleshooting Steps | Section |
|------|----------|----------|----------|
| No store selectable when creating a binding | Store information not configured | 1. Go to 【Refrigerator】→【Store Management】<br>2. Configure stores (with location and owner information) | [Store Management](#42-store-management) |
| Refrigerator offline | Controller power supply issue | 1. Check the power supply mode (battery power / mains power)<br>2. Check the controller power supply<br>3. Check for power outage or equipment power failure alarms | [Refrigerator List](#521-refrigerator-list), [Alarm Management](#54-alarm-management) |
| Refrigerator offline | Weak network signal | 1. Check for weak signal alarms<br>2. Improve the network conditions at the deployment site | [Alarm Management](#54-alarm-management) |
| Refrigerator remains offline | Controller malfunction | 1. Perform a device restart in Batch Remote Settings<br>2. Observe the online status in the list | [Batch Remote Settings](#53-batch-remote-settings) |
| Red refrigerator icon on the map | Position offset over 2 km | 1. Check the refrigerator position in Map Mode<br>2. Check whether the refrigerator is lost<br>3. Verify that the pre-recorded store address is accurate | [Map Mode](#512-map-mode) |

### 3 Data and Assessment Issues

| Symptom | Possible Cause | Troubleshooting Steps | Section |
|------|----------|----------|----------|
| No data in SKU proportion analysis | Product not identifiable | 1. Make sure the product has been imported in Product Management<br>2. Contact the system service provider if the product is missing<br>3. Check Identify Pictures in the refrigerator details | [Product Management](#55-product-management), [Refrigerator Details](#522-refrigerator-details) |
| KPI assessment failed | Average SKU proportion below the requirement during the assessment period | 1. Check the compliance rate of the last cycle in the KPI list<br>2. Check the KPI report and SKU proportion analysis<br>3. Adjust the in-cabinet merchandise display | [KPI Management](#56-kpi-management), [Statistical Analysis](#57-statistical-analysis) |

### 4 Upgrade Issues

| Symptom | Possible Cause | Troubleshooting Steps | Section |
|------|----------|----------|----------|
| Upgrade task failed | Exception during the upgrade | 1. Find the failed task in the upgrade task list<br>2. Click "Retry" to execute the task again | [Upgrade Tasks](#582-upgrade-tasks) |

## Appendix Safety Precautions

1. Change account passwords regularly and avoid weak passwords.
2. Log out of the platform when leaving the workstation.
3. Do not share account credentials with others.
4. Assign role permissions as needed; avoid granting excessive permissions to unrelated personnel.

> **WARNING**: Administrator accounts carry high privileges and must be properly safeguarded.

## FAQ

### Login and Account

**Q1: How to obtain a platform account?**

1. Contact the corresponding sales representative.
2. Provide the company name, contact name, contact phone number, and email.
3. After receiving the successful-application email, log in with that email address and password.

**Q2: What to do if the password is forgotten?**

1. Click the "Forgot Password" link on the login page.
2. Retrieve the password as prompted.

**Q3: Why do two accounts see different refrigerators and KPIs?**

1. Platform data is isolated by organizational structure; data is not shared between different organizations at the same level.
2. Page browsing permission is determined by the role.
3. To adjust the access scope, contact the administrator to check the user's organization and role configuration.

### Deployment and Binding

**Q4: How to bring a new refrigerator online?**

1. Configure store information (with location and owner information) under 【Refrigerator】→【Store Management】.
2. Under 【Refrigerator】→【Refrigerator Management】, click "+New" and enter the refrigerator number, store name, and controller SN.
3. After confirming the submission, check that the refrigerator is online (green status) in the list.

**Q5: What if a refrigerator is moved to another store?**

1. Click "Modify" for the refrigerator in the refrigerator management list.
2. Adjust the store and other parameters, then save.

### Function Operations

**Q6: How to adjust the temperatures of multiple refrigerators in batch?**

1. Select multiple refrigerators in the refrigerator management list.
2. Click "Batch Remote Settings" and configure the cabinet temperature (target temperature and temperature deviation).

**Q7: What does a red refrigerator icon on the map mean?**

1. Red means the refrigerator deviates from the store address pre-recorded on the platform by more than 2 km.
2. Check whether the refrigerator is lost, and verify that the pre-recorded store address is accurate.

**Q8: How to check the current work mode of a refrigerator?**

1. Check the "Work Mode" column in the refrigerator management list: Refrigeration mode, Normal temperature mode, or Energy-saving mode.
2. Click "Details" for more information.

### Data Analysis

**Q9: Why are some products not included in proportion analysis?**

1. Only SKUs identifiable by the system can be included in proportion analysis.
2. Check whether the product has been imported in Product Management; if not, apply to the system service provider to add it.

**Q10: How is the KPI assessment result calculated?**

1. KPI requirements on in-cabinet SKU proportion can be set by day or month.
2. After the assessment period ends, the system calculates the average SKU proportion during the period.
3. A refrigerator that does not meet the KPI requirements does not pass the KPI assessment.

