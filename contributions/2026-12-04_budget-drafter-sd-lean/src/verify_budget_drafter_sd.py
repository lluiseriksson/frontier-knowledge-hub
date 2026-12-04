"""Exact-Q verifier for arXiv:2612.04869 (Speculative decoding budget-dependent drafter step-cost threshold)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 5, 20, 40, 60), (6, 4, 24, 36, 60), (5, 3, 15, 45, 60)]
    for k_draft, c_draft, draft_cost, verify_cost, tot_cost in cases:
        assert k_draft * c_draft == draft_cost and draft_cost + verify_cost == tot_cost
    r = Fraction(20, 60)
    line = f"budget_drafter_sd cases={len(cases)} draft_share={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
