---
name: api-requirement-assessment
description: "Use when: 需求实现评估、客户需求可行性分析、API 能力匹配、WDP/GIS/CIM/BIM/TIM/WIM/AESRT 文档检索、graphify 图谱查询、生成 reports/需求评估 Markdown 报告。"
argument-hint: "客户需求描述或需求文档路径"
user-invocable: true
---

# API Requirement Assessment

Use this skill to evaluate whether a customer requirement can be implemented with the API documentation in this repository.

The workflow combines:

- Existing methodology in `WDP-需求评估报告/`.
- Full API documentation folders: `WDPAPI/`, `GISAPI/`, `CIMAPI/`, `BIMAPI/`, `TIMAPI/`, `WIMAPI/`, `AESRTAPI/`.
- The persistent graphify graph at `graphify-out/graph.json`.
- A saved Markdown report under `reports/需求评估/`.

## When to Use

- 用户输入一个产品/客户需求，需要判断能否用标准 API 实现。
- 需要把需求拆成能力单元，并映射到具体 API 文档。
- 需要输出实现路线、示例代码、风险、缺口和定制建议。
- 需要复用 graphify 图谱查找跨模块 API 关系。

## Required Procedure

1. Read [workflow](./references/workflow.md).
2. Query graphify using [query_graph.py](./scripts/query_graph.py) with the user requirement as the query.
3. Read relevant local API Markdown documents returned by graphify and search.
4. Use [output-template](./references/output-template.md) for the report structure.
5. Save the final report to `reports/需求评估/YYYYMMDD-HHMM-需求名.md`.
6. Reply with a short summary and the report link.

## Feasibility Labels

- `✅ 标准 API 可实现`: all required units map to existing APIs and can be composed without custom engine work.
- `⚠️ 标准 API + 辅助逻辑`: most units map to APIs, but require front-end orchestration, timing, data conversion, DaaS/platform setup, or performance validation.
- `❌ 需要定制开发`: core capability is absent from APIs, or requires engine/rendering/plugin-level changes.

## Graphify Policy

- Prefer existing `graphify-out/graph.json`.
- Do not run `/graphify . --update` automatically.
- If the graph is missing, fall back to local text search and mention that graph evidence was unavailable.
- If docs changed significantly, recommend running `/graphify . --update` after the current assessment.

## Evidence Rules

- Cite local Markdown files used as evidence.
- Cite graphify nodes/edges when they influenced API selection or cross-module connections.
- Distinguish confirmed API support from inferred composition.
- Do not claim an API exists unless it appears in local docs or graph output.
