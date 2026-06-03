# WDPAPI Docs NA

51WDP (51AES) 全系列 API 文档本地快照，方便离线阅读、搜索和 Agent 辅助分析。

## 文档入口

| 模块 | 版本 | 文档数 | 链接 |
|------|------|--------|------|
| WDP API | v2.3.0 | 67 | [WDPAPI/README.md](WDPAPI/README.md) |
| GIS API | v2.1.0 | 24 | [GISAPI/README.md](GISAPI/README.md) |
| CIM API | v2.0.0 | 24 | [CIMAPI/README.md](CIMAPI/README.md) |
| BIM API | v2.2.2 | 42 | [BIMAPI/README.md](BIMAPI/README.md) |
| TIM API | v2.5.1 | 18 | [TIMAPI/README.md](TIMAPI/README.md) |
| WIM API | v2.0.4 | 36 | [WIMAPI/README.md](WIMAPI/README.md) |
| AESRT API | v2.1.0 | 14 | [AESRTAPI/README.md](AESRTAPI/README.md) |

**总计 7 个 SDK，225 篇接口文档。**

## 需求评估能力

本仓库不仅保存接口文档，也包含一个最小可用的“基于接口文档的需求实现评估”工作流：

- 使用 Graphify 将 API 文档构建为本地知识图谱。
- 使用 `.github/agents/`、`.github/skills/`、`.github/prompts/` 中的 Copilot 自定义文件，把用户需求拆解为能力单元。
- 通过 `.github/skills/api-requirement-assessment/scripts/query_graph.py` 查询 `graphify-out/graph.json`，再回读本地 Markdown 文档确认 API 证据。
- 输出 `✅ 标准 API 可实现`、`⚠️ 标准 API + 前端/平台/数据编排辅助`、`❌ 需要定制开发` 三类评估结论。
- 将评估报告保存到 `reports/需求评估/`。

完整设计、Graphify 安装使用、Agent/Skill 分工和最小闭环说明见：[docs/基于接口文档的需求评估最简实现.md](docs/基于接口文档的需求评估最简实现.md)。

## 模块说明

- **WDP API** — 三维云渲染核心 API：场景初始化、相机控制、实体/覆盖物、图层模型、材质、点聚合、功能组件
- **GIS API** — 地理信息系统 API：矢量/影像/三维切片图层、GIS 事件监听、图层通用行为
- **CIM API** — 城市信息模型 API：空间分析（开敞度/限高/通视/天际线/日照/填挖方）、互联网地图服务（高德/POI/导航）
- **BIM API** — 建筑信息模型 API：模型加载/操作、构件树/搜索/高亮、空间操作
- **TIM API** — 交通信息模型 API：交通流、镜头跟车/漫游、车道热力图/信号灯/雷达/摄像头覆盖物、OpenDrive 路网生成
- **WIM API** — 仿真信息模型 API：色卡/材质、淹没/流场 SHP 算法、有限元仿真渲染、点云渲染、动态水体
- **AESRT API** — 高级实时渲染 API（免费+高级版）：矢量数据（SHP/GEOJSON）、OGC 服务（WMS/WMTS/WFS/WCS）、GeoTiff、3D Tiles

## 仓库结构

```text
WDPAPI/          # WDP API 文档 (v2.3.0, 67 篇)
GISAPI/          # GIS API 文档 (v2.1.0, 24 篇)
CIMAPI/          # CIM API 文档 (v2.0.0, 24 篇)
BIMAPI/          # BIM API 文档 (v2.2.2, 42 篇)
TIMAPI/          # TIM API 文档 (v2.5.1, 18 篇)
WIMAPI/          # WIM API 文档 (v2.0.4, 36 篇)
AESRTAPI/        # AESRT API 文档 (v2.1.0, 14 篇)
.github/         # Copilot Agent / Skill / Prompt 定制
docs/            # 仓库使用与需求评估设计文档
reports/         # 需求评估输出目录（默认本地忽略）
graphify-out/    # Graphify 图谱输出目录（默认本地忽略）
COLLECTION-METHOD.md  # 采集方法与建议文档
pyproject.toml   # Python 项目元数据
uv.lock          # Python 工具依赖锁文件
```

## 采集信息

- 数据来源: `https://wdpapidoc.51aes.com`
- 采集时间: 2026-05-25 (WDP API), 2026-06-03 (其余 6 个模块)
- 采集方法: 详见 [COLLECTION-METHOD.md](COLLECTION-METHOD.md)
- 所有文档通过公开 API `/api/backend/web/api/info?id=<ID>` 获取，无需认证
