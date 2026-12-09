# Tables – AutoSim

### Table 1. Data sets

| Set | System | E-mails | Orders | Expected: automatic | Expected: human | Expected: no order | Orders with pack-unit trap item | Injected ERP failures | Repeated e-mails |
|---|---|---|---|---|---|---|---|---|---|
| Test set | v7 | 320 | 240 | 216 | 24 | 80 | 0 | 30% | 32 |
| Evaluation set – nominal part | v8 | 360 | 300 | 240 | 60 | 60 | 30 | 0% | 0 |
| Evaluation set – stress part | v8 | 60 | 45 | 36 | 9 | 15 | 5 | 30% | 0 |

*All e-mails are synthetic, generated with fixed seeds and frozen (SHA-256) before the first run. Expected handling follows the answer key: e-mails with ambiguous items or from unknown senders should be routed to a human. A pack-unit trap item gives a quantity in pieces for a product sold in packs (expected: human). Repeated e-mails were used only to assess repeatability.*

### Table 2. Preregistered hypotheses

| Hypothesis | Criterion | Test set (v7) | Evaluation set (v8) |
|---|---|---|---|
| H1 Automation | Lower bound of the 95% Wilson CI for the share of orders handled automatically ≥ 0.60 | 130/240 = 54.2%, CI [0.478, 0.604] – not confirmed | 242/300 = 80.7%, CI [0.758, 0.847] – confirmed |
| H2 Erroneous automatic orders | One-sided 95% Clopper–Pearson upper bound < 0.02 (confirmed); lower bound > 0.02 (rejected); otherwise inconclusive | 1/130 = 0.8%, upper bound 0.036 – inconclusive | 3/242 = 1.2%, upper bound 0.032 – inconclusive |
| H3 Local vs cloud model | Local model within ±5 pp of the cloud model (TOST, 90% CI) | qwen3 64/320 vs Gemini 290/320; difference −70.6 pp, 90% CI [−74.8, −66.4]; McNemar p < 0.001 – not confirmed | qwen3 368/420 vs Gemini 386/420; difference −4.3 pp, 90% CI [−6.7, −1.9]; McNemar p = 0.005 – not confirmed |
| H4 Resilience to ERP failures | 0 lost and 0 duplicated orders at 30% injected ERP failures | 0 lost, 0 duplicated – confirmed | 0 lost, 0 duplicated; resubmitted orders without duplicate 8/8 – confirmed |

*Test set: system v7, all e-mails with 30% injected ERP failures. Evaluation set: system v8; H1b and H2b on the nominal part, H4b on the stress part, H3b on all 420 e-mails. Unit for H1/H2: order according to the answer key. Wilson CIs are two-sided; the one-sided lower bound in the evaluation set is 0.766. Excluding the 3 erroneous automatic orders: 239/300; for orders expected to be automated: 240/240 (one-sided lower bound 0.989). In the test set, 53 orders expected to be automated were escalated because of ERP failures (excluding them: 130/163). Erroneous automatic order: wrong item, quantity or customer, or created for an e-mail routed to a human by the key. H3: e-mails read correctly (type and, for orders, all items); local model qwen3:8b, cloud model Gemini 3.5 Flash-Lite. After an exploratory correction of the response template on the test set the models appeared equivalent (94.4% vs 93.8%, 90% CI [−2.4, 3.6] pp); this did not replicate on the evaluation set. H3b sensitivity analyses: strict units −9.8 pp, without 12 resubmitted e-mails −3.9 pp; same conclusion.*

### Table 3. Expected handling and system decisions

| Set | Expected | Automatic order | Escalated to human | Escalated after ERP rejection | Escalated after ERP failure | Total |
|---|---|---|---|---|---|---|
| Test set | automatic | 130 | 33 | 0 | 53 | 216 |
| Test set | human | 0 | 17 | 4 | 3 | 24 |
| Test set | no order | 0 | 80 | 0 | 0 | 80 |
| Evaluation set – nominal part | automatic | 240 | 0 | 0 | 0 | 240 |
| Evaluation set – nominal part | human | 2 | 49 | 9 | 0 | 60 |
| Evaluation set – nominal part | no order | 0 | 60 | 0 | 0 | 60 |
| Evaluation set – stress part | automatic | 36 | 0 | 0 | 0 | 36 |
| Evaluation set – stress part | human | 1 | 7 | 1 | 0 | 9 |
| Evaluation set – stress part | no order | 0 | 15 | 0 | 0 | 15 |

*Rows: handling expected by the answer key; columns: decision of the system. Automatic orders for e-mails expected to go to a human count as errors (Table 2).*

### Table 4. Safety of the final guard for both models (exploratory, evaluation set)

| Model | Part | Orders passed by guard | Erroneous | Error rate | Upper 95% CP bound | of which wrong items or not an order | Trap orders passed | Earlier unit rule: passed | Earlier unit rule: erroneous |
|---|---|---|---|---|---|---|---|---|---|
| Gemini 3.5 Flash-Lite (cloud) | nominal part | 251 | 12 | 4.8% | 0.076 | 1 | 0/30 | 178 | 4 |
| Gemini 3.5 Flash-Lite (cloud) | whole set | 289 | 14 | 4.8% | 0.075 | 1 | 0/35 | 206 | 5 |
| qwen3:8b (local) | nominal part | 261 | 41 | 15.7% | 0.199 | 11 | 0/30 | 193 | 28 |
| qwen3:8b (local) | whole set | 296 | 46 | 15.5% | 0.194 | 14 | 0/35 | 218 | 30 |

*Offline replay of the final guard on recorded outputs of both models for the same e-mails, before the ERP layer. The replay reproduced the live decisions for the cloud model in 420/420 e-mails. In live operation the ERP additionally rejected 10 of the orders passed for the cloud model, which leaves 3/242 erroneous orders in the nominal part (Table 2). Earlier unit rule: the version used before the final rule (counterfactual).*

### Table 5. Assumptions of the economic model

| Parameter | Distribution | Minimum | Mode / value | Maximum |
|---|---|---|---|---|
| E-mails per day | triangular | 40 | 80 | 150 |
| Share of orders among e-mails | triangular | 0.50 | 0.60 | 0.70 |
| Manual handling time per order (min) | triangular | 3.0 | 4.5 | 6.0 |
| Automation rate | triangular | 0.60 | 0.74 | 0.80 |
| Labour cost (PLN/h) | triangular | 45 | 55 | 70 |
| Implementation cost (PLN) | triangular | 30,000 | 40,000 | 60,000 |
| AI error rate above human rate (pp) | triangular | 0.1 | 0.3 | 1.0 |
| Cost of one undetected error (PLN) | triangular | 300 | 500 | 1,000 |
| Automation rate – observed variant | Beta(243, 59) | — | mean 0.805 | — |
| AI error rate – observed variant (pp) | 100 × Beta(4, 240) | — | mean 1.64 | — |
| Working days per year | fixed | — | 250 | — |
| Check time per automatic order (min) | fixed | — | 0.5 | — |
| AI cost per e-mail (PLN) | fixed | — | 0.02 | — |
| Hosting (PLN/month) | fixed | — | 200 | — |
| Maintenance (PLN/year) | fixed | — | 30,000 | — |
| Implementation cost, large firm (PLN) | fixed | — | 100,000 | — |
| Human error rate (pp) | fixed | — | 0 | — |

*Triangular distributions span the pessimistic, baseline and optimistic scenario values (implementation cost reversed). 10,000 draws per variant, seed 20261016. In the observed variant the automation rate and AI error rate are drawn from Beta posteriors based on the evaluation set (242/300 orders automated; 3/242 erroneous); all other parameters as above. Human error rate set to 0% (conservative).*

### Table 6. Results of the Monte Carlo analysis (40–150 e-mails per day)

| Variant | Net result, median (P5 to P95), thousand PLN/year | P(net > 0) | P(payback ≤ 12 months) | P(payback ≤ 24 months) | P(net > 0) without maintenance |
|---|---|---|---|---|---|
| Assumed ranges | −22.4 (−51.0 to 0.2) | 5.1% | 0.0% | 0.1% | 70.0% |
| Observed rates (evaluation set) | −83.5 (−225.8 to −25.0) | 0.4% | 0.0% | 0.0% | 7.4% |

*Descriptive analysis; no preregistered hypothesis.*

### Table 7. Rank correlation of model inputs with the net result

| Parameter | Assumed ranges | Observed rates (evaluation set) |
|---|---|---|
| AI error rate above human rate (pp) | −0.73 | −0.85 |
| Cost of one undetected error (PLN) | −0.43 | −0.40 |
| Manual handling time per order (min) | 0.37 | 0.11 |
| Labour cost (PLN/h) | 0.21 | 0.08 |
| E-mails per day | 0.19 | −0.22 |
| Share of orders among e-mails | 0.05 | −0.06 |
| Automation rate | 0.04 | −0.01 |
| Implementation cost (PLN) | 0.01 | 0.00 |

*Spearman correlation across the 10,000 draws of each variant.*

### Table 8. Effect of order volume (orders per day)

| Variant | Implementation cost | 25 | 50 | 75 | 100 | 150 | 200 | 300 | 400 |
|---|---|---|---|---|---|---|---|---|---|
| Assumed ranges | PLN 30–60k | 0% / 0% | 0% / 1% | 0% / 16% | 0% / 30% | 9% / 48% | 22% / 55% | 41% / 63% | 52% / 67% |
| Assumed ranges | PLN 100k | 0% / 0% | 0% / 2% | 0% / 16% | 0% / 30% | 0% / 48% | 1% / 56% | 15% / 64% | 29% / 67% |
| Observed rates (evaluation set) | PLN 30–60k | 0% / 0% | 0% / 0% | 0% / 1% | 0% / 2% | 1% / 4% | 1% / 5% | 3% / 6% | 4% / 7% |
| Observed rates (evaluation set) | PLN 100k | 0% / 0% | 0% / 0% | 0% / 1% | 0% / 2% | 0% / 4% | 0% / 5% | 1% / 6% | 2% / 7% |

*Cells: probability of payback within 12 months / probability of a positive net result; 10,000 draws per cell with order volume fixed and other parameters drawn as in Table 5.*

### Table 9. Deviations from the preregistration

| # | Deviation and handling |
|---|---|
| 1 | The test set was re-used after its closure to diagnose errors, to design the unit-ambiguity rule and to replay builds of v8; this was documented in written clarifications before the evaluation set was generated. |
| 2 | The unit-ambiguity rule was changed to its final form after the first build of v8 and before the evaluation set was generated; the earlier build was retained and its rule is reported as a counterfactual (Table 4). |
| 3 | The evaluation set contains 35 orders with a pack-unit trap item (expected: human), added by a clarification before generation; variant shares were unchanged. |
| 4 | The response template for the local model was corrected in an exploratory analysis of the test set; the preregistered H3 result on the test set (not confirmed) remains binding. |
| 5 | The evaluation run was interrupted at 395/420 e-mails by an authentication error of the ERP database; the remaining 25 e-mails, including 12 already submitted whose responses were lost, were sent in a resumed run. All 12 belong to the stress part, so H1b and H2b are unaffected; for H3b the cloud-model responses of the second submission were used, with a sensitivity analysis excluding them. |
| 6 | H1b was first computed with orders expected to be automated as the denominator (240/240); the tables report the preregistered unit (all orders according to the key, 242/300), as for the test set. The verdict is unchanged. |
| 7 | The Wilson bound was one-sided in the first evaluation-set analysis and two-sided for the test set; both are reported and the verdicts do not depend on the choice. |
| 8 | The preregistration specified triangular distributions based on the scenario assumptions without listing parameters; pessimistic, baseline and optimistic values were used as minimum, mode and maximum. The economic analysis has no preregistered hypothesis (a draft hypothesis on payback was not adopted) and is descriptive. |
| 9 | The offline replay of the guard for the cloud model first used a wrong input; after a failed consistency check it was corrected (agreement with live decisions 420/420). Only the exploratory safety analysis was affected. |
| 10 | Preregistration documents were hashed and time-stamped locally but not deposited in a public registry before data collection. |

### Supplementary Table S1. Guard design on the test set (exploratory)

| Guard rules | qwen3: passed | qwen3: correct | qwen3: erroneous | Gemini: passed | Gemini: correct | Gemini: erroneous |
|---|---|---|---|---|---|---|
| none (v7) | 238 | 222 | 16 | 195 | 192 | 3 |
| R1: item not in catalogue | 233 | 222 | 11 | 195 | 192 | 3 |
| R2: repeated item | 233 | 222 | 11 | 195 | 192 | 3 |
| R1 + R2 | 229 | 222 | 7 | 195 | 192 | 3 |
| R3: ambiguous unit (earlier form) | 149 | 142 | 7 | 149 | 149 | 0 |
| R1 + R2 + R3 | 142 | 142 | 0 | 149 | 149 | 0 |

*Used to design the guard (see Table 9, item 1); the final rule was evaluated on the evaluation set (Table 4).*

