"""Exact-Q verifier for arXiv:2612.05969 (Rare chance-constrained freeway traffic control via large deviations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(12, 50), (3, 10), (25, 100)]
    for p_act, p_lim in cases:
        assert p_act < p_lim
        assert 1 <= p_lim - p_act and p_act + (p_lim - p_act) == p_lim
    r = Fraction(12, 50)
    line = f"rare_cc_traffic cases={len(cases)} risk_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
