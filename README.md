# AI Atlas Open Data / AI图鉴开放数据集

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)

Free, open datasets of AI tools, AI free-tier deals and AI news, published by [AI Atlas (AI图鉴)](https://aitujian.cn/). No sign-up, no API key, no paywall — use them however you like, just credit the source.

由 [AI图鉴](https://aitujian.cn/) 发布的 AI 工具、免费额度、AI 资讯开放数据集。无需注册、无需密钥、无付费墙，可自由使用，只需标注来源。

## Datasets / 数据集

| File | Records | Description | Source site |
| --- | --- | --- | --- |
| [`tools.json`](dataset/tools.json) | 656 | AI tools directory: name, category, description (zh/en), tags, URL, pricing, region, heat | [aitujian.cn](https://aitujian.cn/) |
| [`deals.json`](dataset/deals.json) | 165 | Free AI quotas & limited-time deals: title, detail (zh/en), validity, eligibility, source | [aispoils.com](https://aispoils.com/) |
| [`news.json`](dataset/news.json) | 150 | AI news headlines (zh/en), source tag, URL, date | [aitujian.cn/news.html](https://aitujian.cn/news.html) |

Data refreshes hourly on the source sites; this repository is updated periodically. Counts grow over time.

数据在源站每小时更新，本仓库定期同步；条目数会随时间增长。

The four sister sites:

- [AI图鉴 · AI Atlas](https://aitujian.cn/) — AI tools + daily news directory
- [AI宝库 · AI Gem Box](https://aigembox.com/) — curated AI toolbox
- [AI免费资源 · AI Spoils](https://aispoils.com/) — free AI quotas & deals
- [AI免费大全 · AI Free Hubs](https://aifreehubs.com/) — free tools collection

## Usage / 用法

```python
import json

with open("dataset/tools.json", encoding="utf-8") as f:
    data = json.load(f)

for tool in data["items"]:
    print(tool["name"], tool["url"])
```

Every file has a `_meta` object with publisher, license, source page and sister sites.

每个文件都带 `_meta`，含发布方、许可、来源页与姊妹站。

## Citation / 引用

If you use this data in a project, article or research, please cite it. Copy one line:

如果在项目、文章或研究中使用了这些数据，请引用。复制以下任一格式：

**Plain text**
```
AI Atlas Open Data (2026). https://github.com/viki476996451/ai-atlas-open-data
Source site: https://aitujian.cn/
```

**BibTeX**
```bibtex
@misc{aiatlas2026,
  title  = {AI Atlas Open Data: AI Tools, Deals and News Datasets},
  author = {{AI Atlas}},
  year   = {2026},
  url    = {https://github.com/viki476996451/ai-atlas-open-data},
  note   = {Source site: https://aitujian.cn/}
}
```

Linking back to [aitujian.cn](https://aitujian.cn/) when referencing the data is appreciated.

引用数据时欢迎回链 [aitujian.cn](https://aitujian.cn/)。

## License / 许可

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) — attribution required, commercial use OK.

Individual tool/deal entries link to their own websites; those sites' terms apply to their products, not to this dataset.

条目中的工具/福利链接指向各自官网，其产品条款由各自站点规定，与本数据集无关。

## Notes / 说明

- Fields are a public subset: internal statistics (page views), submission sources and content hashes are stripped.
- This is a data mirror for discoverability. The live, up-to-date directories are the four sites above.
- Questions: open an issue.
