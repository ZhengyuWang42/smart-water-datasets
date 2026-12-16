# Contributing / 贡献指南

Submit a dataset via an issue or pull request. 欢迎提交新的数据集、纠错和失效链接。

## Inclusion criteria / 收录标准

- Prefer original repositories, DOI records, official competition pages and institutional portals.
- Include at least one identifiable data resource, not merely a paper with no data-access statement. Put discovery-only catalogs in the related resources section.
- Clearly distinguish field observations, controlled experiments, simulations, models, derived records, administrative data and unknown provenance.
- Do not upload confidential infrastructure information, raw data copied from other sources, or material without redistribution permission.
- Confirm access and license independently. A publicly reachable URL does not imply commercial reuse rights.

## Updating the catalog / 更新目录

1. Add a unique lowercase ID to `data/datasets.json` and the equivalent row to `data/datasets.csv`.
2. Add the same entry under the appropriate category in all four README files (`README.md`, `README.zh-CN.md`, `README.zh-TW.md`, `README.ja.md`) and update category and total counts.
3. Record the original URL, related paper/code URL if available, concise English and Simplified Chinese metadata descriptions, plus localized README descriptions, data format, tasks, provenance, access, license and source-review date. If a detail is unknown, mark it explicitly.
4. Run `python scripts/validate_catalog.py` before submitting. The optional `--links` flag checks HTTP reachability, not download rights or dataset integrity.

For a dataset originating in a peer-reviewed publication, include the paper DOI and data DOI where available. For benchmark claims, check the original train/test split and label definition. Do not infer a paper's indexing status from the journal name.
