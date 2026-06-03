# WDP API 文档采集方法与建议

## 1. 目标站点分析

目标站点 `wdpapidoc.51aes.com` 是一个 **Vue SPA（单页应用）**（Naive UI + Pinia），所有路由返回相同的 HTML 壳，内容由 JavaScript 客户端渲染。

- 直接 HTTP 请求（curl/wget）只能拿到空壳 HTML
- 文档数据通过后端 REST API 加载
- `/api/info` 无需认证；`/api/category` 需要 SPA 内部认证（401）
- SPA 使用 Pinia store `status` 管理 SDK 切换状态（sdkId/sdkType/version/versionkey）

## 2. 可用的 API 端点

| 端点 | 认证 | 说明 |
|------|------|------|
| `/api/backend/web/type/list` | 无需 | 获取所有模块及版本列表（9 个 SDK） |
| `/api/backend/web/api/info?id={id}` | 无需 | 获取单篇文档内容（标题、itemList、代码等） |
| `/api/backend/web/api/category?typeId=&versionId=` | 需认证 | 获取分类树，外部调用返回 401 |

## 3. 模块与版本信息

| SDK 名称 | sdkId | 版本 | versionId |
|----------|-------|------|-----------|
| WDP API | 1 | 2.3.1 | 134 |
| GIS API | 2 | 2.1.0 | 127 |
| CIM API | 4 | 2.0.0 | 105 |
| BIM API | 5 | 2.2.2 | 135 |
| TIM API | 6 | 2.5.1 | 130 |
| WIM API | 8 | 2.0.4 | 100 |
| AESRT API | 9 | 2.1.0 | 103 |

> 注意：sdkId=3 和 sdkId=7 为其他产品（非 API 文档模块）。文档 ID 在不同模块间存在交叉（如"通用事件监听"出现在多个模块中），不同版本的同一文档也有不同 ID。

## 4. 成熟的采集流程

已验证可用的完整流程，对应仓库中的 `collect.py` 脚本：

### 步骤一：提取侧栏分类树（Playwright 浏览器）

**原理**：category 接口需认证无法直接调用，但 SPA 渲染的侧栏 DOM 包含完整分类结构。

**方法**：
1. Playwright 打开站点页面
2. 通过 Pinia store 的 `changesdkId()`/`changeVersion()` 等方法切换 SDK
3. 从 DOM 中提取 `.n-nav-list.navtree` 分类节点和子项
4. 逐个点击子项，拦截 XHR `/api/info?id=XXX` 请求获取文档 ID

**关键 DOM 结构**：
- 分类标题：`.n-nav-list.navtree`
- 子项列表：`.n-nav-list.navtree` 的 `nextElementSibling`（`.sub-list`）
- 文档子项：`.sub-list .n-nav-list`

**注意事项**：
- 侧栏是手风琴模式（展开一个分类会折叠其他），需逐个点击
- 部分分类无子项（如"通用事件监听"），分类本身即为文档入口
- XHR 拦截器需在页面加载前注入（`XMLHttpRequest.prototype.open/send`）
- Performance API 方式不可靠（时序问题），XHR 拦截更稳定

### 步骤二：批量下载文档内容（HTTP 并发）

**原理**：`/api/info?id=XXX` 端点无需认证，可并发批量下载。

```python
# 核心代码
opener = urllib.request.build_opener(
    urllib.request.ProxyHandler({'https': 'http://127.0.0.1:10808'})
)
resp = opener.open(f"{API_BASE}/web/api/info?id={doc_id}", timeout=15)
data = json.loads(resp.read())
# data['data']['title'] = 文档标题
# data['data']['itemList'] = 文档内容数组，每项有 contentType 和 content
```

**contentType 映射**：
| contentType | 类型 | Markdown 输出 |
|-------------|------|---------------|
| 1 | 文本/标题 | `## 标题` 或正文 |
| 2 | 表格 | Markdown 表格 |
| 3 | 图片 | `![](url)` |
| 4 | 提示/警告 | `> ⚠️ 内容` |
| 5 | 代码 | 代码块（JSON 结构 `{"code":"...","line":[]}`） |

### 步骤三：生成 Markdown 文件

- 目录结构：`{模块名}/{NN}-{分类名}/{文档名}.md`
- 文档名来自 `title` 字段，分类名来自侧栏 DOM
- 每个 `.md` 文件以 `# {title}` 开头，按 itemList 顺序输出内容

### 步骤四：生成 README

- 每个模块目录下生成 `README.md`（来源、版本、文档目录、统计）
- 根目录 `README.md` 更新模块总览表和统计数据

## 5. 一键采集脚本

仓库内置 `collect.py`，支持：

```bash
# 全量采集（所有模块）
uv run python collect.py

# 增量更新（只下载新增/变更文档，使用缓存）
uv run python collect.py --incremental

# 只更新指定模块
uv run python collect.py --module GISAPI

# 试运行（不写文件，只输出计划）
uv run python collect.py --dry-run

# 跳过浏览器提取，使用上次缓存的侧栏数据
uv run python collect.py --no-browser

# 额外扫描 ID 范围（用于发现新增文档）
uv run python collect.py --scan-range 2000-2100
```

**前置条件**：
```bash
uv sync                                    # 安装依赖
uv run playwright install chromium         # 安装浏览器
```

**环境变量**：
- `WDP_PROXY`：代理地址，默认 `http://127.0.0.1:10808`

**缓存机制**：
- `.collection_cache.json`（已加入 .gitignore）：存储上次采集的原始 API 数据和侧栏结构
- 增量模式下只下载缓存中不存在的文档 ID
- `--no-browser` 模式下直接使用缓存的侧栏数据，无需启动浏览器

## 6. 版本更新时的操作流程

当 51WDP 发布新版本 API 文档时：

1. **检查版本变化**：访问 `/api/backend/web/type/list` 获取最新 sdkId/versionId
2. **更新 `collect.py` 中的 `MODULES` 配置**：修改对应模块的 version_id 和 version
3. **运行采集**：`uv run python collect.py --module {模块名}`
4. **处理 ID 捕获失败**：如部分文档 ID 未能从侧栏捕获，用 `--scan-range` 扩大扫描
5. **验证**：`--dry-run` 确认计划，然后正式运行
6. **提交**：`git add && git commit`

## 7. 已知限制与注意事项

- **侧栏提取不稳定**：SPA 的手风琴行为和 XHR 时序可能导致部分文档 ID 未被捕获。如遇此情况，用 `--scan-range` 补充或手动在浏览器中点击缺失项获取 ID
- **文档 ID 交叉**：同一文档标题在不同模块/版本下有不同 ID，collect.py 按侧栏映射处理
- **英文版本**：站点同时有英文版文档（ID 通常在中文版之后），当前只采集中文版
- **代理依赖**：国内环境需配置代理才能访问 wdpapidoc.51aes.com
- **版本对应**：`/api/info` 返回的文档内容是固定 ID 对应的，不同版本会生成新 ID 的文档。版本升级时需要重新从侧栏提取 ID 映射
