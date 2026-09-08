<div align="center">
  <img src="res/logo.png" width="300" alt="ClawChips logo" />
  <h1>ClawChips</h1>
**ClawChips**: 面向端侧部署优化Agent的开源解决方案。

**[English](./README.md) | 中文**
</div>

ClawChips开源项目是一套面向RK芯片端侧部署和优化Agent的开源参考解决方案。当前提供了端侧LLM模型网关能够作为LLM provider接入各个agent harness框架，优化端侧模型的延迟和执行效果。

## 核心特性

- **OpenAI 兼容接口**：支持 Chat Completions、模型查询、JSON 响应和 SSE 流式输出。
- **面向 Agent 场景**：支持 thinking、tool results、并行 tool calls、ToolCall 纠错，以及可选的 XGrammar 约束生成。
- **端侧模型推理**：直接集成 RKNN3 Toolkit Lite，支持 RK1820/RK1828 部署，支持Qwen3/Qwen3.5/Gemma4等模型。
- **完整运行能力**：提供请求排队、KV-Cache 持久化、健康检查、日志、配置管理和内置 WebUI。

## RKClawServer 架构

<p align="center">
  <img src="res/rkclawserver-architecture.png" width="1000" alt="RKClawServer 架构：Agent Harness、服务模块与 RKNN Backend" />
</p>

Agent Harness 可将 RKClawServer 作为标准 OpenAI 兼容模型服务使用。RKClawServer 还提供 `GET /v1/models`、`GET /healthz` 和 `GET /readyz`；启用管理界面后，可通过 `http://<设备 IP>:8081/webui/` 访问。

## 仓库内容

- [`RKClawServer/`](./RKClawServer/README.md)：RKClawServer 源码。
- [`Rockchip_RK1820_RK1828_User_Guide_ClawChips_CN.md`](./docs/Rockchip_RK1820_RK1828_User_Guide_ClawChips_CN.md)：完整 V0.7.0 中文安装、配置、使用和排障指南。
- [`release-manifest.yaml`](./release-manifest.yaml)：固定的上游 commit 和预编译库 SHA256。

Agent Harness、模型、RKNN3 Toolkit Lite，以及部署到 `/userdata/skills` 的板端算法资源由离线产品发布包提供，不包含在本 Git 源码仓库中。

## 安装指南

ClawChips 0.7.0 支持以下三种安装方式：

- **烧写固件**：通过完整系统镜像进行首次部署。
- **App Portal**：访问 `http://<设备 IP>:18090`，在应用列表中安装并启动 ClawChips。
- **手动部署**：分别部署 RKClawServer 和 Agent Harness，适合开发和定制集成。

完整的环境要求、安装、配置、验证和排障步骤请参阅 [ClawChips 使用指南](./docs/Rockchip_RK1820_RK1828_User_Guide_ClawChips_CN.md)。

## 组件版本

| 组件 | 版本 |
| --- | --- |
| ClawChips | 0.7.0 |
| RKClawServer | 0.3.2（`v0.3.2-source.1`） |

精确 commit 与 SHA256 记录在 [`release-manifest.yaml`](./release-manifest.yaml)。

## 诚邀开发者“一起玩出百样精彩”

为全力支撑开发者高效开发与创新，我们特别推出专属共创支持机制。

您可以扫描下方二维码申请 RK3588 + RK1828 开发套件的无偿借用权益。我们将根据申请质量及适配情况，为企业和开发者提供为期一个月的套件体验机会，方便大家更便捷地体验 ClawChips 的完整能力、打磨优质技能。

<p align="center">
  <img src="res/baoming.png" width="240" alt="开发套件报名二维码" />
</p>

## 许可证

ClawChips 与 RKClawServer 使用 MIT 许可证。随仓库分发的第三方源码和库保留各自的上游许可证，详见 [`THIRD_PARTY_NOTICES.md`](./THIRD_PARTY_NOTICES.md)。
