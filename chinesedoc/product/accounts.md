---
icon: book-open
---

# 账号与权限指南

本指南串联注册、认证、团队、角色、预算和凭证准备。完成后，应能确认“谁在什么团队下，用哪个凭证调用哪些资源，费用由谁承担”。

| 步骤 | 操作 | 完成标准 |
| --- | --- | --- |
| 注册与登录 | 从[控制台](https://console.nscloud.ai/)按页面流程注册、登录 | 能进入个人或团队工作区 |
| 身份认证 | 按业务和页面要求完成[实名认证](../account-guide/account-guide-2/shi-ming-ren-zheng.md) | 确认认证状态及可用服务 |
| 团队与角色 | 按[团队管理](../account-guide/account-guide-2/tuan-dui-guan-li.md)邀请成员并分配职责 | 确认当前团队、管理员及资源可见范围 |
| 预算与费用 | 设置[团队预算](../account-guide/account-guide-2/tuan-dui-yu-suan-guan-li.md)，核对[商业规则](billing.md) | 明确费用归属、额度和异常处理人 |
| 凭证管理 | 按[API 接入与凭证管理](api-access.md)创建、保管和轮换凭证 | 模型调用 Key 与管理查询 Token 分开使用 |
| 首次验证 | 执行[快速入门](getting-started.md)，检查[用量与日志](observability.md) | 请求成功，团队与费用归属符合预期 |

## 智能路由权限

配置路由和调用路由是不同任务。管理员先确认环境允许创建路由、候选模型获授权，再向应用提供准确调用标识、支持协议、API 地址和调用凭证。应用调用前，按[路由教程](routing-tutorial.md)验证实际访问权限。

成员离职或职责变化时，核对角色、团队资源及其使用的应用凭证；需要更换凭证时先部署新凭证并验证，再停用旧凭证。角色变更后的实际权限以当前环境为准，操作步骤见[账户与费用管理指南](../account-guide/README.md)。
