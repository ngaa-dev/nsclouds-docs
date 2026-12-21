---
icon: bolt
description: 准备 NSCloud 账号、选择模型并完成首次 API 调用。
---

# 新手指引

本指南帮助您完成从账号准备到首次模型调用的基本流程。开始前，请准备可用账号，并确认您具备目标服务的访问权限。

## 1. 注册并登录

访问 [NSCloud 控制台](https://console.nscloud.ai/)，按页面提示注册并登录。如已有账号，直接登录即可。

## 2. 完成账号与费用准备

根据页面提示完成必要的[实名认证](../../account-guide/account-guide-2/shi-ming-ren-zheng.md)，并在财务中心确认余额与支付状态。充值操作请参阅[账户充值与管理](../../account-guide/account-guide-2/zhang-hu-chong-zhi-yu-guan-li.md)。

控制台提供[套餐订阅](https://console.nscloud.ai/aillm/packages)入口。使用套餐前，请核对可用模型、有效期、额度及速率限制；具体购买选项和适用条件以当前页面为准。

## 3. 选择并体验模型

在[模型工厂](https://console.nscloud.ai/aillm/model)查看模型能力、价格和可用状态，再进入[新建对话](https://console.nscloud.ai/aillm/chat)体验效果。操作说明请参阅[在线体验](zai-xian-ti-yan.md)。

## 4. 创建 API Key

打开 [API Keys](https://console.nscloud.ai/aillm/api-keys)，创建用于模型调用的密钥，并按页面提示妥善保存。应用应从环境变量或受保护的配置中读取密钥，避免写入公开代码、前端页面或共享文档。

管理端 API 使用独立的 API Token，不应将其作为模型调用密钥。

## 5. 发起首次 API 请求

从侧栏 **API中心 → AI网关模型API** 选择能力分类和服务提供商，打开目标接口文档：

1. 确认模型标识及其支持的协议。
2. 按文档配置服务地址、认证头和必填参数。
3. 使用接口页面的请求示例发起调用，检查状态码与响应内容。

控制台地址用于网页操作；模型 API 的服务地址请以对应接口文档为准。

如需接入编程工具或智能体，请参阅[已适配工具列表](../ai-guide-4/README.md)。

## 6. 查看用量并排查问题

调用后，在[使用情况](https://console.nscloud.ai/aillm/usage)中查看用量与费用，在[访问日志](https://console.nscloud.ai/aillm/logs)中检查请求状态。出现问题时，先核对凭证、模型标识、参数与账户状态；仍无法解决时，请参阅[常见问题](../../help-center/help-center.md)或[提交工单](../../help-center/wen-ti-gong-dan-ti-jiao.md)。
