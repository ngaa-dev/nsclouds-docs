---
icon: tent-double-peak
---

# Semantic Caching

Caching is supported for the following request types:

1. completion
2. text\_completion
3. embedding
4. transcription
5. rerank
6. image\_generation

{% hint style="info" %}
Caching is enabled by default for image_generation and disabled for other types. To enable it for other types, specify the corresponding header manually.
{% endhint %}

## 1、/v1/chat/completions example

Control chat caching by adding the <mark style="color:$primary;">`cache`</mark> field to the request body.

### 1.1、Allow caching on the first request (disabled by default) <a href="#h3-1-1" id="h3-1-1"></a>

<pre class="language-hurl"><code class="lang-hurl">$curl -s https://aillm.nsclouds.com/v1/chat/completions
-H "Authorization: Bearer sk-xxxxxx"
-H "Content-Type: application/json"
-d '{
<strong>    "model": "gpt-4o-mini",
</strong>    "messages": [
        {"role": "system", "content": "You are a helpful assistant"},
        {"role": "user", "content": "Summarize the benefits of caching in 30 words"}
    ],
    "cache": { "no-cache": false, "no-store": false }
}'
</code></pre>

Field meanings:

| Field                                              | Purpose                                                                                                           |
| ----------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| <mark style="color:$primary;">`no-cache`</mark> | Set to <mark style="color:$primary;">`true`</mark> to skip reading the cache;<mark style="color:$primary;">`false`</mark> allows cache hits. |
| <mark style="color:$primary;">`no-store`</mark> | Set to <mark style="color:$primary;">`true`</mark> to prevent cache writes.                                                       |

### 1.2、Cache hit on the second request <a href="#h3-1-2" id="h3-1-2"></a>

Repeat the first question. The gateway finds a highly similar cached question and responds from the cache. Similarity has a maximum of 1; the system treats scores of at least 0.9 as the same question.

```hurl
$ curl -s https://aillm.nsclouds.com/v1/chat/completions \
  -H "Authorization: Bearer sk-xxxxxx" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "qwen-max-latest",
    "messages": [
      {"role": "system", "content": "You are a helpful assistant"},
      {"role": "user", "content": "Summarize the benefits of caching in 30 words"}
    ],
    "cache": { "no-cache": false, "no-store": false }
  }'
```

The response headers include a similarity field:

```hurl
x-llm-semantic-similarity: 0.9999993
```

### 1.3、Cache miss on the third request <a href="#h3-1-3" id="h3-1-3"></a>

```bash
$ curl -s https://aillm.nsclouds.com/v1/chat/completions \
  -H "Authorization: Bearer sk-xxxxxx" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "qwen-max-latest",
    "messages": [
      {"role": "system", "content": "You are a helpful assistant"},
      {"role": "user", "content": "Tell me a joke"}
    ],
    "cache": { "no-cache": false, "no-store": false }
  }'
```

The response header includes similarity below the 0.9 threshold. The cache is missed, so the result comes from the upstream model.

```hurl
x-llm-semantic-similarity: 0.7273031
```

## 2、/v1/images/generations example (caching enabled by default)

Image generation uses caching in the same way as text chat.\
On the first request there is no highly similar cache entry. The upstream model supplies the result, which is then cached.

<pre class="language-bash"><code class="lang-bash">$ curl -s
   -X POST "https://aillm.nsclouds.com/v1/images/generations"
   -H "Authorization: Bearer sk-xxxxxx"
<strong>   -H "Content-Type: application/json"
</strong>   -d '{
      "model": "volcengine/doubao-seedream-4-0-250828",
      "prompt": "Generate a close-up of a dog lying on grass",
      "cache": { "no-cache": false, "no-store": false }
   }'
</code></pre>

The response header includes similarity below the 0.9 threshold. The cache is missed, so the result comes from the upstream model.

```hurl
x-llm-semantic-similarity: 0.2185132
```

Repeat the same request to receive the result directly from the cache.

<pre class="language-bash"><code class="lang-bash">$ curl -s
<strong>    -X POST "https://aillm.nsclouds.com/v1/images/generations"
</strong>    -H "Authorization: Bearer sk-xxxxxx"
    -H "Content-Type: application/json"
    -d '{
        "model": "volcengine/doubao-seedream-4-0-250828",
        "prompt": "Generate a close-up of a dog lying on grass",
        "cache": { "no-cache": false, "no-store": false }
    }'
</code></pre>

The response header includes similarity, indicating a cache hit. The result comes directly from the cache.

```hurl
x-llm-semantic-similarity: 1.0
```

## 3、Explicitly disable caching

In the request body, set <mark style="color:$primary;">`cache`</mark> to <mark style="color:$primary;">`"cache": { "no-cache": true }`</mark>&#x20;

```bash
$ curl -s \
  -X POST "https://aillm.nsclouds.com/v1/images/generations" \
  -H "Authorization: Bearer sk-xxxxxx" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "volcengine/doubao-seedream-4-0-250828",
    "prompt": "Generate a mysterious image",
    "cache": { "no-cache": true }
  }'
```

The response headers **will not** include <mark style="color:$primary;">`x-llm-semantic-similarity`</mark>, indicating that the cache was bypassed and the result came directly from the upstream model.
