# Paper V: Illustrative reproducibility materials

**Author:** Nigel Grier  
**Manuscript:** *Conservation as Economic Production: Positive Deviance, Distributed Value, the Three Gaps, and the Institutional Foundations of the Negawatt Economy* (Paper V, Revision 12)  
**Status:** Public repository, independently checked, with approved open licences. Version 1.0.0 was released before Zenodo integration; Version 1.0.1 is a documentation and archival metadata revision. Zenodo DOI pending.

## Purpose and scope

These materials reproduce the **illustrative financial and cooling arithmetic** discussed in Section 7 of Paper V. They support critical review of the assumptions and financial sensitivities. This is a conceptual study, and these records are **not** primary observations, metered site data, an empirical sample, offers to purchase NWT, or a verified Proof of Conservation determination.

The hypothetical cooling plant changes from 0.85 to 0.55 kW per refrigeration ton at a constant 1,000 RT for 4,000 equivalent full load hours. This implies a reduction of 1,200 MWh a year *before* verification, adjustment, persistence, leakage, and eligibility. One Negawatt (NWT) is defined as a digital asset representing 1 MWh of independently verified avoided energy use. The example **does not establish that 1,200 NWT would be issued**.

The financial model assumes an initial investment of AUD 1.8 million, AUD 270,000 annual electricity expenditure reduction, AUD 30,000 annual maintenance and savings verification, and a ten year project horizon at a 10 per cent project discount rate. A separate **hypothetical**, unsigned conservation contract pays AUD 60 for each of 1,200 assumed eligible NWT annually, subject to AUD 10,000 of additional annual costs. No buyer, price, or contract was observed. Cash flows and rates use the assumptions in the paper; omitted real world taxes, risk, financing and other factors would require separate assessment.

## Contents

- `data/model_assumptions.json` contains the input assumptions from the manuscript.
- `data/feasibility_scenarios.csv` is the detailed manuscript scenario table (15 cases including sensitivities). It includes inputs, recorded NPV, and recorded IRR.
- `data/feasibility_summary.json` is the author supplied numerical summary, retained without alteration.
- `scripts/reproduce.py` independently recalculates all scenario cash flows, NPV, IRR, the hurdle threshold, debt illustration, and payback values using only Python's standard library.
- `source_records/` preserves the two exact author supplied feasibility files for provenance. Its CSV is a **rounded and differently structured original summary**; see the reconciliation below.
- `generated/` contains outputs from the independent script.
- `qa/` contains the result of the local verification and input file checksums.

The author's `build_rev12.py` and `draw_figures.py` are **document production scripts**, rather than the source of the financial calculations. They are retained separately in the private manuscript production archive, and are intentionally excluded from this public research data supplement. The uploaded document build script hardcodes the earlier 46 footnotes, so it should **not** be run against the updated manuscript with 51 footnotes.

## Reproduce

From the root of this folder, run:

```sh
python3 scripts/reproduce.py
```

The program checks the model calculations and writes `generated/reproduced_scenario_results.json`. No external dependencies or downloads are required.

## Reconciliation of the two scenario CSVs

The recovered `source_records/feasibility_scenarios.csv` has 15 rows of *rounded outputs and payback values*. The later `data/feasibility_scenarios.csv`, found alongside the final author proof, also has 15 matching scenarios but exposes capital, operating savings, annual paid quantity, price, additional cost, NPV, and IRR at greater precision. The ordering and column structure differ. Both are preserved. The detailed manuscript CSV is the preferred reproduction input, and it is **not a replacement of the supplied original**.

## Limits on use and interpretation

- Case A is a zero incremental cost reference, not an investment yielding an IRR.
- Case B (savings only) has no discounted payback **within the ten year modelled life**. A payback figure beyond ten years is an explicitly out of horizon extrapolation.
- Case C and NWT price sensitivities are hypothetical, not evidence of willingness to pay or market clearing.
- The project NPV is unlevered. Debt service coverage is an illustrative separate calculation, not equity valuation or evidence of financing eligibility.
- A case price above the zero NPV threshold is a financial condition under the assumed contract and terms, not a guarantee of project viability.
- These records do not support issuance, transfer, or certification of any NWT.

## Publication and citation

Version 1.0.0 was publicly released on GitHub before Zenodo integration. Version 1.0.1 is prepared for automated archival in Zenodo; the original release is retained unchanged. The numerical inputs, calculation code, results, and verification records are unchanged. Once the archive is publicly available and checked, replace the placeholder in the manuscript with the assigned version DOI and release version. The separate formal **Proof of Conservation Protocol** will be published directly to Zenodo, with its own DOI.

## Licences

The Python calculation code under `scripts/` and the verification workflow under `.github/workflows/` are available under the **MIT Licence** (`LICENSE-CODE.md`). The illustrative input data, original source records, generated numerical results, and written documentation are available under **Creative Commons Attribution 4.0 International (CC BY 4.0)** (`LICENSE-DATA.md`). See `LICENSE.md` for the complete allocation and attribution guidance. These permissions concern the reproducibility materials only, and do not grant rights to independently issue or verify Negawatt (NWT) digital assets, use the Proof of Conservation Protocol as a certification standard, or imply endorsement by the author.

**Version 1.0.1 preparation:** publication of the revised GitHub release and Zenodo DOI verification remain pending. See `PUBLICATION_CHECKLIST.md` for the controlled publication sequence.
