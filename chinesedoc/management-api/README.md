---
description: 统一连接消费明细、用量分析与账户资金，构建清晰的模型服务运营视图。
---

# 管理端API

连接模型调用与财务管理，让每一笔消费清晰可查。NewStream 管理 API 提供逐笔消费明细、用量汇总与账户余额查询，帮助企业将费用核对、用量分析与资金监控融入业务系统，构建统一的模型服务运营视图。

## 接口导航

<table data-column-title-hidden data-view="cards">
<thead><tr><th align="center"></th><th align="center"></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead>
<tbody>
<tr><td align="center"><a href="consumptions.md"><strong>消费明细查询</strong></a></td><td align="center">追踪单次模型调用、Token 用量与结算金额。</td><td><a href="consumptions.md">消费明细查询</a></td></tr>
<tr><td align="center"><a href="usage.md"><strong>用量汇总查询</strong></a></td><td align="center">按小时或自然日查看模型用量与消费。</td><td><a href="usage.md">用量汇总查询</a></td></tr>
<tr><td align="center"><a href="balance.md"><strong>账户余额查询</strong></a></td><td align="center">查询余额、信用额度及已用信用。</td><td><a href="balance.md">账户余额查询</a></td></tr>
</tbody>
</table>

## 从调用记录到资金全貌

面向模型服务的日常运营，管理 API 将请求级明细、周期用量与账户资金串联起来，为业务系统提供一致的查询入口。

| 业务场景      | 对应能力                                |
| --------- | ----------------------------------- |
| 费用核对与问题追踪 | 通过请求标识定位单次调用，核对模型、Token 用量与入账金额。    |
| 用量分析与成本管理 | 按小时或自然日查看各 API Key 的请求规模、结算情况与消费趋势。 |
| 账户资金监控    | 读取余额、信用额度及已用信用，掌握当前账户资金状况。          |

## 接口概览

| 接口                                               | 方法         | 路径                                     |
| ------------------------------------------------ | ---------- | -------------------------------------- |
| [消费明细查询](xiao-fei-yu-yong-liang/consumptions.md) | GET 或 POST | `/open-api/ai/v1/billing/consumptions` |
| [用量汇总查询](xiao-fei-yu-yong-liang/usage.md)        | GET 或 POST | `/open-api/ai/v1/billing/usage`        |
| [账户余额查询](zhang-hu-zi-jin/balance.md)             | GET 或 POST | `/open-api/account/v1/balance`         |

## 查询账户

| 调用时的身份            | 可查询的账户   |
| ----------------- | -------- |
| 当前团队管理员           | 当前团队财务账户 |
| 未加入团队、团队普通成员或只读成员 | 本人财务账户   |

历史查询也按调用时的身份确定账户。团队或角色变更后，后续请求使用新的账户范围。消费明细和用量汇总覆盖该账户下全部 API Key，要查看其中一个 Key，可传入它的公开标识 `app_key_id`。余额查询返回该账户共享的资金信息。

## 开始接入

首次使用时，建议按以下顺序完成接入：

1. 在控制台“账号与安全 → API 权限”中创建并保存 API Token。
2. 阅读[接入指南](jie-ru-shuo-ming/request.md)，确认认证方式、接口时区与查询范围。
3. 根据业务场景选择接口，并按[响应格式](jie-ru-shuo-ming/request.md#响应格式)处理查询结果。

所有接口均支持 GET 与 POST，统一返回 JSON。示例中的 `https://api.example.com` 为占位地址，请替换为实际接入地址。

* [逐笔消费明细](xiao-fei-yu-yong-liang/consumptions.md)：追踪单次调用的模型、Token 用量与结算金额。
* [用量汇总](xiao-fei-yu-yong-liang/usage.md)：按小时或自然日查看各 API Key 的消费与结算情况。
* [查询账户余额](zhang-hu-zi-jin/balance.md)：获取余额、信用额度及已用信用的账户快照。

有关返回值与故障处理，请参阅[响应格式](jie-ru-shuo-ming/request.md#响应格式)和[状态码与错误处理](jie-ru-shuo-ming/request.md#状态码与错误处理)。
