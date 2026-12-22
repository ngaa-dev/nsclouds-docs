# GitBook 免费结构、双语同步与发布

## 发布结构与套餐边界

本仓库按 GitBook 官方 Free 套餐的公开文档发布能力组织：一个文档站点，两个直接列在 `site.structure` 下的中英文内容变体（Content variants）。不声明 `section`、`section-group`、顶部外部链接或付费访问条件。

官方依据：[套餐对比](https://www.gitbook.com/pricing)、[内容变体](https://gitbook.com/docs/manage-your-site/site-structure/variants)、[站点分区及套餐限制](https://gitbook.com/docs/manage-your-site/site-structure/site-sections)。免费结构保留手工维护的中英文内容，不依赖付费 AI 自动翻译。

```text
新流云文档站
├── 简体中文 / English（同一站点的两个语言变体）
└── 各语言侧栏
    ├── 欢迎
    ├── 产品文档
    │   ├── 产品认知
    │   ├── 新手入门（含账户与费用管理指南）
    │   ├── 操作与任务指南（含 AI网关用户指南、智能路由）
    │   ├── 开发与 API 参考
    │   └── 参考与支持
    ├── API中心
    │   ├── AI网关模型API
    │   └── 管理端API
    └── 问题集合
```

侧栏的 API中心是普通 Markdown 页面目录，不是 GitBook Site section。两类 API 与用户指南共享同一内容变体，因此在 API 页面也可以切换语言。

## Git Sync 入口

现有站点的 Project directory 保持 `chinesedoc`，分支使用 `feature/zheng`。`englishdoc/gitbook-docs.yaml` 保留为英文默认入口，两份配置均包含相同的中英文变体，仅默认语言不同；通常只需使用现有的一个站点。

`content.directory` 分别为 `/chinesedoc` 和 `/englishdoc`，以 `/` 开头表示从仓库根目录解析，不能改为 `../englishdoc`。

| 内容 | 中文目录 | 英文目录 |
| --- | --- | --- |
| 完整文档变体 | `chinesedoc` | `englishdoc` |
| 模型 API | `chinesedoc/api-reference/zh` | `englishdoc/api-reference/zh` |
| 管理 API | `chinesedoc/api-reference/management-api` | `englishdoc/api-reference/management-api` |

英文管理 API 已整理到与中文相同的相对路径。`englishdoc/management-api` 为保留的历史目录，不是当前发布或维护入口。`englishdoc/docs/global/en` 为模型范围不同的全球版，也不是中文模型 API 的语言切换目标。

## 内容与导航维护

公开与内部资料的维护边界见[产品文档维护规范](DOCUMENTATION-GUIDE.md)。

正文和导航仍沿用 Git Sync。已发布中英文页面需保持相同相对路径、侧栏顺序及层级；标题与正文按语言维护。接口地址、模型范围、参数、限制和示例应对应，不将国内与全球版混作译文。

`scripts/sync_site.py` 统一生成两个站点配置，并将各语言模型 API 和管理 API 的 `SUMMARY.md` 接入主侧栏：

1. 普通章节在各语言根目录 `SUMMARY.md` 中维护。
2. API 导航在各语言 `api-reference/zh/SUMMARY.md` 和 `api-reference/management-api/SUMMARY.md` 中维护。
3. 根目录 `SUMMARY.md` 中 API中心的子树由脚本生成，不手工修改；其后的问题集合等同级章节仍手工维护。
4. 修改后执行生成与检查：

```sh
pip install -r scripts/requirements.txt
python3 scripts/sync_site.py
python3 scripts/sync_site.py --check
```

检查覆盖免费站点结构、中英文路径和层级一致性、主侧栏包含的所有页面、生成结果一致性。CI 另使用最新官方 schema 检查配置字段。配置通过 schema 不代表后台账号已切换到免费套餐，也不代表完成线上发布验收。

## 从多分区站点迁移

本次将文档中心、模型 API 和管理 API 的独立 Site sections 合并为一套中英文侧栏；移除 API中心的 Site section group。旧页面正文保留，但先前独立分区的发布 URL 可能变化，应以新站点的实际链接为准。

GitBook 后台已有的套餐、自定义域名、自定义样式、AI 功能和访问设置不由仓库配置控制。发布前应核对：

1. Git Sync 已拉取本分支最新提交，Project directory 为 `chinesedoc`。
2. Site structure 中只有中文和英文内容变体，没有遗留的额外分区或分区组。若同步后仍保留旧分区，先核对其内容是否已进入新侧栏，再移除旧结构。
3. 在站点套餐和组织账单设置中确认选择 Free，而不是付费套餐或试用。仓库调整不会自动取消已有订阅或账单。
4. 使用 GitBook 默认域名和公开访问方式；关闭不包含在 Free 套餐内的自定义域名、品牌定制、AI 或访问控制选项。若有额外编辑成员，按当前免费套餐的成员限制核对组织配置。
5. 不再配置依赖独立分区的顶部 API中心菜单，API 文档从侧栏访问。

如果 Publish 仍显示升级提示，按弹窗列出的具体功能检查后台设置，不要以配置 schema 检查通过推定站点一定无需升级。

## 发布后验收

1. 确认发布使用最新提交，且没有 Git Sync 冲突。
2. 检查侧栏的用户指南与 API中心均可访问，两类 API 没有遗漏。
3. 从 Cursor、实名认证、模型 API 和管理 API 接入指南等深层页面切换语言，确认进入对应译文。核对后台旧自定义 slug 或 alternate 链接是否覆盖当前路径。
4. 检查默认语言、原生语言菜单及桌面和手机侧栏导航。
5. 更新指向旧独立分区 URL 的外部链接。不要假定免费套餐提供付费的站点重定向功能。

没有 GitBook 后台及发布站点访问权限时，本地只能验证配置、内容与链接，不能代替后台套餐核对或线上验收。
