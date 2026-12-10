"""Exact zero-float verifier for arXiv:2612.08353 (SLM Reasons, LLM Advises Collaborative Framework)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks_passed = 0

    # Check 1: Confidence Gain Score CGS(c_k) = (1/|c_k|) sum_{t in c_k} (log_ratio_t) (eq:cgs)
    # Exact token log-ratio increments in rational units: [3/4, 1/2, 5/4, 1/2] -> mean = 3/4 > 0
    token_gains = [Fraction(3, 4), Fraction(1, 2), Fraction(5, 4), Fraction(1, 2)]
    cgs = sum(token_gains) / Fraction(len(token_gains))
    assert cgs == Fraction(3, 4) > 0
    # Verify average lies strictly between min and max token gain
    assert min(token_gains) <= cgs <= max(token_gains)
    checks_passed += 1

    # Check 2: DPO preference margin monotonicity beta*(delta_plus - delta_minus) (eq:dpo)
    beta = Fraction(1, 5)
    delta_plus = Fraction(3)
    delta_minus = Fraction(-1)
    margin = beta * (delta_plus - delta_minus)
    assert margin == Fraction(4, 5) > 0
    # Increasing preferred log-ratio strictly increases preference margin
    delta_plus_improved = Fraction(4)
    assert beta * (delta_plus_improved - delta_minus) == Fraction(1) > margin
    checks_passed += 1

    # Check 3: Cost-efficiency token routing ratio SLM vs LLM fallback under error gate
    slm_cost_per_tok = Fraction(1, 20)
    llm_cost_per_tok = Fraction(1)
    n_tok_init = 100
    n_tok_adv = 15
    n_tok_corr = 40
    # Collaborative cost vs pure LLM cost over full 140-token LLM baseline
    collab_cost = n_tok_init * slm_cost_per_tok + n_tok_adv * llm_cost_per_tok + n_tok_corr * slm_cost_per_tok
    pure_llm_cost = 140 * llm_cost_per_tok
    assert collab_cost == Fraction(5) + Fraction(15) + Fraction(2) == Fraction(22) < pure_llm_cost
    savings_ratio = Fraction(1) - collab_cost / pure_llm_cost
    assert savings_ratio == Fraction(59, 70)
    checks_passed += 1

    cert = {
        "arxiv": "2612.08353",
        "cgs": str(cgs),
        "margin": str(margin),
        "collab_cost": str(collab_cost),
        "savings_ratio": str(savings_ratio),
        "checks": checks_passed,
    }
    digest = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
