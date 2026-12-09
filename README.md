# Rendered Fits — Open Fashion Sizing Datasets (CC BY 4.0)

Open empirical benchmarks published by **[Rendered Fits Ltd](https://www.renderedfits.com/)** (UK Companies House 16922551) on how fashion stores publish size charts, fit information, AI crawler rules, and sizing data for AI shopping assistants.

- **Data licence**: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) (credit "Rendered Fits" with link to `source_url`, date and sample)
- **Code licence** (`loader.py`): MIT
- **Canonical Open Data Catalogue**: <https://www.renderedfits.com/open-data/>
- **Shopper Sizing MCP Server**: `https://mcp.renderedfits.com/mcp`
- **Open Data MCP Server**: `https://www.renderedfits.com/mcp` (<https://www.renderedfits.com/mcp-server/>)

> Each dataset describes its own sample and date. Do not combine figures across separate studies. For `uk-size-12-ranges-2026`, CC BY 4.0 covers Rendered Fits' calculated ranges and medians only; individual retailer figures belong to each retailer and remain on their source pages.

## Included datasets (14 tables)

| Dataset | Rows | Date | Zenodo DOI | Canonical page |
| --- | ---: | --- | --- | --- |
| `data/size-chart-report-2026.csv` / `.parquet` | 15 | 2026-09-24 | [10.5281/zenodo.24165866](https://doi.org/10.5281/zenodo.24165866) | [Source](https://www.renderedfits.com/size-chart-report-2026/) |
| `data/sizing-by-category-2026.csv` / `.parquet` | 11 | 2026-10-21 | [10.5281/zenodo.24165871](https://doi.org/10.5281/zenodo.24165871) | [Source](https://www.renderedfits.com/virtual-try-on-for/#data) |
| `data/ai-sizing-study-2026.csv` / `.parquet` | 1,383 | 2026-10-21/2026-10-22 | [10.5281/zenodo.24165873](https://doi.org/10.5281/zenodo.24165873) | [Source](https://www.renderedfits.com/ai-sizing-study-2026/) |
| `data/ai-crawler-access-shopify-fashion-2026.csv` / `.parquet` | 1,629 | 2026-11-23 | [10.5281/zenodo.24465003](https://doi.org/10.5281/zenodo.24465003) | [Source](https://www.renderedfits.com/ai-crawler-access-fashion-2026/) |
| `data/uk-size-12-ranges-2026.csv` / `.parquet` | 6 | 2026-11-12 | [10.5281/zenodo.24165875](https://doi.org/10.5281/zenodo.24165875) | [Source](https://www.renderedfits.com/uk-size-12-measurements/) |
| `data/statistics.csv` / `.parquet` | 24 | 2026-11-25 | — | [Source](https://www.renderedfits.com/open-data/statistics.json) |
| `data/copilot-citations-grounding-queries-2026.csv` / `.parquet` | 27 | 2026-05-18/2026-11-17 | — | [Source](https://www.renderedfits.com/copilot-citations-fashion-study-2026/) |
| `data/copilot-citations-cited-pages-2026.csv` / `.parquet` | 51 | 2026-05-18/2026-11-17 | — | [Source](https://www.renderedfits.com/copilot-citations-fashion-study-2026/) |
| `data/outfit-suggestions-2026.csv` / `.parquet` | 188 | 2026-11-25 | — | [Source](https://www.renderedfits.com/outfit-suggestions-study-2026/) |
| `data/january-fashion-returns-2027.csv` / `.parquet` | 150 | 2026-12-09 | — | [Source](https://www.renderedfits.com/january-fashion-returns-2027/) |
| `data/q1-2027-shopify-ai-readiness-vertical-benchmarks.csv` / `.parquet` | 8 | 2026-12-09 | — | [Source](https://www.renderedfits.com/ai-readiness/) |
| `data/anthropometric-sim-cross-brand-fit-failure-matrix.csv` / `.parquet` | 3,422 | 2026-12-04 | — | [Source](https://www.renderedfits.com/open-data/datasets/anthropometric-fit-simulation-2026/) |
| `data/anthropometric-sim-dimensionality-entropy-curve.csv` / `.parquet` | 5 | 2026-12-04 | — | [Source](https://www.renderedfits.com/open-data/datasets/anthropometric-fit-simulation-2026/) |
| `data/anthropometric-sim-split-size-conflict-atlas.csv` / `.parquet` | 59 | 2026-12-04 | — | [Source](https://www.renderedfits.com/open-data/datasets/anthropometric-fit-simulation-2026/) |

### Track 1 GPU Anthropometric Fit Simulation included

Bundled directly from `anthropometric-fit-simulation-2026/` (3 CSV/Parquet tables, 16 supporting artifacts).

## Quickstart (Python 3, zero dependencies)

```bash
python3 loader.py --check
```

```python
from loader import list_datasets, load_dataset, load_statistics, citation

for item in list_datasets():
    print(item["id"], item["rows"], item["doi"])

study = load_dataset("ai-sizing-study-2026")
print(citation("ai-sizing-study-2026"))
```

## Citation

Use GitHub's **"Cite this repository"** button (powered by [`CITATION.cff`](./CITATION.cff)) or cite individual DOIs directly.
