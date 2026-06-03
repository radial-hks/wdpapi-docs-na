# Requirement Assessment Workflow

## 1. Intake

Normalize the requirement into:

- Business goal: what user outcome is expected.
- Scene context: 3D scene, GIS, BIM, CIM, traffic, simulation, rendering, or mixed domain.
- Inputs: coordinates, model IDs, layer IDs, time series, media URLs, SHP/GeoJSON, OpenDrive, BIM metadata, sensor data.
- Runtime behavior: animation, events, follow camera, interaction, filtering, real-time updates.
- Output expectations: visual result, report, code skeleton, integration notes.

Ask only when a missing detail changes feasibility, such as data format, performance scale, real-time requirement, or whether engine customization is allowed.

## 2. Graphify Lookup

Use the helper script first:

```powershell
python .github/skills/api-requirement-assessment/scripts/query_graph.py "客户需求文本"
```

If a venv is active, use its Python. If graphify exists but Python cannot import dependencies, inspect `graphify-out/.graphify_python` and use that interpreter.

Read the returned nodes, edges, and source files. Treat graphify edges as navigation hints, not final proof.

## 3. Document Evidence

Read local Markdown documents for the APIs suggested by graphify or text search.

Prioritize:

1. Exact API method documentation.
2. Module README files.
3. Existing methodology in `WDP-需求评估报告/`.
4. Graphify report only for high-level navigation.

## 4. Decompose Requirement

Break the requirement into minimal units. Examples:

- Add marker or POI.
- Draw route/path/area.
- Load GIS/BIM/CIM model or layer.
- Move entity over time.
- Track or focus camera.
- Register click/hover/event callbacks.
- Render heatmap, video, dashboard, or simulation result.
- Convert coordinates or align height to surface/ground/altitude.
- Apply visibility, highlighting, material, filtering, or batch operations.

## 5. API Mapping

For each unit, record:

- Candidate API and module.
- Required parameters and input format.
- Coverage label.
- Evidence file.
- Known limitations.

## 6. Composition Validation

Validate whether APIs can be sequenced together:

- Object creation and returned object references.
- Event callbacks and async timing.
- Coordinate systems and height references.
- Animation timing and synchronization.
- Data flow between API calls.
- Cleanup/update/delete lifecycle.

## 7. Decision

Use the strictest unit label as the overall label unless a workaround fully covers the gap.

- All units ✅ -> overall ✅.
- Any unit ⚠️ and no ❌ -> overall ⚠️.
- Any core unit ❌ -> overall ❌.

## 8. Report Persistence

Create a Markdown file under `reports/需求评估/`.

Filename format:

```text
YYYYMMDD-HHMM-short-title.md
```

Use short lowercase ASCII or pinyin for the file slug when possible; Chinese title in the report body is fine.
