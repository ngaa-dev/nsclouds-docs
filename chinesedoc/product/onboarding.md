---
icon: book-open
---

# 新手入门

本章节面向首次使用 NSCloud 的个人开发者和团队。建议先完成账号与费用准备，再根据使用方式选择在线体验、应用 API 或工具接入，最后核对用量与调用结果。

## 开始前

* 了解[产品简介](overview.md)与[模型能力与选型](models.md)，确认目标任务及需要的模型能力；不熟悉的概念可查阅[术语表](glossary.md)。
* 准备可登录的账号。团队使用时，先确认所在团队、角色权限及费用归属，再创建凭证。
* 准备一组不含敏感信息的测试输入，并确认账户资金或适用套餐权益。模型可用状态、价格和限制以控制台及对应接口文档为准。

## 推荐入门流程

| 步骤 | 操作与完成标准 | 详细说明 |
| --- | --- | --- |
| 1. 准备账号 | 注册登录，按页面要求完成认证，确认个人或团队身份 | [账户与费用管理指南](../account-guide/README.md)、[实名认证](../account-guide/account-guide-2/shi-ming-ren-zheng.md) |
| 2. 准备费用 | 核对余额或套餐范围，确认目标模型的计费方式 | [购买指南](billing.md)、[账户充值与管理](../account-guide/account-guide-2/zhang-hu-chong-zhi-yu-guan-li.md) |
| 3. 选择并体验模型 | 核对能力、模型标识与可用状态，用代表性输入评估输出 | [模型能力与选型](models.md)、[在线体验](../ai-guide/ai-guide-2/zai-xian-ti-yan.md) |
| 4. 完成接入 | 按使用方式完成首次请求或工具配置，检查响应结果 | [快速入门](getting-started.md)、[已适配工具列表](../ai-guide/ai-guide-4/README.md) |
| 5. 核对结果 | 关联请求、访问日志及用量记录，确认凭证与费用归属 | [用量分析与访问日志](observability.md) |

## 选择使用方式

| 使用方式 | 推荐阅读路径 |
| --- | --- |
| 在浏览器中体验模型 | [在线体验](../ai-guide/ai-guide-2/zai-xian-ti-yan.md)，评估效果后再决定接入方式 |
| 将模型集成到自己的应用 | [快速入门](getting-started.md) → [API 接入与凭证管理](api-access.md) → [模型 API 参考](../api-reference/zh/README.md) |
| 配置开发工具或智能体 | [已适配工具列表](../ai-guide/ai-guide-4/README.md)，按对应工具说明配置模型、地址及凭证 |
| 对接内部用量或财务系统 | [账户与团队管理](governance.md) → [控制台 API 接入指南](../api-reference/management-api/readme/request.md) |

模型调用使用 API Key；管理端查询使用独立的 API Token。地址、认证及参数分别以对应接口文档为准。

## 入门之后

首次调用成功后，通过[操作指南](console.md)管理凭证、用量及账户；准备上线时阅读[最佳实践](production.md)。模型能力和工具配置查阅[AI网关用户指南](../ai-guide/README.md)，认证、团队、充值及账单查阅[账户与费用管理指南](../account-guide/README.md)。遇到异常时，从[常见问题与支持](troubleshooting.md)开始排查。

## 环境与接入前检查

首次配置客户端前，请按[环境准备与前置条件](prerequisites.md)检查网络、权限、运行环境与凭证注入方式。开发侧接口分类与集成路径见[开发与 API 参考](development.md)；需要自动选择模型时，先阅读[智能路由](routing.md)并在测试环境验证。

[账号与权限指南](accounts.md)提供注册、认证、团队、预算和凭证准备的完整检查路径。
