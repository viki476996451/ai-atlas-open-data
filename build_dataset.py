#!/usr/bin/env python3
"""把 ai-nav 四站真实数据转成对外发布的脱敏数据集。
剥离内部维护字段，只保留目录数据本身；附带 _meta 来源与许可说明。
"""
import json
from pathlib import Path

SRC = Path(__file__).resolve().parent
OUT = SRC / "dataset"
OUT.mkdir(exist_ok=True)

SITES = {
    "tools": "https://aitujian.cn/",
    "deals": "https://aispoils.com/",
    "news": "https://aitujian.cn/news.html",
}

# 对外保留字段（白名单，去掉 visits/url_src/*_hash/name_en_src 等内部字段）
KEEP = {
    "tools": ["name", "name_en", "category", "desc", "desc_en", "tags",
              "url", "pricing", "region", "slug", "heat"],
    "deals": ["id", "name", "type", "title", "title_en", "detail", "detail_en",
              "url", "valid", "source", "added", "timeliness"],
    "news": ["title", "title_en", "tag", "url", "desc", "slug", "date"],
}

META = {
    "publisher": "AI图鉴 / AI Atlas",
    "website": "https://aitujian.cn/",
    "sister_sites": [
        {"name": "AI图鉴", "url": "https://aitujian.cn/"},
        {"name": "AI宝库", "url": "https://aigembox.com/"},
        {"name": "AI免费资源", "url": "https://aispoils.com/"},
        {"name": "AI免费大全", "url": "https://aifreehubs.com/"},
    ],
    "license": "CC BY 4.0",
    "note": "公开目录数据，每小时自动更新。字段已脱敏，不含浏览统计与内部来源字段。",
}

for key in ("tools", "deals", "news"):
    raw = json.load(open(SRC / f"{key}.json", encoding="utf-8"))
    items = raw if isinstance(raw, list) else raw.get("items", [])
    keep = KEEP[key]
    clean = []
    for it in items:
        if not isinstance(it, dict):
            continue
        row = {k: it[k] for k in keep if k in it and it[k] not in (None, "")}
        if row:
            clean.append(row)
    meta = dict(META)
    meta["dataset"] = key
    meta["count"] = len(clean)
    meta["source_page"] = SITES[key]
    out = {"_meta": meta, "items": clean}
    dest = OUT / f"{key}.json"
    with open(dest, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    print(f"{key}: {len(clean)} items -> {dest.name} ({dest.stat().st_size} B)")
