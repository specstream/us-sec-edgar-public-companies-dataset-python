# US SEC EDGAR Public Companies and Filers 2026 (5,000 Entities)

5,000 SEC EDGAR registered companies and filers sampled from 687,875 live SEC EDGAR entities indexed on SpecStream in December 2026. Each row includes entity name, 10 digit SEC CIK, register, country, entity type, fiscal year end, recent SEC filing count, snapshot date, and canonical SpecStream entity URL.

Updated December 6, 2026. Published by [SpecStream](https://specstream.ai), the live web data engine.

## Dataset summary

* **Sample rows:** 5,000
* **Full live register:** 687,875 entities on SpecStream
* **Columns (9):** `entity_name`, `sec_cik`, `register`, `country`, `entity_type`, `fiscal_year_end`, `recent_sec_filings`, `snapshot_date`, `specstream_url`
* **PII status:** Strictly zero PII (0 email addresses, 0 @ symbols, 0 phone numbers)
* **License:** CC BY 4.0 (attribution to SpecStream with link to https://specstream.ai/data/public-companies)
* **Primary live hub:** [https://specstream.ai/data/public-companies](https://specstream.ai/data/public-companies)

## Files included

* `us-sec-edgar-public-companies-2026.csv`: 5,000 clean sample rows
* `summary_stats.csv`: Top 50 counts by `entity_type` in this sample
* `explore.py`: Zero dependency Python 3 CLI starter script (MIT license)

## Live data, lookup tools, and API

* [SpecStream US Public Companies Hub](https://specstream.ai/data/public-companies)
* [SpecStream SEC Form D Filings](https://specstream.ai/data/form-d)
* [SpecStream Live Search API](https://specstream.ai/search-api): $2 free credit on signup (2,000 fast searches, no card required), $1 per 1,000 calls
* [SpecStream API Benchmarks](https://specstream.ai/benchmarks): Full latency and quality traces
* [Drop in API Migrations](https://specstream.ai/migrate): Switch from Google Custom Search, Exa, Tavily, or Firecrawl by changing one base URL

## Quick start (Python)

```bash
python3 explore.py --top 10
```

## Mirrors

* **Hugging Face Dataset:** [https://huggingface.co/datasets/SpecStreamAI/us-sec-edgar-public-companies-2026](https://huggingface.co/datasets/SpecStreamAI/us-sec-edgar-public-companies-2026)
* **Kaggle Dataset:** [https://www.kaggle.com/datasets/specstream/us-sec-edgar-public-companies-2026](https://www.kaggle.com/datasets/specstream/us-sec-edgar-public-companies-2026)
* **Live Catalog on SpecStream:** [https://specstream.ai/data/public-companies](https://specstream.ai/data/public-companies)

