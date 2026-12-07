# Anthropometric & Sizing Physics Simulation 2026 — Methodology

**Canonical study hub:** https://www.renderedfits.com/anthropometric-fit-simulation-2026/  
**Published:** 2026-12-04  
**Licence:** CC BY 4.0 (simulation outputs, methodology, charts, and code; underlying retailer size-chart figures remain published by each respective retailer with linked primary sources).  
**Simulation scale:** 10,000,000 adult female body profiles (`seed = 20261204`, executed on `mps (Apple Silicon Metal GPU)` in `42.4 s`).

---

## 1. Transparent Disclosure: Computational Monte Carlo Simulation

This dataset is a **reproducible computational Monte Carlo simulation**, not an observational survey of merchant return logs and not a collection of synthetic retailer size charts:

- **Retailer size-chart inputs are 100% real and verified:** all 59 women's clothing size charts are read directly from each retailer's own published size guide (`27 UK retailers` read 12 November 2026 in `scripts/size-12/retailers.json`; `32 UK and US retailers` read 25–26 November 2026 in `scripts/brand-converter/international-retailers.json`). Inches are converted at exactly `2.54 cm/in`; published ranges (6 retailers: Boden, Uniqlo, Sézane, Aritzia, SKIMS, Nike) are represented at their midpoint; COS UK publishes waist and low hip only (`bust = null`, never coerced to `0`).
- **Shopper body profiles are generated synthetically from official public-domain anthropometric reference parameters** so the entire 10,000,000-shopper study is privacy-preserving, deterministic, and independently reproducible in Google Colab or locally.
- **No return-rate or conversion guarantee is implied:** physical fit depends on garment pattern block, fabric recovery, wearing ease, and personal fit preference. We report geometric discrepancy probabilities (`>4 cm`, `>6 cm`) and information-theoretic entropy reduction — not predicted return-rate percentages.

---

## 2. Public-Domain Anthropometric Reference Parameters

Every simulated shopper is represented by a 5-dimensional body vector `(Height, Weight, Full Bust, Natural Waist, Full Hip)` drawn from a strictly positive **multivariate log-normal distribution** (preventing Gaussian negative-tail distortion and capturing the realistic right-skew of human body circumferences and mass).

### Primary Cohort: UK/US Civilian Women's Apparel Reference (Ages 20+)
Calibrated to align civilian adult female marginal distributions with apparel size-chart anatomical landmarks (full bust, natural minimum waist, full hip):
- **US CDC NCHS NHANES (2015–2018)** — Fryar CD, Carroll MD, Gu Q, Afful J, Ogden CL (2021), *Anthropometric Reference Data for Children and Adults: United States, 2015–2018*, Vital and Health Statistics Series 3 No. 46 (public domain): adult female 20+ stature mean `161.3 cm`, weight mean `77.5 kg` (median `73.7 kg`), iliac-crest waist mean `98.7 cm` (note: iliac waist sits ~8–10 cm wider than the apparel natural waist landmark).
- **UK SizeUK National Sizing Survey & ONS / Health Survey for England** — Bougourd J & Treleaven P (2010), *UK National Sizing Survey — SizeUK* (11,000 UK adults, 3D body scans), and UK adult female stature (`162.4 cm`) and civilian apparel landmark ratios.
- **US Army ANSUR II (2012)** — Gordon CC et al. (2014), *2012 Anthropometric Survey of U.S. Army Personnel: Methods and Summary Statistics*, Technical Report NATICK/TR-15/007 (`N = 1,986` female subjects, public domain): multivariate correlation structure linking stature, weight, chest/bust, natural waist, and hip/buttock circumferences.

| Variable | Target Mean | Target SD | Realised Mean (N = 10,000,000) | Realised SD |
|---|---:|---:|---:|---:|
| Height (cm) | 162.5 | 6.7 | 162.5 | 6.7 |
| Weight (kg) | 72.1 | 15.8 | 72.1 | 15.79 |
| Full Bust (cm) | 96.4 | 10.6 | 96.4 | 10.6 |
| Natural Waist (cm) | 80.2 | 11.4 | 80.2 | 11.4 |
| Full Hip (cm) | 103.8 | 10.2 | 103.8 | 10.2 |

Log-scale correlation matrix **R** (positive definite, verified `min eigenvalue > 0`):
- `r(Bust, Waist) = 0.82`, `r(Waist, Hip) = 0.79`, `r(Bust, Hip) = 0.76`
- `r(Weight, Bust) = 0.84`, `r(Weight, Waist) = 0.85`, `r(Weight, Hip) = 0.88`
- `r(Height, Weight) = 0.34`, `r(Height, Bust) = 0.14`, `r(Height, Waist) = 0.11`, `r(Height, Hip) = 0.22`

### Structural Ergonomic Driver
Modern adult female waist-to-hip ratios average `~0.77–0.78` (`80.2 / 103.8 = 0.773` in our civilian cohort; `79.8 / 102.1 = 0.782` in ANSUR II), whereas most legacy retail size charts still assume a `0.73–0.75` hourglass block (e.g. `75 / 100 = 0.75` at Marks & Spencer UK 12). Combined with finer grade steps (`2.5–3.5 cm` per US numeric size vs `5.0–6.0 cm` per UK/Alpha size) and natural shape variation (`r = 0.76–0.82`), split-size conflict is mathematically unavoidable under single-label sizing.

### Sensitivity Cohort: Pure US Army ANSUR II (2012) Female Parameters
To verify that split-size conflict is not an artefact of civilian marginal variance, we also executed a sensitivity run (`N = 2,000,000`) using the exact published ANSUR II female means and tighter military SDs (`Stature 162.8 ± 6.4 cm`, `Weight 67.8 ± 11.0 kg`, `Chest/Bust 94.7 ± 8.3 cm`, `Natural Waist 79.8 ± 9.0 cm`, `Hip 102.1 ± 7.6 cm`). Even in this physically screened military cohort, mean split-size conflict across the 58 three-measurement charts remains **89.52%** (`41.26%` 1-size split, `48.26%` 2+-size split) — closely tracking the primary civilian result of **91.31%**.

---

## 3. Exact Mathematical Formulations

### Simulation 1 — Split-Size Conflict Atlas (59 Retailers)
For each retailer chart with sorted size centres `c_{d,0} <= ... <= c_{d,M-1}` on each published dimension `d in {Bust, Waist, Hip}`:
1. Decision boundaries between adjacent sizes sit at midpoints `e_{d,k} = (c_{d,k} + c_{d,k+1}) / 2`.
2. In-range chart span is `[c_{d,0} - 0.5*(c_{d,1}-c_{d,0}), c_{d,M-1} + 0.5*(c_{d,M-1}-c_{d,M-2})]`. Evaluating split rates on **in-range shoppers** prevents boundary-clamping distortion (where out-of-range bodies clamping onto the smallest or largest size artificially register zero split). Both `chart_coverage_pct` and `all_cohort_clamped_split_pct` are published alongside in-range rates.
3. For each in-range body `x`, let `i_d = argmin_k |x_d - c_{d,k}|`. The discrete size span is `span = max(i_B, i_W, i_H) - min(i_B, i_W, i_H)` (`|i_W - i_H|` for COS UK).
4. We compute exact proportions for `span == 0` (exact single-size match), `span == 1` (1-size split), `span >= 2` (2+-size split), and pairwise conflicts (`Bust vs Waist`, `Waist vs Hip`, `Bust vs Hip`, and all three distinct).

### Simulation 2 — Cross-Brand Fit-Failure Matrix (59 × 59 Directed Pairs)
1. For each reference retailer `A`, identify shoppers who are **accurately fitted** at Brand A: their minimum-RMS-distance size `s*_A` achieves `max_d |x_d - c_{A,s*,d}| <= 3.0 cm` on every published dimension of `A`.
2. Map `s*_A` to the **same nominal size** `s_B` at target retailer `B` using standard UK/US numeric equivalence (`UK = US + 4`; identical Alpha labels between Alpha-only brands; published UK range coverage for numeric-to-Alpha pairs).
3. Measure `err_B = max_{d in shared(A,B)} |x_d - c_{B,s_B,d}|` and report exact Monte Carlo probabilities `P(err_B > 4 cm)` and `P(err_B > 6 cm)`, plus mean worst-dimension discrepancy, weighted chart shift, and the dimension most frequently driving `>4 cm` failures.
4. Verification sanity check: retailers that publish identical body charts (Boohoo, Dorothy Perkins, Warehouse) register exactly `0.0%` `>4 cm` and `0.0%` `>6 cm` discrepancy against one another.

### Simulation 3 — Measurement-Dimensionality Entropy Curve
Each in-range shopper is paired with a uniformly sampled 3-measurement retailer chart and a garment with:
- Product-specific wearing-ease / pattern-block offset `e ~ Normal(0, 2.2 cm)` per dimension (representing real garment-to-garment cut differences around a brand's generic body chart).
- Fabric stretch allowance drawn from 4 realistic apparel archetypes (grounded in Aldrich, *Metric Pattern Cutting for Women's Wear*): `0.5 cm` structured woven (25%), `1.5 cm` semi-fitted woven (35%), `3.0 cm` light-stretch knit/denim (25%), and `5.0 cm` high-stretch activewear (15%).

We measure the signed stretch-adjusted physical fit discrepancy `r_signed` (positive = too tight beyond stretch, negative = too loose beyond `0.5 * stretch`, zero = inside fabric comfort band) across 5 progressive information tiers:
1. **No measurements (Generic mode size):** MAE `6.008 cm`, variance `66.596 cm²`, size-error entropy `2.864 bits`.
2. **Height + Weight only (2 indirect proxies):** exact Bayes-optimal `E[B, W, H | Height, Weight]` — MAE `3.338 cm`, variance `22.916 cm²`, size-error entropy `1.91 bits`.
3. **1 direct body measurement (Natural Waist):** exact Bayes-optimal `E[B, W, H | Waist]` — MAE `3.101 cm`, variance `22.214 cm²` (`3.06%` variance reduction vs Height+Weight).
4. **3 direct body measurements (Bust + Waist + Hip):** matched directly to the brand's body chart — MAE `2.546 cm`, variance `14.1 cm²` (`38.47%` variance reduction vs Height+Weight; size-error entropy `1.061 bits`).
5. **3 body measurements + garment-specific ease & fabric stretch:** selects the exact product-specific optimal size — MAE `2.423 cm`, variance `12.674 cm²` (`44.69%` variance reduction, `27.41%` MAE reduction vs Height+Weight; `0.0 bits` size-selection uncertainty, with residual error solely from discrete size grading and split-size geometry).

---

## 4. Limitations

1. **Women's core size charts only:** The 59 verified retailer tables represent women's core straight/plus size charts; petite, tall, maternity, menswear, and footwear grading are outside this release.
2. **Body charts vs finished garment specs:** Most retailers publish body-measurement charts rather than finished garment measurements. Simulation 3 explicitly introduces a garment-level ease/stretch physics layer to quantify this gap, but exact style-level tolerances vary by silhouette.
3. **Range-chart midpoints:** Six brands (Boden, Uniqlo, Sézane, Aritzia, SKIMS, Nike) publish measurement ranges rather than single points; midpoints match `scripts/brand-converter/retailers.mjs` for consistency across Rendered Fits datasets.
4. **No causal return-rate projection:** Fit discrepancy in centimetres is an anatomical input risk, not a direct return-rate prediction. Merchant return rates also depend on price point, return fees, bracketing behaviour, and styling expectations.

---

## 5. Reproducibility

Run the exact 10,000,000-shopper simulation locally (PyTorch CUDA/MPS GPU or NumPy CPU):

```bash
uv run --with torch --with numpy --with pyarrow --with matplotlib --with nbformat \
  python scripts/simulations/anthropometric_monte_carlo.py --n 10000000 --seed 20261204
```

Or open the 1-click Google Colab GPU notebook: `https://www.renderedfits.com/open-data/notebooks/anthropometric-sizing-simulation-10m.ipynb`.
