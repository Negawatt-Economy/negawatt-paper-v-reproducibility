#!/usr/bin/env python3
"""Paper V illustrative financial model: independent arithmetic reproducibility.

No third party Python packages. This program does not verify savings, issue NWT,
model observed NWT prices, or give investment advice.
"""
from __future__ import annotations
import csv
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
OUT = ROOT / "generated"


def annuity_factor(rate: float, years: int) -> float:
    if rate == 0:
        return float(years)
    return -math.expm1(-years * math.log1p(rate)) / rate


def npv(capital: float, annual_cash: float, rate: float, years: int) -> float:
    return -capital + annual_cash * annuity_factor(rate, years)


def irr(capital: float, annual_cash: float, years: int) -> float | None:
    if capital <= 0 or annual_cash <= 0:
        return None
    lo, hi = -0.999999, 1.0
    while npv(capital, annual_cash, hi, years) > 0:
        hi = 2 * hi + 1
        if hi > 10000:
            raise ValueError("IRR bracket not located")
    for _ in range(240):
        mid = (lo + hi) / 2
        if npv(capital, annual_cash, mid, years) > 0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def discounted_payback(capital: float, cash: float, rate: float) -> float | None:
    """Discrete year end payments, linearly interpolating the crossing year.

    An output beyond scenario lifetime is an EXTRAPOLATION, not achieved payback.
    """
    if not capital or cash <= 0:
        return None
    cumulative = 0.0
    for year in range(1, 1001):
        year_pv = cash / (1 + rate) ** year
        if cumulative + year_pv >= capital:
            return year - 1 + (capital - cumulative) / year_pv
        cumulative += year_pv
    return None


def close(name: str, actual: float, expected: float, tolerance: float) -> None:
    if not math.isfinite(actual) or abs(actual - expected) > tolerance:
        raise AssertionError(f"{name}: computed={actual}, source={expected}, tolerance={tolerance}")


def main() -> None:
    a = json.loads((DATA / "model_assumptions.json").read_text())
    summary = json.loads((DATA / "feasibility_summary.json").read_text())
    with (DATA / "feasibility_scenarios.csv").open(newline="") as handle:
        scenarios = list(csv.DictReader(handle))
    if len(scenarios) != 15:
        raise AssertionError("Expected the 15 recorded teaching scenarios")

    conservation_mwh = (a["baseline_kW_per_refrigeration_ton"] - a["target_kW_per_refrigeration_ton"]) * a["equivalent_refrigeration_tons"] * a["equivalent_full_load_hours_per_year"] / 1000
    cash_savings = a["annual_electricity_expenditure_reduction_AUD"] - a["annual_maintenance_and_savings_verification_AUD"]
    quantity = a["hypothetical_paid_NWT_per_year"]
    contract_price = a["illustrative_contract_price_AUD_per_NWT"]
    nwt_cost = a["additional_NWT_transaction_cost_AUD_per_year"]
    capital = a["initial_capital_AUD"]
    discount = a["project_discount_rate"]
    term = a["project_term_years"]
    a_factor = annuity_factor(discount, term)
    b_npv = npv(capital, cash_savings, discount, term)
    c_cash = cash_savings + quantity * contract_price - nwt_cost
    c_npv = npv(capital, c_cash, discount, term)
    threshold = (capital / a_factor - cash_savings + nwt_cost) / quantity
    loan = capital * a["debt_illustration_loan_to_capital_ratio"]
    loan_interest = a["debt_illustration_interest_rate"]
    debt_payment = loan / annuity_factor(loan_interest, a["debt_illustration_term_years"])

    checks = [
        ("energy_mwh", conservation_mwh, summary["energy_mwh"], 1e-8),
        ("average_kw", 1000 * conservation_mwh / a["equivalent_full_load_hours_per_year"], summary["average_kw"], 1e-8),
        ("annuity_factor", a_factor, summary["annuity_factor_10pct_10y"], 1e-9),
        ("npv_B", b_npv, summary["npv_B"], 1e-5),
        ("npv_C", c_npv, summary["npv_C"], 1e-5),
        ("Pstar", threshold, summary["Pstar"], 1e-8),
        ("annual_net_shortfall", capital / a_factor - cash_savings, summary["annual_net_shortfall"], 1e-6),
        ("pv_gross_72k", quantity * contract_price * a_factor, summary["pv_gross_72k"], 1e-6),
        ("implied_tariff", 1000 * a["annual_electricity_expenditure_reduction_AUD"] / (conservation_mwh * 1000), summary["implied_tariff_aud_per_mwh"], 1e-8),
        ("debt", loan, summary["debt"], 1e-8),
        ("debt_payment", debt_payment, summary["debt_payment"], 1e-6),
        ("dscr_B", cash_savings / debt_payment, summary["dscr_B"], 1e-8),
        ("dscr_C", c_cash / debt_payment, summary["dscr_C"], 1e-8),
        ("irr_B", irr(capital, cash_savings, term), summary["irr_B"], 1e-8),
        ("irr_C", irr(capital, c_cash, term), summary["irr_C"], 1e-8),
        ("irr_C_7y", irr(capital, c_cash, 7), summary["irr_C_7y"], 1e-8),
        ("simple_payback_B", capital / cash_savings, summary["simple_payback_B"], 1e-8),
        ("simple_payback_C", capital / c_cash, summary["simple_payback_C"], 1e-8),
        ("discounted_payback_B", discounted_payback(capital, cash_savings, discount), summary["discounted_payback_B"], 1e-8),
        ("discounted_payback_C", discounted_payback(capital, c_cash, discount), summary["discounted_payback_C"], 1e-8),
        ("npv_at_52_45", npv(capital, cash_savings + 1200 * 52.45 - nwt_cost, discount, term), summary["npv_at_52_45"], 0.0001),
        ("npv_at_52_46", npv(capital, cash_savings + 1200 * 52.46 - nwt_cost, discount, term), summary["npv_at_52_46"], 0.0001),
    ]
    for name, calculated, source, tolerance in checks:
        close(name, calculated, float(source), tolerance)
    assert round(math.ceil(threshold * 100) / 100, 2) == float(summary["clearing_whole_cent_price"])
    assert discounted_payback(capital, cash_savings, discount) > term, "Savings only case has no discounted payback within model life"

    calculated_rows = []
    for row in scenarios:
        investment = float(row["capital_AUD"])
        saving = float(row["annual_saving_AUD"])
        paid = float(row["annual_paid_NWT"])
        price = float(row["contract_price_AUD_per_NWT"])
        extra = float(row["additional_NWT_cost_AUD_per_year"])
        net_nwt = paid * price - extra
        annual_cash = saving + net_nwt
        r = float(row["project_discount_rate"])
        years = int(row["years"])
        check_npv = npv(investment, annual_cash, r, years)
        check_irr = irr(investment, annual_cash, years)
        tag = row["scenario"]
        close(tag + " NWT net", net_nwt, float(row["annual_NWT_net_AUD"]), 1e-5)
        close(tag + " cash", annual_cash, float(row["annual_net_cash_AUD"]), 1e-5)
        close(tag + " NPV", check_npv, float(row["project_NPV_AUD"]), 1e-4)
        if row["project_IRR"].strip():
            close(tag + " IRR", check_irr, float(row["project_IRR"]), 1e-8)
        elif check_irr is not None:
            raise AssertionError(f"{tag}: unexpected calculated IRR")
        calculated_rows.append({"scenario": tag, "net_cash_AUD": annual_cash, "NPV_AUD": check_npv, "IRR": check_irr})

    OUT.mkdir(exist_ok=True)
    (OUT / "reproduced_scenario_results.json").write_text(json.dumps(calculated_rows, indent=2) + "\n")
    print(f"PASS: {len(scenarios)} of {len(scenarios)} scenarios, {len(checks)} summary metrics, and threshold/debt tests")
    print(f"Annual energy difference (UNVERIFIED): {conservation_mwh:,.1f} MWh")
    print(f"Case B NPV: AUD {b_npv:,.2f}; hypothetical Case C NPV: AUD {c_npv:,.2f}")
    print(f"Hypothetical threshold: AUD {threshold:.8f} per paid NWT")
    print("Case B discounted payback is beyond the 10 year teaching horizon")


if __name__ == "__main__":
    main()
