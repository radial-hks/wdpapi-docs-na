#!/usr/bin/env python3
"""
WDP API 文档采集脚本 — 一键更新所有模块文档

用法:
  uv run python collect.py                    # 全量采集
  uv run python collect.py --incremental      # 增量更新（只下载新增/变更的）
  uv run python collect.py --module GISAPI    # 只更新指定模块
  uv run python collect.py --dry-run          # 试运行，只输出计划不写文件

前置条件:
  - uv sync （安装 playwright 等依赖）
  - uv run playwright install chromium
  - 网络代理 http://127.0.0.1:10808 可用（或修改 PROXY 变量）
"""

import argparse
import hashlib
import json
import os
import re
import sys
import time
import urllib.request
import concurrent.futures
from pathlib import Path

# ── 配置 ──────────────────────────────────────────────────────────────────────

BASE_DIR = Path(__file__).parent
API_BASE = "https://wdpapidoc.51aes.com/api/backend/web"
PROXY = os.environ.get("WDP_PROXY", "http://127.0.0.1:10808")
DATA_FILE = BASE_DIR / ".collection_cache.json"  # 缓存上次采集的原始数据
MAX_WORKERS = 20

# 模块定义：名称 → (sdkId, versionId, 版本号, URL路径)
# 版本号和 versionId 来自 /api/backend/web/type/list
# 文档 ID 映射来自浏览器侧栏提取（见 COLLECTION-METHOD.md 方法四）
MODULES = {
    "GISAPI": {
        "full_name": "GIS API",
        "sdk_id": 2,
        "version_id": 127,
        "version": "2.1.0",
        "url_path": "gisapi",
    },
    "CIMAPI": {
        "full_name": "CIM API",
        "sdk_id": 4,
        "version_id": 105,
        "version": "2.0.0",
        "url_path": "cimapi",
    },
    "BIMAPI": {
        "full_name": "BIM API",
        "sdk_id": 5,
        "version_id": 135,
        "version": "2.2.2",
        "url_path": "bimapi",
    },
    "TIMAPI": {
        "full_name": "TIM API",
        "sdk_id": 6,
        "version_id": 130,
        "version": "2.5.1",
        "url_path": "timapi",
    },
    "WIMAPI": {
        "full_name": "WIM API",
        "sdk_id": 8,
        "version_id": 100,
        "version": "2.0.4",
        "url_path": "wimapi",
    },
    "AESRTAPI": {
        "full_name": "AESRT API",
        "sdk_id": 9,
        "version_id": 103,
        "version": "2.1.0",
        "url_path": "aesrtapi",
    },
}

# ── 步骤一：获取分类树 ─────────────────────────────────────────────────────────
# category 接口需要 SPA 内部认证，外部直接调用返回 401。
# 解决方案：用 Playwright 打开页面，通过 Pinia store 切换 SDK，
# 从渲染的侧栏 DOM 中提取分类→文档标题结构，
# 再逐个点击菜单项，从 XHR /api/info 请求中捕获文档 ID。

def extract_sidebar_via_browser(modules_to_collect):
    """用 Playwright 从浏览器侧栏提取分类树和文档 ID 映射"""
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("错误: 需要安装 playwright。运行: uv add playwright && uv run playwright install chromium")
        sys.exit(1)

    results = {}

    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=True,
            proxy={"server": PROXY},
        )
        context = browser.new_context()
        page = context.new_page()

        # 设置 XHR 拦截器，捕获 /api/info 调用中的文档 ID
        page.evaluate("""() => {
            window._infoCaptures = [];
            const origOpen = XMLHttpRequest.prototype.open;
            const origSend = XMLHttpRequest.prototype.send;
            XMLHttpRequest.prototype.open = function(method, url, ...rest) {
                this._capUrl = url;
                return origOpen.call(this, method, url, ...rest);
            };
            XMLHttpRequest.prototype.send = function(...args) {
                if (this._capUrl && this._capUrl.includes('/api/info')) {
                    this.addEventListener('load', function() {
                        window._infoCaptures.push({url: this._capUrl, status: this.status});
                    });
                }
                return origSend.call(this, ...args);
            };
        }""")

        for mod_name, mod_info in modules_to_collect.items():
            print(f"\n→ 提取 {mod_name} ({mod_info['full_name']}) 侧栏...")

            # 打开页面
            page.goto(
                f"https://wdpapidoc.51aes.com/apifunc/{mod_info['url_path']}",
                wait_until="domcontentloaded",
                timeout=60000,
            )
            time.sleep(3)

            # 通过 Pinia store 切换到目标 SDK
            switched = page.evaluate(
                """([sdkId, sdkType, version, versionId]) => {
                    const app = document.getElementById('app');
                    if (!app || !app.__vue_app__) return false;
                    const pinia = app.__vue_app__.config.globalProperties.$pinia;
                    const store = pinia._s.get('status');
                    if (!store) return false;
                    store.changesdkId(sdkId);
                    store.changesdkType(sdkType);
                    store.changeVersion(version);
                    store.changeVersionkey(versionId);
                    store.changeVers([{value: versionId, label: version, versionkey: versionId, key: {value: versionId, label: version, versionkey: versionId}}]);
                    return true;
                }""",
                [mod_info["sdk_id"], mod_info["full_name"], mod_info["version"], mod_info["version_id"]],
            )
            if not switched:
                print(f"  ⚠ Pinia store 切换失败，跳过 {mod_name}")
                continue

            time.sleep(3)

            # 提取侧栏分类结构
            sidebar_data = page.evaluate("""() => {
                const cats = document.querySelectorAll('.n-nav-list.navtree');
                const result = [];
                for (const cat of cats) {
                    cat.click();
                    // 等待子项展开
                    const sub = cat.nextElementSibling;
                    let items = [];
                    if (sub && sub.classList.contains('sub-list')) {
                        items = Array.from(sub.querySelectorAll('.n-nav-list')).map(i => i.textContent.trim());
                    }
                    result.push({
                        category: cat.textContent.trim(),
                        items: items,
                    });
                }
                return result;
            }""")

            # 逐个点击子项，捕获文档 ID
            # 先收集所有待点击的子项
            all_click_items = []
            for cat_data in sidebar_data:
                if not cat_data["items"]:
                    # 无子项的分类，它本身就是文档（如"通用事件监听"）
                    all_click_items.append({
                        "category": cat_data["category"],
                        "item_title": cat_data["category"],
                        "is_category_item": True,
                    })
                for item_title in cat_data["items"]:
                    all_click_items.append({
                        "category": cat_data["category"],
                        "item_title": item_title,
                        "is_category_item": False,
                    })

            doc_id_map = {}  # title → id

            for click_info in all_click_items:
                page.evaluate("window._infoCaptures = []")

                item_title_escaped = click_info["item_title"].replace("'", "\\'")
                category_escaped = click_info["category"].replace("'", "\\'")

                if click_info["is_category_item"]:
                    # 点击分类本身（它同时是文档入口）
                    clicked = page.evaluate(
                        """(title) => {
                            const cats = document.querySelectorAll('.n-nav-list.navtree');
                            const target = Array.from(cats).find(c => c.textContent.trim() === title);
                            if (target) { target.click(); return true; }
                            return false;
                        }""",
                        click_info["item_title"],
                    )
                else:
                    # 先展开父分类，再点击子项
                    page.evaluate(
                        """(catName) => {
                            const cats = document.querySelectorAll('.n-nav-list.navtree');
                            const parentCat = Array.from(cats).find(c => c.textContent.trim() === catName);
                            if (parentCat) parentCat.click();
                        }""",
                        click_info["category"],
                    )
                    time.sleep(0.3)
                    clicked = page.evaluate(
                        """([catName, itemTitle]) => {
                            const cats = document.querySelectorAll('.n-nav-list.navtree');
                            const parentCat = Array.from(cats).find(c => c.textContent.trim() === catName);
                            if (!parentCat) return false;
                            const sub = parentCat.nextElementSibling;
                            if (!sub || !sub.classList.contains('sub-list')) return false;
                            const target = Array.from(sub.querySelectorAll('.n-nav-list')).find(i => i.textContent.trim() === itemTitle);
                            if (target) { target.click(); return true; }
                            return false;
                        }""",
                        [click_info["category"], click_info["item_title"]],
                    )

                if not clicked:
                    continue

                time.sleep(0.5)

                # 从拦截器获取文档 ID
                captured = page.evaluate("JSON.stringify(window._infoCaptures)")
                try:
                    captures = json.loads(captured) if captured else []
                    for cap in captures:
                        if "/api/info?id=" in cap.get("url", ""):
                            from urllib.parse import urlparse, parse_qs
                            qs = parse_qs(urlparse(cap["url"]).query)
                            if "id" in qs:
                                doc_id_map[click_info["item_title"]] = int(qs["id"][0])
                                break
                except (json.JSONDecodeError, KeyError):
                    pass

            # 组装结果：category → [{title, id}]
            resolved_sidebar = []
            for cat_data in sidebar_data:
                resolved_items = []
                if not cat_data["items"]:
                    # 无子项的分类
                    if cat_data["category"] in doc_id_map:
                        resolved_items.append({
                            "title": cat_data["category"],
                            "id": doc_id_map[cat_data["category"]],
                        })
                for item_title in cat_data["items"]:
                    resolved_items.append({
                        "title": item_title,
                        "id": doc_id_map.get(item_title),
                    })
                resolved_sidebar.append({
                    "category": cat_data["category"],
                    "items": resolved_items,
                })

            resolved_count = sum(1 for cat in resolved_sidebar for it in cat["items"] if it["id"] is not None)
            total_count = sum(len(cat["items"]) for cat in resolved_sidebar)
            print(f"  侧栏提取完成: {resolved_count}/{total_count} 文档 ID 已捕获")

            results[mod_name] = {
                **mod_info,
                "sidebar": resolved_sidebar,
            }

        browser.close()

    return results


# ── 步骤二：批量下载文档内容 ────────────────────────────────────────────────────

def build_opener():
    proxy = urllib.request.ProxyHandler({
        "https": PROXY,
        "http": PROXY,
    })
    return urllib.request.build_opener(proxy)


def fetch_doc(opener, doc_id):
    """获取单篇文档内容"""
    try:
        url = f"{API_BASE}/web/api/info?id={doc_id}"
        resp = opener.open(url, timeout=15)
        data = json.loads(resp.read())
        if data.get("code") == 200:
            return {"id": doc_id, "title": data["data"]["title"], "data": data["data"]}
    except Exception:
        pass
    return None


def fetch_all_docs(doc_ids, cache=None):
    """批量下载文档，支持缓存"""
    opener = build_opener()
    results = {}
    to_fetch = []

    # 检查缓存
    if cache:
        for did in doc_ids:
            if str(did) in cache:
                results[did] = cache[str(did)]
            else:
                to_fetch.append(did)
    else:
        to_fetch = list(doc_ids)

    if to_fetch:
        print(f"  下载 {len(to_fetch)} 篇文档（缓存命中 {len(results)} 篇）...")
        fetched = 0
        with concurrent.futures.ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
            futures = {executor.submit(fetch_doc, opener, did): did for did in to_fetch}
            for future in concurrent.futures.as_completed(futures):
                result = future.result()
                if result:
                    results[result["id"]] = result
                    fetched += 1
        print(f"  下载完成: {fetched} 篇")

    return results


# ── 步骤三：Markdown 生成 ──────────────────────────────────────────────────────

def sanitize_dirname(name):
    name = re.sub(r"[^\w\u4e00-\u9fff\-]", "", name)
    return name.replace(" ", "").replace("_", "")


def sanitize_filename(name):
    return re.sub(r'[<>:"/\\|?*]', "", name).strip()


def item_to_md(item):
    ct = item.get("contentType")
    content = item.get("content", "")
    if ct == 1:
        if (content and len(content) < 30
                and not any(content.endswith(c) for c in "。，：.,:；;！!？?、")
                and "\n" not in content):
            return f"\n## {content}\n"
        return f"\n{content}\n"
    elif ct == 5:
        try:
            obj = json.loads(content) if isinstance(content, str) else content
            if isinstance(obj, dict) and "code" in obj:
                return f"\n```javascript\n{obj['code']}\n```\n"
        except Exception:
            pass
        return f"\n```javascript\n{content}\n```\n"
    elif ct == 2:
        try:
            td = json.loads(content) if isinstance(content, str) else content
            if isinstance(td, list) and len(td) > 0 and isinstance(td[0], dict):
                headers = list(td[0].keys())
                hl = "| " + " | ".join(headers) + " |"
                sl = "| " + " | ".join(["---"] * len(headers)) + " |"
                rows = []
                for row in td:
                    cells = [str(row.get(h, "")).replace("|", "\\|").replace("\n", "<br>") for h in headers]
                    rows.append("| " + " | ".join(cells) + " |")
                return f"\n{hl}\n{sl}\n" + "\n".join(rows) + "\n"
        except Exception:
            pass
        return f"\n```\n{content}\n```\n"
    elif ct == 3:
        return f"\n![图片]({content})\n"
    elif ct == 4:
        return f"\n> ⚠️ {content}\n"
    else:
        return f"\n{content}\n" if content else ""


def doc_to_md(doc_data):
    title = doc_data.get("title", "未知")
    items = doc_data.get("itemList", [])
    md = f"# {title}\n"
    for item in items:
        md += item_to_md(item)
    return md


def content_hash(doc_data):
    """计算文档内容哈希，用于增量更新判断"""
    raw = json.dumps(doc_data.get("itemList", []), sort_keys=True, ensure_ascii=False)
    return hashlib.md5(raw.encode()).hexdigest()[:12]


def generate_module_files(mod_name, mod_info, docs_by_id, dry_run=False):
    """为单个模块生成 Markdown 文件和 README"""
    mod_dir = BASE_DIR / mod_name
    readme_categories = []
    cat_idx = 1
    total_files = 0
    missing = 0

    for cat in mod_info["sidebar"]:
        cat_name = cat["category"]
        cat_dir_name = f"{cat_idx:02d}-{sanitize_dirname(cat_name)}"
        cat_dir = mod_dir / cat_dir_name
        readme_items = []

        for item in cat["items"]:
            item_title = item["title"]
            item_id = item.get("id")

            if item_id and item_id in docs_by_id:
                md_content = doc_to_md(docs_by_id[item_id]["data"])
                safe_name = sanitize_filename(item_title)
                filepath = cat_dir / f"{safe_name}.md"

                if not dry_run:
                    os.makedirs(filepath.parent, exist_ok=True)
                    filepath.write_text(md_content, encoding="utf-8")

                readme_items.append(f"- [{item_title}]({cat_dir_name}/{safe_name}.md)")
                total_files += 1
            else:
                readme_items.append(f"- {item_title} *(待采集)*")
                missing += 1

        readme_categories.append({"name": cat_name, "dir": cat_dir_name, "items": readme_items})
        cat_idx += 1

    # 生成 README
    total_count = sum(len(c["items"]) for c in readme_categories)
    collected = sum(len([i for i in c["items"] if "*(待采集)*" not in i]) for c in readme_categories)

    readme = f"# {mod_info['full_name']} 开发文档 (v{mod_info['version']})\n\n"
    readme += f"> 来源: https://wdpapidoc.51aes.com/apifunc/{mod_info['url_path']}  \n"
    readme += f"> 采集时间: {time.strftime('%Y-%m-%d')}  \n"
    readme += f"> 版本: {mod_info['version']} (versionkey={mod_info['version_id']})  \n"
    readme += f"> SDK: {mod_info['full_name']} (sdkId={mod_info['sdk_id']})\n\n"
    readme += "## 文档目录\n\n"
    for cat in readme_categories:
        readme += f"### {cat['name']}\n\n"
        for item_md in cat["items"]:
            readme += item_md + "\n"
        readme += "\n"
    readme += "## 统计\n\n"
    readme += f"- 总计 **{total_count}** 个接口文档\n"
    readme += f"- 已采集 **{collected}** 个\n"
    if missing > 0:
        readme += f"- 待采集 **{total_count - collected}** 个\n"
    readme += f"- 分为 **{len(readme_categories)}** 个分类\n\n"
    readme += "## API 数据来源\n\n"
    readme += "所有数据通过 `https://wdpapidoc.51aes.com/api/backend/web/api/info?id=<ID>` 接口获取。\n"

    if not dry_run:
        os.makedirs(mod_dir, exist_ok=True)
        (mod_dir / "README.md").write_text(readme, encoding="utf-8")

    return total_files, missing


# ── 步骤四：根 README 更新 ────────────────────────────────────────────────────

def update_root_readme(module_stats, dry_run=False):
    """更新根目录 README.md"""
    # 读取 WDPAPI 统计
    wdp_readme = (BASE_DIR / "WDPAPI" / "README.md").read_text(encoding="utf-8")
    wdp_count = 0
    for line in wdp_readme.splitlines():
        if "总计" in line and "**" in line:
            import re
            m = re.search(r"总计 \*\*(\d+)\*\*", line)
            if m:
                wdp_count = int(m.group(1))

    all_stats = {"WDPAPI": {"full_name": "WDP API", "version": "2.3.0", "count": wdp_count}}
    all_stats.update(module_stats)

    total = sum(s["count"] for s in all_stats.values())

    readme = "# WDPAPI Docs NA\n\n"
    readme += "51WDP (51AES) 全系列 API 文档本地快照，方便离线阅读、搜索和 Agent 辅助分析。\n\n"
    readme += "## 文档入口\n\n"
    readme += "| 模块 | 版本 | 文档数 | 链接 |\n"
    readme += "|------|------|--------|------|\n"
    for mod_name, stats in all_stats.items():
        readme += f"| {stats['full_name']} | v{stats['version']} | {stats['count']} | [{mod_name}/README.md]({mod_name}/README.md) |\n"
    readme += f"\n**总计 {len(all_stats)} 个 SDK，{total} 篇接口文档。**\n\n"

    readme += "## 模块说明\n\n"
    readme += "- **WDP API** — 三维云渲染核心 API：场景初始化、相机控制、实体/覆盖物、图层模型、材质、点聚合、功能组件\n"
    readme += "- **GIS API** — 地理信息系统 API：矢量/影像/三维切片图层、GIS 事件监听、图层通用行为\n"
    readme += "- **CIM API** — 城市信息模型 API：空间分析（开敞度/限高/通视/天际线/日照/填挖方）、互联网地图服务（高德/POI/导航）\n"
    readme += "- **BIM API** — 建筑信息模型 API：模型加载/操作、构件树/搜索/高亮、空间操作\n"
    readme += "- **TIM API** — 交通信息模型 API：交通流、镜头跟车/漫游、车道热力图/信号灯/雷达/摄像头覆盖物、OpenDrive 路网生成\n"
    readme += "- **WIM API** — 仿真信息模型 API：色卡/材质、淹没/流场 SHP 算法、有限元仿真渲染、点云渲染、动态水体\n"
    readme += "- **AESRT API** — 高级实时渲染 API（免费+高级版）：矢量数据（SHP/GEOJSON）、OGC 服务（WMS/WMTS/WFS/WCS）、GeoTiff、3D Tiles\n\n"

    readme += "## 仓库结构\n\n```text\n"
    for mod_name in all_stats:
        readme += f"{mod_name + '/':<16} # {all_stats[mod_name]['full_name']} 文档 (v{all_stats[mod_name]['version']}, {all_stats[mod_name]['count']} 篇)\n"
    readme += "COLLECTION-METHOD.md  # 采集方法与建议文档\n"
    readme += "collect.py           # 一键采集脚本\n"
    readme += "```\n\n"

    readme += "## 采集信息\n\n"
    readme += f"- 数据来源: `https://wdpapidoc.51aes.com`\n"
    readme += f"- 采集时间: {time.strftime('%Y-%m-%d')}\n"
    readme += "- 采集方法: 详见 [COLLECTION-METHOD.md](COLLECTION-METHOD.md)\n"
    readme += "- 所有文档通过公开 API `/api/backend/web/api/info?id=<ID>` 获取，无需认证\n"

    if not dry_run:
        (BASE_DIR / "README.md").write_text(readme, encoding="utf-8")

    return total


# ── 主流程 ────────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(description="WDP API 文档采集脚本")
    parser.add_argument("--incremental", action="store_true", help="增量更新（只下载新增/变更文档）")
    parser.add_argument("--module", type=str, help="只更新指定模块，如 GISAPI")
    parser.add_argument("--dry-run", action="store_true", help="试运行，不写文件")
    parser.add_argument("--no-browser", action="store_true", help="跳过浏览器侧栏提取，使用缓存数据")
    parser.add_argument("--scan-range", type=str, help="额外扫描 ID 范围，如 2000-2100")
    args = parser.parse_args()

    # 确定要采集的模块
    if args.module:
        if args.module not in MODULES:
            print(f"错误: 未知模块 '{args.module}'，可选: {', '.join(MODULES.keys())}")
            sys.exit(1)
        modules_to_collect = {args.module: MODULES[args.module]}
    else:
        modules_to_collect = MODULES

    # 加载缓存
    cache = {}
    if args.incremental and DATA_FILE.exists():
        cache = json.loads(DATA_FILE.read_text(encoding="utf-8"))
        print(f"已加载缓存: {len(cache)} 篇文档")

    # ── 步骤一：提取分类树 ──────────────────────────────────────────────
    if args.no_browser:
        # 使用缓存中的 sidebar 数据
        sidebar_cache = cache.get("_sidebars", {})
        for mod_name in modules_to_collect:
            if mod_name not in sidebar_cache:
                print(f"⚠ 缓存中无 {mod_name} 的侧栏数据，需要先运行浏览器提取")
                print(f"  请去掉 --no-browser 参数重新运行")
                sys.exit(1)
        # 从缓存恢复模块信息
        for mod_name in modules_to_collect:
            modules_to_collect[mod_name]["sidebar"] = sidebar_cache[mod_name]["sidebar"]
    else:
        print("\n══ 步骤一：提取侧栏分类树 ══")
        browser_results = extract_sidebar_via_browser(modules_to_collect)
        # 合并结果到 modules_to_collect
        for mod_name, result in browser_results.items():
            modules_to_collect[mod_name]["sidebar"] = result["sidebar"]

    # ── 步骤二：批量下载文档 ─────────────────────────────────────────────
    print("\n══ 步骤二：批量下载文档内容 ══")

    # 收集所有需要下载的文档 ID
    all_doc_ids = set()
    for mod_name, mod_info in modules_to_collect.items():
        for cat in mod_info["sidebar"]:
            for item in cat["items"]:
                if item.get("id"):
                    all_doc_ids.add(item["id"])

    # 额外扫描范围
    if args.scan_range:
        start, end = map(int, args.scan_range.split("-"))
        all_doc_ids.update(range(start, end + 1))
        print(f"  额外扫描范围: {start}-{end}")

    docs_by_id = fetch_all_docs(all_doc_ids, cache if args.incremental else None)
    print(f"  文档总数: {len(docs_by_id)}")

    # ── 步骤三：生成 Markdown 文件 ───────────────────────────────────────
    print("\n══ 步骤三：生成 Markdown 文件 ══")
    total_generated = 0
    total_missing = 0
    module_stats = {}

    for mod_name, mod_info in modules_to_collect.items():
        if "sidebar" not in mod_info:
            print(f"  ⚠ 跳过 {mod_name}（无侧栏数据）")
            continue
        files, missing = generate_module_files(mod_name, mod_info, docs_by_id, dry_run=args.dry_run)
        total_generated += files
        total_missing += missing
        module_stats[mod_name] = {
            "full_name": mod_info["full_name"],
            "version": mod_info["version"],
            "count": files,
        }
        print(f"  {mod_name}: {files} 篇已生成, {missing} 篇待采集")

    # ── 步骤四：更新根 README ───────────────────────────────────────────
    print("\n══ 步骤四：更新根 README ══")
    total = update_root_readme(module_stats, dry_run=args.dry_run)
    print(f"  总计 {total} 篇文档")

    # ── 保存缓存 ────────────────────────────────────────────────────────
    if not args.dry_run:
        # 保存文档数据和侧栏到缓存
        save_cache = {}
        for did, doc in docs_by_id.items():
            save_cache[str(did)] = doc
        # 保存侧栏数据
        sidebars = {}
        for mod_name, mod_info in modules_to_collect.items():
            if "sidebar" in mod_info:
                sidebars[mod_name] = {"sidebar": mod_info["sidebar"]}
        save_cache["_sidebars"] = sidebars
        DATA_FILE.write_text(json.dumps(save_cache, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"\n缓存已保存到 {DATA_FILE}")

    # ── 更新 .gitignore ─────────────────────────────────────────────────
    if not args.dry_run:
        gitignore = BASE_DIR / ".gitignore"
        content = gitignore.read_text(encoding="utf-8") if gitignore.exists() else ""
        if ".collection_cache.json" not in content:
            content += "\n# Collection cache\n.collection_cache.json\n"
            gitignore.write_text(content, encoding="utf-8")

    mode = "试运行" if args.dry_run else "完成"
    print(f"\n══ {mode} ══")
    print(f"  生成文件: {total_generated}")
    print(f"  待采集: {total_missing}")
    if total_missing > 0:
        print(f"  ⚠ {total_missing} 篇文档的 ID 未能从侧栏捕获，请手动补充或用 --scan-range 扩大扫描范围")


if __name__ == "__main__":
    main()
