# GitBook 双语同步与发布

## 同步入口

现有站点的 Project directory 保持 `chinesedoc`，分支使用 `feature/zheng`。
英文站点如独立发布，Project directory 使用 `englishdoc`，分支相同。
两个配置都包含中文和英文版本；目录以 `/` 开头，按官方 schema 从仓库根目录解析，不能改成 `../englishdoc`。

两套配置由 `scripts/sync_site.py` 统一生成，区别仅为默认语言：

- 文档中心：中文 `chinesedoc`，英文 `englishdoc`。
- API中心 → AI网关模型API：中文 `chinesedoc/api-reference/zh`，英文 `englishdoc/docs/global/en`。
- API中心 → 管理端API：中文 `chinesedoc/api-reference/management-api`，英文 `englishdoc/management-api`。

API中心作为最后一个 section-group，包含两个 section；不再作为文档中心侧栏的一节。
每个 section 均有中英文 space，语言由 `content.language` 标识，切换和菜单由 GitBook 原生组件渲染。

## 托管界面必须核对的设置

GitBook 的 `gitbook-docs.yaml` 官方 schema 只接受站点标题、结构、内容目录等字段，不接受自定义 CSS、header 配置或 hover 行为。
因此本仓库不能保证语言选择器恰好出现在“欢迎”上方，也不能设置菜单与右边缘的像素距离、强制悬停展开，或保证 section-group 与搜索框同行。
不要通过向配置添加不支持的字段声称实现这些效果。

在 GitBook 站点 Customization → Layout 检查 Header 搜索样式（Prominent），以及原生导航、语言选择器的实际位置。
如需要通过 Header links 显示 API中心，可在后台添加包含两个 API section 链接的菜单；链接使用实际发布后的地址。
后台设置不在 Git Sync 范围内；两个独立站点需要分别设置。
精确布局需要 GitBook 支持对应选项，或使用可定制的前端。

## 内容与导航维护

正文始终直接读取原有语言文件夹，没有额外内容副本；GitBook 和仓库之间仍沿用 Git Sync。
修改导航结构时编辑生成脚本，然后运行：

```sh
pip install -r scripts/requirements.txt
python scripts/sync_site.py
python scripts/sync_site.py --check
```

中文和英文现有正文并非完整互译，国内与全球 API 的模型范围也不同，不能用文件覆盖来“同步”。
中文新增了部分工具、语义缓存、实名认证及协议文档，英文尚无对应译文；本次保留已有内容，不伪造英文翻译。
新增或修改内容时，需要同步维护对应译文与各自 SUMMARY；内容变化不会自动机器翻译。
CI 检查两套配置是否由同一规则生成、所有已发布导航链接是否有效，并使用官方 schema 验证配置。
这些检查不代表译文语义一致，也不代表线上布局已经验收。

## 发布后验收

1. 在 GitBook 确认已拉取本次提交，且没有同步冲突。
2. 从中文版文档中心切到 English，再切回中文，检查文档语言和欢迎页。
3. 分别在模型 API、管理 API 中切换语言，检查目录和正文。
4. 检查 API中心的两个入口均可访问，文档中心侧栏没有重复 API 节。
5. 桌面检查菜单悬停/点击和右侧间距，手机检查触摸展开；核对语言选择器位置。

没有站点访问地址或后台访问权限时，本地只能验证配置和链接，不能宣称完成线上视觉验收。
