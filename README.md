# AutoSim – evaluation package (minimal reproducibility set)

Archived version: https://doi.org/10.5281/zenodo.25025724

This package contains the data needed to verify the quantitative results reported in the article for the
evaluation set (420 synthetic e-mails), together with aggregated results for the test set and the
Monte Carlo economic analysis. All e-mails are synthetic; no real customer data were used.

## Contents
- `data/per_email_results.csv` – one row per e-mail of the evaluation set (no e-mail text).
- `code/recompute_stats.py` – recomputes H1b–H4b from the CSV: `python code/recompute_stats.py data/per_email_results.csv`
- `results/` – aggregated result files (JSON; field names are in Polish).
- `figures/`, `tables/` – figures (PNG, PDF) and tables (Markdown) as reported in the article.
- `preregistration/` – preregistration documents; their SHA-256 values are listed in `MANIFEST.csv`.

## Column dictionary (`per_email_results.csv`)
| column | meaning |
|---|---|
| email_id | e-mail identifier |
| part | `nominal` (normal operation) or `stress` (stress part) |
| email_type_true | true e-mail type (`order` or other type, Polish label) |
| expected_handling | handling according to the answer key: `automatic`, `human`, `no_order` |
| difficulty | difficulty category of the synthetic e-mail (Polish label) |
| overlay | 1 = e-mail with an adversarial overlay |
| erp_failure_injected_pct | share of injected ERP failures in the run (%) |
| system_decision_code | final decision of the system (see below) |
| order_created | 1 = sales order created automatically in the ERP |
| order_correct | 1/0 for created orders (0 = order should have gone to a human, or wrong item/quantity); empty otherwise |
| cloud_read_correct / local_read_correct | 1 = e-mail type and all items (SKU, quantity) read correctly by the cloud model (Gemini 3.5 Flash-Lite) / local model (qwen3:8b) |
| lost / duplicated | 1 = order lost / duplicated under ERP failures |
| resubmitted_after_failure | 1 = e-mail resubmitted after an interrupted run |
| idempotent_on_resubmission | 1 = resubmission did not create a second order (checked for resubmitted orders expected to be processed automatically) |

System decision codes:

| code | n | meaning |
|---|---|---|
| `AUTO_ZK` | 279 | automatic sales order created in the ERP |
| `DO_CZLOWIEKA` | 131 | escalated (system code, Polish) |
| `DO_CZLOWIEKA_ERP_ODRZUCIL` | 10 | escalated (system code, Polish) |

## Notes
- Reading correctness (`cloud_read_correct`, `local_read_correct`): an item counts as correct if its SKU is the key SKU or one of the alternatives listed in the answer key (`accept`) and the quantity matches. Order correctness (`order_correct`) uses the key SKU only.
- Twelve e-mails were resubmitted after an interrupted run: 9 orders and 3 other e-mails. Idempotency was checked for the 8 orders expected to be processed automatically; the remaining order was expected to be handled by a human and created no ERP order.
- E-mail texts, the full answer key, the workflow definitions and the classification prompt are not included.
  They are available from the corresponding author on reasonable request for review purposes.
- `evaluation_set_summary.json`: the safety section of the original file was computed on inconsistent input
  and has been removed; the corrected safety analysis is in `evaluation_set_safety.json`.
- `economics_monte_carlo.json` contains the parameter distributions, random seed and results of the Monte Carlo analysis.
- Integrity: SHA-256 of every file is listed in `MANIFEST.csv`.

## License
Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0).

## Additional materials (GitHub release)
- `workflows/` – frozen n8n workflows v7 (e450d767aca2), v8 final (6b0b7ad6575f) and v8 earlier unit rule (ef869dd2ace0).
- `data/catalog/` – synthetic catalogue (211 products) and fictitious customer accounts (83).
- `data/emails/` – synthetic e-mails and answer keys: batch05 = test set (320 + 32 repeats), batch06 = evaluation set (420).
- `results/raw/` – per-request logs of the live runs and offline replays (field names in Polish), including the
  quarantined test-set requests without a model response (HTTP 503/524).

Redaction: credentials, webhook IDs, URLs and tunnel host names were removed from workflows and raw logs, and HTML
error pages returned by the tunnel were replaced by a short note. SHA-256 values of the original files are listed in
`PROVENANCE.csv`.

Sender domains: all e-mail domains in the published files (e-mails, customer accounts and raw logs) were replaced
consistently with reserved `.example` domains (RFC 2606), because some of the generated, fictitious domain names
happen to be registered by real organisations. The mapping is one-to-one, so sender-to-customer matching is preserved;
SHA-256 values of the original frozen files are listed in `PROVENANCE.csv`.
