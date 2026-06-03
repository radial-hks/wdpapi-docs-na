import argparse
import json
import re
from pathlib import Path


def tokenize(text):
    lowered = text.lower()
    tokens = re.findall(r"[A-Za-z0-9_.]+", lowered)
    domain_keywords = [
        "车辆", "路径", "移动", "相机", "跟随", "聚焦", "漫游", "路线", "轨迹",
        "标注", "poi", "区域", "围栏", "热力", "图层", "模型", "构件", "高亮",
        "显隐", "搜索", "导航", "视频", "监控", "点云", "水体", "仿真", "矢量",
        "影像", "切片", "事件", "点击", "滑过", "坐标", "时间", "天气", "材质",
        "shp", "geojson", "opendrive", "wms", "wmts", "wfs", "wcs", "bim", "gis",
        "cim", "tim", "wim", "aesrt", "wdp",
    ]
    for keyword in domain_keywords:
        if keyword.lower() in lowered:
            tokens.append(keyword.lower())

    chinese_segments = re.findall(r"[\u4e00-\u9fff]{2,}", text)
    for segment in chinese_segments:
        for size in (2, 3, 4):
            for start in range(0, max(len(segment) - size + 1, 0)):
                tokens.append(segment[start:start + size].lower())

    stopwords = {"the", "and", "with", "into", "from", "this", "that", "需要", "实现", "用户", "输入", "并且", "以及", "一个"}
    seen = set()
    result = []
    for token in tokens:
        if token in stopwords or len(token) <= 1 or token in seen:
            continue
        seen.add(token)
        result.append(token)
    return result


def load_graph(path):
    data = json.loads(path.read_text(encoding="utf-8"))
    nodes = data.get("nodes", [])
    links = data.get("links", data.get("edges", []))
    node_map = {}
    for node in nodes:
        node_id = str(node.get("id", node.get("key", "")))
        if node_id:
            node_map[node_id] = node
    return node_map, links


def score_node(node, terms):
    label = str(node.get("label", "")).lower()
    source = str(node.get("source_file", "")).lower()
    node_id = str(node.get("id", "")).lower()
    haystack = " ".join([label, source, node_id])
    score = 0
    for term in terms:
        if term in label:
            score += 4
        if term in source:
            score += 2
        if term in node_id:
            score += 1
        if term in haystack:
            score += 1
    return score


def edge_endpoints(edge):
    source = edge.get("source")
    target = edge.get("target")
    if isinstance(source, dict):
        source = source.get("id")
    if isinstance(target, dict):
        target = target.get("id")
    return str(source), str(target)


def main():
    parser = argparse.ArgumentParser(description="Query graphify graph for API requirement assessment.")
    parser.add_argument("query", help="Requirement text or search terms")
    parser.add_argument("--graph", default="graphify-out/graph.json", help="Path to graphify graph.json")
    parser.add_argument("--limit", type=int, default=12, help="Number of matching nodes to return")
    parser.add_argument("--edges", type=int, default=24, help="Number of nearby edges to return")
    args = parser.parse_args()

    graph_path = Path(args.graph)
    if not graph_path.exists():
        raise SystemExit(f"ERROR: graph not found: {graph_path}")

    terms = tokenize(args.query)
    if not terms:
        raise SystemExit("ERROR: no searchable terms found in query")

    node_map, links = load_graph(graph_path)
    scored_nodes = []
    for node_id, node in node_map.items():
        score = score_node(node, terms)
        if score > 0:
            scored_nodes.append((score, node_id, node))
    scored_nodes.sort(key=lambda item: item[0], reverse=True)
    selected = scored_nodes[: args.limit]
    selected_ids = {node_id for _, node_id, _ in selected}

    nearby_edges = []
    for edge in links:
        source, target = edge_endpoints(edge)
        if source in selected_ids or target in selected_ids:
            nearby_edges.append({
                "source": source,
                "source_label": node_map.get(source, {}).get("label", source),
                "target": target,
                "target_label": node_map.get(target, {}).get("label", target),
                "relation": edge.get("relation", ""),
                "confidence": edge.get("confidence", ""),
                "confidence_score": edge.get("confidence_score", None),
                "source_file": edge.get("source_file", ""),
            })
            if len(nearby_edges) >= args.edges:
                break

    result = {
        "query": args.query,
        "terms": terms,
        "nodes": [
            {
                "score": score,
                "id": node_id,
                "label": node.get("label", node_id),
                "file_type": node.get("file_type", ""),
                "source_file": node.get("source_file", ""),
                "source_location": node.get("source_location", None),
            }
            for score, node_id, node in selected
        ],
        "edges": nearby_edges,
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
