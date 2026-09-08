<div align="center">
  <img src="res/logo.png" width="300" alt="ClawChips logo" />
  <h1>ClawChips</h1>
**ClawChips**: An open-source solution optimized for deploying agents on edge devices.

**English | [中文](./README_ZH.md)**
</div>

ClawChips is an open-source reference solution for deploying and optimizing agents on Rockchip devices. It currently provides an on-device LLM gateway that can serve as an LLM provider for various agent harness frameworks, optimizing the latency and execution performance of on-device models.

## Highlights

- **OpenAI-compatible API:** Supports Chat Completions, model discovery, JSON responses, and SSE streaming.
- **Designed for agent workloads:** Supports thinking, tool results, parallel tool calls, ToolCall correction, and optional XGrammar-constrained generation.
- **On-device model inference:** Directly integrates RKNN3 Toolkit Lite, with support for RK1820/RK1828 deployments and models such as Qwen3, Qwen3.5, and Gemma4.
- **Complete runtime capabilities:** Provides request queueing, KV-Cache persistence, health checks, logging, configuration management, and a built-in WebUI.

## RKClawServer architecture

<p align="center">
  <img src="res/rkclawserver-architecture.png" width="1000" alt="RKClawServer architecture: Agent Harness, server modules, and RKNN Backend" />
</p>

The Agent Harness can use RKClawServer like any OpenAI-compatible model provider. RKClawServer also exposes `GET /v1/models`, `GET /healthz`, and `GET /readyz`; its management UI is available at `http://<device-ip>:8081/webui/` when enabled.

## Repository contents

- [`RKClawServer/`](./RKClawServer/README.md): RKClawServer source code.
- [`Rockchip_RK1820_RK1828_User_Guide_ClawChips_EN.md`](./docs/Rockchip_RK1820_RK1828_User_Guide_ClawChips_EN.md): complete English V0.7.0 installation, configuration, usage, and troubleshooting guide.
- [`release-manifest.yaml`](./release-manifest.yaml): pinned upstream commits and SHA256 checksums for prebuilt libraries.

The Agent Harness, models, RKNN3 Toolkit Lite, and board-side algorithm resources deployed under `/userdata/skills` are provided in the offline product release package and are not included in this Git source repository.

## Installation guide

ClawChips 0.7.0 supports three installation methods:

- **Flash firmware:** Use a complete system image for initial deployment.
- **App Portal:** Visit `http://<device-ip>:18090`, then install and start ClawChips from the application list.
- **Manual deployment:** Deploy RKClawServer and the Agent Harness separately for development and custom integration.

For complete environment requirements, installation, configuration, verification, and troubleshooting instructions, see the [ClawChips User Guide](./docs/Rockchip_RK1820_RK1828_User_Guide_ClawChips_EN.md).

## Versions

| Component | Version |
| --- | --- |
| ClawChips | 0.7.0 |
| RKClawServer | 0.3.2 (`v0.3.2-source.1`) |

Exact commits and SHA256 checksums are recorded in [`release-manifest.yaml`](./release-manifest.yaml).

## Join us — developers, explore countless possibilities together

To support efficient development and innovation, we are launching a dedicated co-creation support program.

Scan the QR code below to apply for a complimentary loan of an RK3588 + RK1828 development kit. Based on the quality and suitability of each application, we will offer enterprises and developers a one-month trial so they can experience the full capabilities of ClawChips more easily and refine high-quality skills.

<p align="center">
  <img src="res/baoming.png" width="240" alt="Development kit registration QR code" />
</p>

## License

ClawChips and RKClawServer are licensed under the MIT License. Third-party source code and libraries distributed with this repository retain their respective upstream licenses; see [`THIRD_PARTY_NOTICES.md`](./THIRD_PARTY_NOTICES.md) for details.
