---
icon: cubes
---

# 计费说明

## 计费方式

大模型调用基于 **Token 消耗进行计费**，区分输入、输出 Token 分别统计核算，系统自动记录每一次调用的用量明细，提供用量台账、消费账单查询，消费数据全程可审计，使用成本费用由以下两部分组成：

* **输入 Token（Input Tokens）**：用户发送给模型的prompt 内容所消耗的 token 数
* **输出 Token（Output Tokens）**：模型生成的响应内容所消耗的 token 数

最终费用 = 输入 Token 数 × 输入单价 + 输出 Token 数 × 输出单价

{% hint style="info" %}
不同模型的 Token 单价不同，请参阅 [模型工厂页面](https://console.nsclouds.com/aillm/model) 查看各模型的具体价格。
{% endhint %}

<figure><img src="../../../.gitbook/assets/中——日志.png" alt=""><figcaption></figcaption></figure>

#### 日志基础信息

deepseek-v4.1-flash-large2 词元数：319K（319K + 207K + 27K），缓存词元数 = 256K&#x20;

原始输入 token=319K，输出 token=207K，缓存词元 256K。

#### 计算过程

输入价格：¥0.001200 / 1M tokens 输出价格：¥0.004000 / 1M tokens 缓存读取价格：¥0.002400 / 1M tokens

输入 319K tokens / 1M tokens × ¥0.001200 + 缓存 256K tokens / 1M tokens × ¥0.002400

输出 207K tokens / 1M tokens × ¥0.004000 = ¥0.0009972



## 计费判定规则

* 若请求未能抵达模型（参数异常、认证失败、限流拦截等），不予计费；
* 因平台服务故障返回 500、503、504 错误，不予计费；
* 请求正常送达模型并进入推理流程，返回 200、499 状态码，进行全额计费。

> <mark style="color:$success;">**最佳实践**</mark>
>
> * <mark style="color:$success;">合理设置</mark> <mark style="color:$primary;">`max_tokens`</mark> <mark style="color:$success;">参数控制最大生成长度，避免不必要的 token 消耗</mark>
> * <mark style="color:$success;">如需中途停止生成，建议使用</mark> <mark style="color:$primary;">`max_tokens`</mark> <mark style="color:$success;">做预先控制，而非直接断开连接</mark>
> * <mark style="color:$success;">合理设置客户端超时时间（建议 ≥ 60 秒），避免因超时导致的意外断连</mark>
