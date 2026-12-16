---
icon: tent-double-peak
---

# 语义缓存使用

产品支持以下调用类型使用缓存：

1. completion
2. text\_completion
3. embedding
4. transcription
5. rerank
6. image\_generation

{% hint style="info" %}
image\_generation 默认开启缓存，其他类型默认不缓存，开启需要手工指定对应的Header头
{% endhint %}

## 1、/v1/chat/completions 示例

聊天接口的缓存控制：只需在请求体加入 <mark style="color:$primary;">`cache`</mark> 字段即可。

### 1.1、首次请求设置允许缓存（默认不允许缓存） <a href="#h3-1-1" id="h3-1-1"></a>

<pre class="language-hurl"><code class="lang-hurl">$curl -s https://aillm.nsclouds.com/v1/chat/completions
-H "Authorization: Bearer sk-xxxxxx"
-H "Content-Type: application/json"
-d '{
<strong>    "model": "gpt-4o-mini",
</strong>    "messages": [
        {"role": "system", "content": "你是乐于助人的助手"},
        {"role": "user", "content": "用 30 个字总结缓存的好处"}
    ],
    "cache": { "no-cache": false, "no-store": false }
}'
</code></pre>

字段含义：

| 字段                                              | 作用                                                                                                           |
| ----------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| <mark style="color:$primary;">`no-cache`</mark> | 设为 <mark style="color:$primary;">`true`</mark> 时不读取缓存；<mark style="color:$primary;">`false`</mark> 表示允许命中缓存。 |
| <mark style="color:$primary;">`no-store`</mark> | 设为 <mark style="color:$primary;">`true`</mark> 时不写入缓存。                                                       |

### 1.2、第二次请求命中缓存 <a href="#h3-1-2" id="h3-1-2"></a>

重复第一次请求的问题，网关发现缓存里有相似度极高的问题，从缓存读取并响应。相似度最大为1，系统设置大于等于0.9就是相同问题。

```hurl
$ curl -s https://aillm.nsclouds.com/v1/chat/completions \
  -H "Authorization: Bearer sk-xxxxxx" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "qwen-max-latest",
    "messages": [
      {"role": "system", "content": "你是乐于助人的助手"},
      {"role": "user", "content": "用 30 个字总结缓存的好处"}
    ],
    "cache": { "no-cache": false, "no-store": false }
  }'
```

返回头部片段多了一个字段，代表相似度：

```hurl
x-llm-semantic-similarity: 0.9999993
```

### 1.3、第三次请求未命中缓存 <a href="#h3-1-3" id="h3-1-3"></a>

```bash
$ curl -s https://aillm.nsclouds.com/v1/chat/completions \
  -H "Authorization: Bearer sk-xxxxxx" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "qwen-max-latest",
    "messages": [
      {"role": "system", "content": "你是乐于助人的助手"},
      {"role": "user", "content": "讲一个笑话吧"}
    ],
    "cache": { "no-cache": false, "no-store": false }
  }'
```

返回头部包含相似度字段，但是没有超过0.9，未命中缓存，从上游模型获取结果

```hurl
x-llm-semantic-similarity: 0.7273031
```

## 2、/v1/images/generations 示例（默认允许缓存）

图片生成接口和文本聊天的缓存使用方式是一样的\
第一次请求，缓存里没有相似度高的记录，从上游模型获取结果，同时结果被缓存

<pre class="language-bash"><code class="lang-bash">$ curl -s
   -X POST "https://aillm.nsclouds.com/v1/images/generations"
   -H "Authorization: Bearer sk-xxxxxx"
<strong>   -H "Content-Type: application/json"
</strong>   -d '{
      "model": "volcengine/doubao-seedream-4-0-250828",
      "prompt": "生成狗狗趴在草地上的近景画面",
      "cache": { "no-cache": false, "no-store": false }
   }'
</code></pre>

返回头部包含相似度字段，但是没有超过0.9，未命中缓存，从上游模型获取结果

```hurl
x-llm-semantic-similarity: 0.2185132
```

再次发送相同请求，命中缓存，直接从缓存返回结果

<pre class="language-bash"><code class="lang-bash">$ curl -s
<strong>    -X POST "https://aillm.nsclouds.com/v1/images/generations"
</strong>    -H "Authorization: Bearer sk-xxxxxx"
    -H "Content-Type: application/json"
    -d '{
        "model": "volcengine/doubao-seedream-4-0-250828",
        "prompt": "生成狗狗趴在草地上的近景画面",
        "cache": { "no-cache": false, "no-store": false }
    }'
</code></pre>

返回头部包含相似度字段，命中缓存，直接从缓存获取结果

```hurl
x-llm-semantic-similarity: 1.0
```

## 3、显式关闭缓存

请求体中的 <mark style="color:$primary;">`cache`</mark> 字段设置为 <mark style="color:$primary;">`"cache": { "no-cache": true }`</mark>&#x20;

```bash
$ curl -s \
  -X POST "https://aillm.nsclouds.com/v1/images/generations" \
  -H "Authorization: Bearer sk-xxxxxx" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "volcengine/doubao-seedream-4-0-250828",
    "prompt": "生成一张神秘的图片",
    "cache": { "no-cache": true }
  }'
```

响应头中 **不会** 出现 <mark style="color:$primary;">`x-llm-semantic-similarity`</mark>，说明完全绕过缓存，直接从上游模型获取结果。
