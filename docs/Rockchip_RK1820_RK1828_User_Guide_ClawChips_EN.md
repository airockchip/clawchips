# Rockchip RK1820 RK1828 ClawChips User Guide

ID: RK-JC-YF-437

Release Version: V0.7.0

Release Date: 2026-08-15

Security Level: □Top-Secret   □Secret   □Internal   ■Public

**DISCLAIMER**

THIS DOCUMENT IS PROVIDED “AS IS”. ROCKCHIP ELECTRONICS CO., LTD. (“ROCKCHIP”) DOES NOT PROVIDE ANY WARRANTY OF ANY KIND, EXPRESSED, IMPLIED OR OTHERWISE, WITH RESPECT TO THE ACCURACY, RELIABILITY, COMPLETENESS, MERCHANTABILITY, FITNESS FOR ANY PARTICULAR PURPOSE OR NON-INFRINGEMENT OF ANY REPRESENTATION, INFORMATION AND CONTENT IN THIS DOCUMENT. THIS DOCUMENT IS FOR REFERENCE ONLY. THIS DOCUMENT MAY BE UPDATED OR CHANGED WITHOUT ANY NOTICE AT ANY TIME DUE TO PRODUCT UPGRADES OR ANY OTHER REASONS.

**Trademark Statement**

"Rockchip", "瑞芯微", and "瑞芯" are registered trademarks of Rockchip and are owned by Rockchip. All other trademarks or registered trademarks mentioned in this document are owned by their respective owners.

**All rights reserved. ©2026. Rockchip Electronics Co., Ltd.**

Beyond the scope of fair use, neither any entity nor individual shall extract, copy, or distribute this document in any form, in whole or in part, without the written approval of Rockchip.

Rockchip Electronics Co., Ltd.

No.18 Building, A District, No.89, Software Boulevard, Fuzhou, Fujian, PRC

Website:     [www.rock-chips.com](http://www.rock-chips.com)

Customer service Tel:  +86-4007-700-590

Customer service Fax:  +86-591-83951833

Customer service e-Mail:  [fae@rock-chips.com](mailto:fae@rock-chips.com)

---

**Preface**

**Overview**

This document describes how to deploy, configure, and use ClawChips V0.7.0 firmware and its supporting software on RK1820/RK1828 platforms.

**Product Version**

| **Chipset**   | **Version** |
| ------------- | ----------- |
| RK1820/RK1828 | 0.7.0       |

**Intended Audience**

This document (this guide) is mainly intended for:

Technical support engineers

Software development engineers

---

**Revision History**

| **Version** | **Author** | **Date**   | **Change Description** |
| ----------- | ---------- | ---------- | ---------------------- |
| V0.7.0      | YHC        | 2026-08-15 | Initial version        |

---

**Contents**

[TOC]

---

## Firmware Version

### V0.7.0 (2026-08-15)

Updates:

- On-device model gateway RKClawServer

    - Performs local LLM inference through RKNN3 and provides an OpenAI-compatible Chat Completions API with synchronous and streaming output
    - Corrects malformed model tool calls for more reliable execution
    - Automatically saves and loads KV cache data to reduce first-session latency
    - Provides a visual WebUI

- Harness

    - Supports complete operation through the WebUI without command-line access
    - Improves document reading, web fetch, and related features
    - Provides a structured engine that invokes local audio, vision, and OCR algorithms
    - After the optional browser components are installed and enabled, synchronizes the device-side browser page to the WebUI for interaction between users and the Agent

Download link: [https://console.box.lenovo.com/l/7oO2WM](https://console.box.lenovo.com/l/7oO2WM)  Access code: `rknn`

## Installation Instructions

ClawChips supports three installation methods: firmware flashing, one-click deployment through App Portal, and manual deployment.

### Flashing the Firmware

To flash the system image:

1. Download and extract the latest image archive from the `image` directory on the network drive. Download the driver and flashing tool for the host operating system from the `tools` directory.
2. Connect the ADB port of the RK3588 development board to the host computer with a data cable.
3. Prepare the driver for the host operating system:

    - Windows: Install the DriverAssitant V5.14 driver.
    - Linux: No driver installation is required. Use `upgrade_tool` directly.
    - macOS: No driver installation is required. Use `upgrade_tool` directly.

4. Download the appropriate flashing tool from the `tools` directory:

    - Windows: RKDevTool V3.41 for Windows
    - Linux: upgrade_tool V2.55 for Linux
    - macOS: upgrade_tool V2.55 for macOS

5. Extract the flashing tool and flash the firmware:

    - For RKDevTool V3.41 for Windows, follow *Development Tool User Guide V1.0.pdf*. The main steps are as follows:

      - Press and hold the MASKROM/BOOT button on the board, press the reset button, wait 3–4 seconds, and then release the MASKROM/BOOT button.
      - Confirm that the flashing tool detects a Maskrom device.
      - Open the **Upgrade Firmware** page, click **Firmware** and select the extracted `xxx.img` file, and then click **Upgrade** to flash the firmware.

    - For upgrade_tool V2.55 for Linux or macOS, follow *Command-Line Development Tool User Guide.pdf*. The main steps are as follows:

      - Press and hold the MASKROM/BOOT button on the board, press the reset button, wait 3–4 seconds, and then release the MASKROM/BOOT button.

      - List the devices in flashing mode:

        ```bash
        upgrade_tool LD
        ```

      - Flash the extracted update image:

        ```bash
        upgrade_tool UF xxx.img
        ```

### App Portal

App Portal is an application delivery and lifecycle control plane running on an RK1820/RK1828 device. It can install and start Rockchip demo packages with one click.

To deploy ClawChips through App Portal:

- Open the App Portal administration page at `http://<device-ip>:18090`.

- Locate ClawChips, click **安装 (Install)**, and wait for the download to finish.

- After the download is complete, click **启动 (Start)**.

<p align="center">
  <img src="images/app-portal.png" alt="Installing and starting ClawChips through App Portal" width="85%">
</p>
<p align="center">Figure 1 Installing and Starting ClawChips Through App Portal</p>

### Manual Deployment

ClawChips can also be deployed manually. RKClawServer and the Agent application must be deployed separately.

#### RKClawServer Deployment

This section uses the RKClawServer 0.3.2 component from the `clawchips_v0.7.0_20260815` release package as an example. The component and its deployment documents are located at:

```text
packages/rk-claw-server-0.3.2-linux-aarch64/
packages/rk-claw-server-0.3.2-linux-aarch64/README.md
packages/rk-claw-server-0.3.2-linux-aarch64/DEPLOYMENT-PROFILE.md
```

In this section, `<release-package-root>` represents the `clawchips_v0.7.0_20260815` directory.

**Checking the Deployment Environment**

The target device must meet the following requirements:

| **Item** | **Requirement** |
| -------- | --------------- |
| Device | RK3588+RK1828, aarch64 |
| Operating system | Debian GNU/Linux 12 or a compatible environment |
| Python | CPython 3.11 at `/usr/bin/python3` |
| GLIBC | 2.27 or later; 2.36 recommended |
| Toolkit Lite | 1.1.0, included in the RKClawServer component |
| RKNN service | `rknn3.service` installed and active |
| Component directory | `<release-package-root>/packages/rk-claw-server-0.3.2-linux-aarch64` |
| Model source directory | `<release-package-root>/models/AgentModel-V3.1-4B-RKNN` |
| Default installation directory | `/clawchips/RKClawServer` |
| Default model directory | `/userdata/AgentModel-V3.1-4B-RKNN` |
| KV cache directory | `/userdata/RKClawServer/kv_cache` |

Run the following commands on the target device:

```bash
uname -m
cat /etc/os-release
/usr/bin/python3 --version
ldd --version | head -1
systemctl is-active rknn3.service
```

The system Python environment requires FastAPI, Uvicorn, AnyIO, HTTPX, Jinja2, NumPy, and other dependencies. See `requirements-device.txt` in the installation package for the validated dependency versions.

**Preparing the Model**

By default, RKClawServer uses the following model files from the same export:

```text
/userdata/AgentModel-V3.1-4B-RKNN/AgentModel-V3.1-4B.rknn
/userdata/AgentModel-V3.1-4B-RKNN/AgentModel-V3.1-4B.weight
/userdata/AgentModel-V3.1-4B-RKNN/AgentModel-V3.1-4B.embed.bin
/userdata/AgentModel-V3.1-4B-RKNN/AgentModel-V3.1-4B.tokenizer.gguf
```

The model files are not included in the RKClawServer component directory. They are provided in the `models/AgentModel-V3.1-4B-RKNN` directory of the ClawChips release package. Copy the model to the target device and verify it:

```bash
cd <release-package-root>
sudo mkdir -p /userdata/AgentModel-V3.1-4B-RKNN
sudo cp -a models/AgentModel-V3.1-4B-RKNN/. /userdata/AgentModel-V3.1-4B-RKNN/
cd /userdata/AgentModel-V3.1-4B-RKNN
md5sum -c md5sum.txt
```

When using another model, update the model ID, all four model file paths, context length, and XGrammar model architecture together.

**Verifying the Component Package**

The current release provides RKClawServer as an extracted directory. Enter the component directory and verify all payload files:

```bash
cd <release-package-root>/packages/rk-claw-server-0.3.2-linux-aarch64
sha256sum -c SHA256SUMS
```

After verification succeeds, continue the configuration and installation operations in this component directory.

**Configuring and Installing the Service**

To prevent changes to release files from invalidating their checksums, copy the default configuration to the target installation directory, and then edit the target configuration:

```bash
sudo mkdir -p /clawchips/RKClawServer
sudo cp gateway.toml /clawchips/RKClawServer/gateway.toml
sudo vi /clawchips/RKClawServer/gateway.toml
```

Check the following settings:

- `runtime.device_id`: The PCIe address may differ between devices. Leave it empty if the address is unknown.
- `model.id`: The model name exposed by the OpenAI-compatible API. The default is `AgentModel`.
- Model file paths: These paths must match the files on the target device.
- `model.kv_cache_dir`: The default is `/userdata/RKClawServer/kv_cache`.
- `model.kv_cache_system_marker`: When reusing a KV cache, this value must match the current system prompt.
- `webui.enabled`: Enabled by default in the release configuration.
- `webui.auth_token`: The default is `clawchips`. Change it for a production deployment.

Run the following commands to install and start the service:

```bash
chmod +x install.sh
sudo ./install.sh
```

The installation script checks the device architecture, Python version, and `rknn3.service` state; installs Toolkit Lite 1.1.0 and RKClawServer 0.3.2; and installs and starts `rkclaw-server.service`. If `gateway.toml` already exists in the target directory, the installation script preserves that configuration.

**Verifying the Service**

Run the following commands to inspect the service status, interfaces, and logs:

```bash
systemctl status rkclaw-server.service --no-pager
curl -sS http://127.0.0.1:8081/healthz
curl -sS http://127.0.0.1:8081/readyz
curl -sS http://127.0.0.1:8081/v1/models
journalctl -u rkclaw-server.service -f
```

RKClawServer is deployed successfully when `/healthz` and `/readyz` return success and `/v1/models` returns the configured model information. The `model` field in API requests must match `model.id` in `gateway.toml`.

#### Agent Deployment

This section uses the Nanobot component from the `clawchips_v0.7.0_20260815` release package as an example. The component and its installation instructions are located at:

```text
packages/nanobot-ai-0.2.2-rk3588-20260815/
packages/nanobot-ai-0.2.2-rk3588-20260815/README.md
```

This release package is intended for aarch64 Debian 12 systems. The installer prefers `linaro` as the default installation user, installs the program in `/opt/nanobot`, uses port `18790` for the Nanobot gateway, and uses port `8765` for the WebUI/WebSocket service.

**Checking the Deployment Environment**

Before deploying Nanobot, confirm that the target device meets the following requirements:

- The target device runs an aarch64 Debian 12 system.
- The target device can access APT and PyPI. Installing the optional browser components also requires access to the npm registry and `nodejs.org`.
- When using a local LLM, RKClawServer, the main model, and the required NPU runtime environment are already deployed.
- To use OCR, ASR, or Qwen3-VL, deploy `resources/skills` from the release package to `/userdata/skills` on the target device.
- The complete release package or the `packages/nanobot-ai-0.2.2-rk3588-20260815` component directory has been copied to the target device.

> **Note:** The Nanobot component directory does not include the RK3588 NPU runtime libraries, OCR/ASR/Qwen3-VL resources, or the local LLM service. The current ClawChips release package provides the related models and device-side Skills in its `models` and `resources/skills` directories. If these components are missing, the installer displays warnings, but Nanobot can still be deployed and configured to use a cloud model.

**Deploying Device-Side Skills**

To use OCR, ASR, and Qwen3-VL, run the following commands from the release package root:

```bash
cd <release-package-root>
sudo mkdir -p /userdata/skills
sudo cp -a resources/skills/. /userdata/skills/
```

The primary entry points after deployment are:

```text
/userdata/skills/rk-ocr/scripts/run.sh
/userdata/skills/rk-asr/rockasr_linux_aarch64_rk3588/demo/rockasr_demo/run.sh
/userdata/skills/qwen3-vl/run.sh
```

**Installing on the Target Device**

Enter the Nanobot component directory, switch to the root user, and run:

```bash
cd <release-package-root>/packages/nanobot-ai-0.2.2-rk3588-20260815
chmod +x install.sh verify.sh
./install.sh
./verify.sh --installed
```

The installer performs the following operations:

- Installs the base system components required by Nanobot. Browser components are not installed by default, and existing browser packages on the system are left unchanged.
- Installs Nanobot and its Python dependencies in `/opt/nanobot` without modifying system Python packages.
- When `NANOBOT_INSTALL_BROWSER_DEPS=yes` is set, additionally installs Chromium, Xvfb, x11vnc, websockify, Chinese fonts and an input method, an isolated Node.js 24 arm64 runtime, and `agent-browser` 0.33.0.
- Writes a sanitized Nanobot configuration and a base workspace during the first installation; preserves the existing configuration and user data during an upgrade.
- Sets the fixed WebUI password `clawchips` in `~/.nanobot/config.json` for the target user.
- Installs, enables, and restarts the `nanobot-gateway.service` user service.

The default installation user is `linaro`, and the default gateway port is `18790`. To specify another user or port, set the corresponding parameters before running the installation command:

```bash
NANOBOT_USER=<user-name> NANOBOT_PORT=<gateway-port> ./install.sh
```

**Installing the Optional Browser Components**

Browser components are not installed by default. When `./install.sh` is run without the browser option, the installer skips browser dependencies and leaves existing browser packages on the target system unchanged. Chat, communication channels, document processing, OCR, ASR, VLM, and other features that do not depend on the browser can still be deployed normally.

To use the device-side browser and WebUI browser synchronization, install the complete browser dependency stack:

```bash
NANOBOT_INSTALL_BROWSER_DEPS=yes ./install.sh
```

This option performs the following operations:

- Removes `chromium-x11`, if installed, and then installs `chromium`.
- Installs browser desktop components such as Xvfb, x11vnc, websockify, Chinese fonts, and an input method.
- Downloads and verifies Node.js 24 arm64 and installs it in `/opt/nanobot/runtime/node` without replacing the system Node.js installation.
- Installs `agent-browser` 0.33.0 in an isolated directory and creates the `/usr/local/bin/agent-browser` wrapper command.

> **Note:** Installing the browser dependencies replaces `chromium-x11` on the system. If an existing application depends on `chromium-x11`, confirm compatibility and schedule a maintenance window before enabling this option.

After the browser dependencies are installed, enable the browser inspector on the Agent WebUI settings page and restart Nanobot when prompted. The browser inspector is disabled in the default configuration.

**Installing Through ADB**

If the development host can connect to the target device through ADB, run the following commands in the release package:

```bash
cd <release-package-root>/packages/nanobot-ai-0.2.2-rk3588-20260815
chmod +x install-via-adb.sh
./install-via-adb.sh <device-ip>:5555
```

The installation script pushes the release package to the target device and runs the device-side installation.

To install through ADB and include the browser dependencies, run:

```bash
NANOBOT_INSTALL_BROWSER_DEPS=yes \
  ./install-via-adb.sh <device-ip>:5555
```

**Configuring the Local Model**

The default RK3588 configuration connects to the local LLM API at:

```text
http://127.0.0.1:8081/v1
```

Before using the local LLM, deploy RKClawServer and confirm that the local API is available.

**Verifying the Nanobot Service**

Run the following commands in a login session for the installation user:

```bash
nanobot --version
systemctl --user status nanobot-gateway.service
journalctl --user -u nanobot-gateway.service -f
```

To run the complete verification again, execute the following command in the Nanobot release package directory:

```bash
./verify.sh --installed
```

Default verification skips the optional browser stack. If the browser components were installed, run the following command to also verify Chromium, Xvfb, x11vnc, websockify, and `agent-browser`:

```bash
NANOBOT_INSTALL_BROWSER_DEPS=yes ./verify.sh --installed
```

When the WebUI is running normally, the device listens on port `8765`. When the Nanobot gateway is running normally, the device listens on port `18790`. When the local LLM is running normally, the device listens on port `8081`.

**Accessing the WebUI**

When the development host is connected to the target device through ADB, forward the WebUI port:

```bash
adb -s <device-ip>:5555 forward tcp:8765 tcp:8765
```

Open the following address in a browser on the development host:

```text
http://127.0.0.1:8765/
```

The initial password is `clawchips`. It is configured in `~/.nanobot/config.json` for the installation user on the target device.

## Usage Instructions

### RKClawServer Usage Instructions

#### Logging In to the WebUI

The WebUI is enabled by default in RKClawServer 0.3.2. After the service starts, enter the following address in the browser address bar, where `<device-ip>` is the actual IP address of the device:

```text
http://<device-ip>:8081/webui/
```

Login Token: `clawchips`

Enter the Token and click **进入控制台 (Enter Console)**, as shown in Figure 2. After the Token is verified, the RKClawServer administration console opens.

<p align="center">
  <img src="images/rkclawserver-login.png" alt="RKClawServer WebUI login page" width="90%">
</p>
<p align="center">Figure 2 RKClawServer WebUI Login Page</p>

The WebUI Token is the login credential for the administration console. It is not an API key for the OpenAI-compatible API. The default Token is configured in `/clawchips/RKClawServer/gateway.toml` on the target device:

```toml
[webui]
enabled = true
auth_token = "clawchips"
```

Port `8081` serves both the administration console and the inference API and must not be exposed directly to the public Internet.

#### Feature Description

RKClawServer provides the following major features:

- Dashboard

    - Displays the service status and real-time execution state.
    - Shows request, success, error, and cancellation counts; input and output Token counts; and inference latency.
    - Displays request trends for the last 1 hour, 24 hours, 7 days, or 30 days.

    The Dashboard page is shown in Figure 3. The request count, Token count, and inference latency in the figure are the device statistics at the time of capture. Actual values vary with usage.

<p align="center">
  <img src="images/rkclawserver-dashboard.png" alt="RKClawServer Dashboard page" width="90%">
</p>
<p align="center">Figure 3 RKClawServer Dashboard Page</p>

- Session Logs

    - Searches requests by session summary, session ID, model, or execution status.
    - Displays API requests and responses, model input and output, Token counts, latency, and error information.
    - Exports an individual session as a JSON file.
    - Full session content is not stored by default. To use this feature, set `logging.session_logs_enabled = true` in `gateway.toml`.

    To enable full session logs through the WebUI:

    1. Click **Server 配置 (Server Configuration)** in the navigation pane.
    2. Confirm that **表单 (Form)** is selected as the configuration editing mode, and scroll down to the **Logging** section.
    3. Enable **记录完整会话 (Record Full Sessions)**. Set **会话保留天数 (Session Retention Days)** as required.
    4. Click **校验配置 (Validate Configuration)** on the right. After validation succeeds, click **保存配置 (Save Configuration)**.
    5. During a maintenance window with no inference tasks running, click **重新加载模型 (Reload Model)** and confirm the operation.
    6. Wait until the page reports that the model reload is complete, and then return to **会话日志 (Session Logs)**.

    Session content can contain user input, model output, and tool-call parameters. Set the retention period according to data security requirements and restrict access to the WebUI.

    The Session Logs page is shown in Figure 4.

<p align="center">
  <img src="images/rkclawserver-sessions.png" alt="RKClawServer Session Logs page" width="90%">
</p>
<p align="center">Figure 4 RKClawServer Session Logs Page</p>

- Server Logs

    - Displays RKClawServer runtime logs.
    - Filters logs by level and keyword, pauses automatic refresh, or clears the current view.

- Server Configuration

    - Displays and edits runtime configuration in either a form or TOML.
    - Discovers RKNN devices and selects model, Tokenizer, Embedding, and KV cache paths through the device-side file browser.
    - Validates the configuration before saving and reloads the model after saving. If model loading fails, the service automatically rolls back to the active runtime configuration.
    - Requires an RKClawServer process restart after changes to the listening address, port, WebUI switch, Token, or data file path.

    The Server Configuration page is shown in Figure 5. Click **校验配置 (Validate Configuration)** before saving. Reloading the model temporarily interrupts the inference service.

<p align="center">
  <img src="images/rkclawserver-config.png" alt="RKClawServer Server Configuration page" width="90%">
</p>
<p align="center">Figure 5 RKClawServer Server Configuration Page</p>

- OpenAI-Compatible Inference API

    - `POST /v1/chat/completions`: Provides multi-turn text conversations with synchronous JSON and SSE streaming output.
    - `GET /v1/models`: Queries the currently loaded model.
    - `GET /healthz`: Checks whether the HTTP service process is alive.
    - `GET /readyz`: Checks whether the Tokenizer, model, and RKNN Session have been initialized.

### Agent Usage Instructions

#### Interaction Methods

**WebUI**

Enter the following address in the browser address bar, where `<device-ip>` is the actual IP address of the device:

```text
http://<device-ip>:8765/
```

Login password: `clawchips`

**QQ**

To configure the QQ channel:

1. Visit the [QQ Open Platform](https://q.qq.com/qqbot/openclaw/index.html), register and create a Bot, and obtain its App ID and App Secret.
2. Open the WebUI and click **Settings** and then **Channels** in the lower-left corner.
3. Locate the QQ configuration page and turn on **Enabled**.
4. Enter the App ID and Secret, as shown in Figure 6.
5. Click **Save** at the bottom of the page.
6. When the page asks you to restart Nanobot, click the restart button to apply the configuration.

<p align="center">
  <img src="images/qq-channel-settings.png" alt="QQ channel configuration" width="85%">
</p>
<p align="center">Figure 6 QQ Channel Configuration</p>

**WeChat**

To configure the WeChat channel:

1. Open the WebUI and click **Settings** and then **Channels** in the lower-left corner.
2. Locate the WeChat configuration page and turn on **Enabled**.
3. Click **Scan to log in** and use WeChat to scan the QR code displayed on the page, as shown in Figure 7.
4. Click **Save**.
5. When the page asks you to restart Nanobot, click the restart button to apply the configuration.

<p align="center">
  <img src="images/wechat-channel-settings.png" alt="WeChat channel configuration" width="85%">
</p>
<p align="center">Figure 7 WeChat Channel Configuration</p>

**Feishu**

To configure the Feishu channel:

1. Open the WebUI and click **Settings** and then **渠道 (Channels)** in the lower-left corner.
2. Locate the Feishu configuration page, as shown in Figure 8.
3. Turn on **启用 (Enabled)** and select the service region.
4. Click **使用飞书/Lark 扫码 (Scan with Feishu/Lark)**, scan the QR code with Feishu, and follow the on-screen instructions to create a bot.

<p align="center">
  <img src="images/feishu-scan-login.png" alt="Creating a Feishu bot by scanning a QR code" width="85%">
</p>
<p align="center">Figure 8 Creating a Feishu Bot by Scanning a QR Code</p>

5. After the bot is created, confirm that the page displays the App ID, App Secret, Encrypt Key, Verification Token, and other configuration information.
6. Click **重启 nanobot (Restart Nanobot)** at the bottom of the page, as shown in Figure 9, to apply the configuration.

<p align="center">
  <img src="images/feishu-channel-settings.png" alt="Completed Feishu channel configuration" width="85%">
</p>
<p align="center">Figure 9 Completed Feishu Channel Configuration</p>

#### Feature Examples

**Web Article Processing**

Web article processing provides the following features:

- Summarization: Send a web article URL directly through a chat tool, such as a WeChat Official Account article or an article on a content website. The system returns the main points after processing.
- Question answering: Ask follow-up questions about the article.
- Translation: Enter an instruction such as "Translate this article into Chinese" or "Translate this article into English."

The following example demonstrates summarization, question answering, and translation for a web article. The translated result is excerpted.

```text
user: /new
assistant: New session started.

user: https://www.cnx-software.com/2026/06/26/449-chuwi-unibook-14-inch-laptop-is-powered-by-an-intel-core-3-304-wildcat-lake-processor/
assistant:
CHUWI UniBook 14-inch laptop powered by Intel Core 3 304 Wildcat Lake processor:

Key Specifications:
- Price: $449 (pre-order), regular price $499
- Processor: Intel Core 3 304 "Wildcat Lake" penta-core SoC
- CPU: 1x P-cores @ 1.5/4.3 GHz + 4x LPE-cores @ 1.4/3.3 GHz
- GPU: 1-core Intel Xe3 Graphics @ 2.3 GHz (9 TOPS)
- NPU: 15 TOPS
- RAM: 8GB LPDDR5 6400 MT/s
- Storage: 256GB PCIe 3.0 SSD
- Display: 14-inch 1920×1200 IPS, 100% sRGB, 60Hz
- OS: Windows 11 Pro pre-loaded
- Battery: 53.38Wh, up to 13 hours of 1080p playback

Notes:
- Pre-order available for next 6 days
- Shipping starts July 20, 2026
- Early benchmarks show performance similar to Apple A18 Pro
- Wildcat Lake era officially launched in April 2026

user: When does this discounted price end?
assistant: According to the article, the $449 discount applies only to pre-orders and
lasts for approximately six days. Counting from today (2026-06-27), it is expected
to end on July 2, 2026.

user: Translate this article into Chinese.
assistant:
CHUWI 推出了售价 449 美元的 UniBook 笔记本电脑预购，该设备搭载 Intel
Core 3 304 五核“Wildcat Lake”SoC，配备 8GB LPDDR5 内存、256GB NVMe
SSD 以及 14 英寸 1920×1200 IPS 显示屏。
...
```

**Document Processing**

Document processing provides the following features:

- Summarization: Send a DOCX, PPTX, or PDF document directly through a chat tool. The system returns the main points after processing.
- Question answering: Ask follow-up questions about the document.
- Translation: Enter an instruction such as "Translate the document into Chinese" or "Translate the document into English."

The following example demonstrates document summarization, question answering, and translation. The translated result is excerpted.

```text
user: /new
assistant: New session started.

user: [Rockchip_Specification_ROCKIVA_SDK_CN.docx]
assistant:
This is the specification document for the Rockchip ROCKIVA SDK. It contains:

- Overview: An intelligent video analytics (IVA) algorithm SDK that can be
  embedded in NVR and IPC camera products.
- Supported platforms: RV1109/RV1126, RK3568, and RK3399Pro/RK1808 (Linux).
- Major features:
  - Perimeter detection (region intrusion, region entry, region exit, and
    line-crossing detection).
  - Face capture (quality priority, speed priority, and periodic selection).
  - Face recognition (video stream, image stream, and database import modes).
  - Facial attribute analysis (age, gender, mask, glasses, and beard).
- Performance:
  - Perimeter functions: >96% person detection rate, >95% motor/non-motor
    vehicle detection rate, and support for 40 targets.
  - Face recognition: >98% detection rate and >99% recognition rate when the
    false recognition rate is <0.1%.
  - Processing latency on RV1109/RK3568/RK3399Pro platforms.

What would you like me to do? For example:
- Extract a specific section.
- Convert the document to another format.
- Analyze performance data.
- Perform another task.

user: Which age categories are supported by facial attribute analysis?
assistant: The supported age categories are child, teenager, young adult,
middle-aged adult, and elderly adult.

user: Translate the document into English.
assistant:
Classification Status: Top Secret ( ) Confidential ( ) Internal ( ) Public (√)

Smart Video Analysis (ROCKIVA) SDK Specification

(Technical Department, Graphics Computing Platform Center)
...
```

> **Note:**
>
> - The formatting of some PDF files may not be preserved well after conversion to Markdown, which can cause layout issues in the translated document.
> - The current character limit for a single document is 32K. If the limit is exceeded, the system returns a character-limit error.

**Structured Engine**

The structured engine provides the following features:

- Automatic Speech Recognition (ASR): After an audio recording is sent, the system returns the transcription and a content summary.
- Optical Character Recognition (OCR): After an image is sent, the system extracts the text from the image and returns the extracted text and a content summary.
- Vision-Language Model (VLM): If no OCR result can be extracted from an image, the system automatically invokes the VLM to describe the image. The user can also include image-description instructions when sending an image.

**ASR**

The following example demonstrates audio transcription and summarization:

```text
user: /new
assistant: New session started.

user: [40s_rkdc.wav]
assistant:
Welcome back to the colorful world of AIoT. We are now in Rockchip's independent
exhibition area. As introduced in the previous session, the exhibition is divided
into 37 customer ecosystem areas and 13 Rockchip areas. In front of me is the
Rockchip new products and technologies area. This area presents not only our
latest chips, but also new technologies for earlier chips, which is why it is
called the new products and technologies area. You can now look at the guide map.
We are currently on the second floor of the conference venue.

assistant:
This audio introduces Rockchip's independent area at an AIoT exhibition, including
37 customer ecosystem areas and 13 Rockchip areas that showcase new products and
technologies.
```

The current ASR Real Time Factor (RTF) is approximately 0.2. The task timeout is 1,200 seconds, allowing recordings of approximately 50 minutes to be processed.

**OCR**

The following example demonstrates text extraction from an image and summarization:

```text
user: /new
assistant: New session started.

user: [xifashui.jpg]
assistant:
OCR results:
Chun Zhen Nourishing Conditioner
Product Information/Parameters
(CNY 45/kg, minimum order 100 kg)
(CNY 22/bottle, minimum order 1,000 bottles)
[Brand]: Contract manufacturing/OEM ODM
[Product Name]: Chun Zhen Nourishing Conditioner
[Product No.]: YM-X-3011
[Net Content]: 220 ml
[Target Users]: Suitable for all hair types
[Main Ingredients]: Cetearyl alcohol, oat beta-glucan, cocamidopropyl betaine,
and panthenol
[Main Function]: Conditions the hair cuticle for an immediate and lasting
improvement in shine and provides sufficient nourishment for dry hair.
(Finished product packaging)

assistant:
This image contains product information for Chun Zhen Nourishing Conditioner.
The net content is 220 ml. Its main ingredients include cetearyl alcohol and oat
beta-glucan. It is intended to condition the hair cuticle and improve shine. The
price is CNY 22 per bottle for a minimum order of 1,000 bottles.
```

**VLM**

The following example demonstrates image description:

```text
user: /new
assistant: New session started.

user: [xifashui.jpg] Please describe the image.
assistant:
The image is a product information graphic for "Chun Zhen Nourishing
Conditioner":

- Brand: Contract manufacturing/OEM ODM.
- Product name: Chun Zhen Nourishing Conditioner.
- Product number: YM-X-3011.
- Net content: 220 ml.
- Target users: Suitable for all hair types.
- Main ingredients: Cetearyl alcohol, oat beta-glucan, cocamidopropyl betaine,
  and panthenol.
- Main function: Conditions the hair cuticle to improve shine immediately and
  provide sufficient nourishment for dry hair.

The product is packaged in a green conditioner bottle with a black pump. The
lower-right corner is marked "finished product packaging."
```

**Document Library**

The document library provides the following features:

- Document archiving: Send a document and specify a document library name to save the document to that library.
- Document search and delivery: Search for a saved document using an approximate name and send it to the current communication channel.

**Archiving a Document**

The following example adds a ROCKIVA specification document to the `iva` document library:

```text
user: /new
assistant: New session started.

user: Add this document to the iva document library.
[Rockchip_RV1106_Specification_ROCKIVA_SDK_CN.pdf]
assistant: The document has been added to the iva document library at:
/home/linaro/.nanobot/workspace/file_library/文档/
Rockchip_RV1106_Specification_ROCKIVA_SDK_CN.pdf
```

**Searching for and Sending a Document**

The following example searches the document library for a ROCKIVA specification document and sends it to the current communication channel:

```text
user: /new
assistant: New session started.

user: Find the ROCKIVA specification in the document library and send it to me.
assistant: Found the ROCKIVA specification:
Rockchip RV1106 Specification ROCKIVA SDK CN.pdf
[Rockchip_RV1106_Specification_ROCKIVA_SDK_CN.pdf]
```

The current communication channel receives the document file found by the search.

**Browser Feature (Experimental)**

The browser feature is optional. Both the browser dependencies and the WebUI browser inspector are disabled by default. To use this feature, first follow "Installing the Optional Browser Components," then enable the browser inspector in the WebUI settings and restart Nanobot. Omitting the browser components does not affect basic Agent conversations, communication channels, or other non-browser features.

ClawChips can synchronize a device-side browser page to the WebUI. Users can view the page in the WebUI and interact with the browser together with the Agent. For websites that require login, users can log in directly on the synchronized page, as shown in Figure 10.

<p align="center">
  <img src="images/browser-sync.png" alt="WebUI browser synchronization page" width="90%">
</p>
<p align="center">Figure 10 WebUI Browser Synchronization Page</p>

Users can also ask the Agent in a session to open an address in the browser, retrieve the contents of the current browser page, or operate the browser.

> **Note:** The browser feature is currently experimental, and the user experience is still being optimized. When the browser is running normally, the device typically listens on ports `9222` (CDP), `5900` (VNC), and `6080` (websockify).

## Frequently Asked Questions

### The RKClawServer WebUI Cannot Be Opened

Run the following commands on the target device to check the RKClawServer service and endpoint status:

```bash
systemctl status rkclaw-server.service --no-pager
curl -sS http://127.0.0.1:8081/healthz
curl -sS http://127.0.0.1:8081/readyz
```

If the service is not running, restart it and inspect the logs:

```bash
sudo systemctl restart rkclaw-server.service
journalctl -u rkclaw-server.service -n 200 --no-pager
```

For LAN access, confirm that the development host can reach the device IP address and that port 8081 is not blocked by the device firewall. For access through USB ADB, recreate the port forwarding rule:

```bash
adb -s <device-serial-number> forward tcp:8081 tcp:8081
```

Then open `http://127.0.0.1:8081/webui/` in the development host browser. If local port 8081 is already in use, use another local port, for example:

```bash
adb -s <device-serial-number> forward tcp:18081 tcp:8081
```

Then open `http://127.0.0.1:18081/webui/`.

### `/readyz` Remains Unready for a Long Time

`/readyz` checks whether the Tokenizer, model, and RKNN Session have been initialized. If it remains unready, inspect the service logs first:

```bash
journalctl -u rkclaw-server.service -n 200 --no-pager
systemctl is-active rknn3.service
```

Check the following:

- Confirm that the RKNN, Weight, Embedding, and Tokenizer paths in `gateway.toml` match the files on the device.
- Confirm that all four model files come from the same model export. Do not mix files from different versions.
- Confirm that `runtime.device_id` matches a device that is currently enumerated. Leave it empty if the device ID is unknown.
- Confirm that the system Python version and dependencies meet the RKClawServer release requirements.
- Confirm that `rknn3.service` is `active`.

If `md5sum.txt` is included in the release model directory, verify the model files:

```bash
cd /userdata/AgentModel-V3.1-4B-RKNN
md5sum -c md5sum.txt
```

After correcting the configuration, click **校验配置 (Validate Configuration)**, **保存配置 (Save Configuration)**, and **重新加载模型 (Reload Model)** in sequence in the WebUI, or restart the service:

```bash
sudo systemctl restart rkclaw-server.service
```

### `RKNN3_ERR_DEVICE_UNAVAILABLE` Is Reported

This error generally indicates that the configured RKNN device does not exist, that another process is using the device, or that an RKNN Session was not released correctly after the previous inference process exited abnormally.

1. Run `systemctl is-active rknn3.service` and confirm that the RKNN service is running.
2. Open **Server 配置 (Server Configuration)** in the RKClawServer WebUI. In the **Runtime** section, refresh **Device ID** and select an available device. Leave Device ID empty to allow automatic device selection if the correct value is unknown.
3. Check whether another model service or inference program is using the same NPU. Stop unnecessary processes and reload the model.
4. Avoid using `kill -9` to terminate RKClawServer during model inference.
5. If the device remains unavailable after RKClawServer is restarted, reboot the device during a maintenance window after confirming that other services on the device will not be affected.

### Changes to Server Configuration Do Not Take Effect After Saving

**保存配置 (Save Configuration)** writes changes to the configuration file but does not automatically apply every runtime parameter. Perform the appropriate action for the changed settings:

- Model paths, Runtime, sampling parameters, XGrammar, Native Sampling, and Logging settings: Click **重新加载模型 (Reload Model)** after saving.
- Process-level settings such as the listening address, port, WebUI switch, WebUI Token, and WebUI data file path: Run `sudo systemctl restart rkclaw-server.service` after saving.

Use the following sequence:

1. Click **校验配置 (Validate Configuration)** and confirm that validation succeeds.
2. Click **保存配置 (Save Configuration)**.
3. Reload the model or restart RKClawServer as indicated on the page.
4. Access `/readyz` again and confirm that the service has returned to the ready state.

During a model reload, the service stops accepting new requests and waits for active requests to finish. If model loading fails, RKClawServer attempts to restore the last successfully loaded configuration and model.

### Full Content Is Missing from Session Logs

Full session content is not stored by default. To record it through the WebUI:

1. Open **Server 配置 (Server Configuration)** and select **表单 (Form)**.
2. Scroll down to **Logging** and enable **记录完整会话 (Record Full Sessions)**.
3. Set **会话保留天数 (Session Retention Days)** as required.
4. Click **校验配置 (Validate Configuration)**, **保存配置 (Save Configuration)**, and **重新加载模型 (Reload Model)** in sequence.
5. After the model reload is complete, submit a new request and then open **会话日志 (Session Logs)**.

Full content is recorded only for new requests made after the configuration takes effect. Historical sessions cannot be backfilled. If no full content is recorded, confirm that `gateway.toml` contains the following setting and that the current runtime configuration has been reloaded:

```toml
[logging]
session_logs_enabled = true
```

Session logs can contain user input, model output, and tool-call parameters. Restrict WebUI access and configure an appropriate retention period according to data security requirements.

### The Agent WebUI Opens, but Messages Receive No Response

First, confirm that the local model service is available on the target device:

```bash
curl -sS http://127.0.0.1:8081/readyz
curl -sS http://127.0.0.1:8081/v1/models
```

`/readyz` must return success, and `/v1/models` must include `AgentModel`. Then check `~/.nanobot/config.json` for the target installation user. Confirm that the local model address is `http://127.0.0.1:8081/v1` and that the model ID matches the value returned by `/v1/models`.

Run the following commands in a Nanobot installation-user login session to inspect and restart the gateway:

```bash
systemctl --user status nanobot-gateway.service
journalctl --user -u nanobot-gateway.service -n 200 --no-pager
systemctl --user restart nanobot-gateway.service
```

If a request remains pending, open the RKClawServer Dashboard and check for requests that have been running or queued for a long time. You can also run `./verify.sh --installed` in the Nanobot release package directory to verify the installed instance, dependency commands, services, and ports.

### Messages Cannot Be Received Through QQ, WeChat, or Feishu

Send a message directly in the Agent WebUI first to confirm that the Agent and local model respond normally. If the WebUI also does not respond, follow the instructions in "The Agent WebUI Opens, but Messages Receive No Response."

If only the communication channel cannot send or receive messages, check the following:

1. In **Settings** > **Channels** in the WebUI, confirm that the corresponding channel is enabled.
2. Confirm that channel credentials such as the App ID, Secret, Token, or QR-code login state are complete and valid.
3. Click **Save**, and restart Nanobot when prompted.
4. Confirm that the device can access the corresponding platform, that the system time is correct, and that the platform-side bot, permissions, and event configuration are available.
5. If the WeChat QR-code login session has expired, scan the QR code again.
6. Inspect the runtime logs in a login session for the Nanobot installation user:

```bash
journalctl --user -u nanobot-gateway.service -n 200 --no-pager
```

After changing channel settings, restart the gateway:

```bash
systemctl --user restart nanobot-gateway.service
```
