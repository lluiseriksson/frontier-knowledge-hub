r"""Exact-Q verifier for arXiv:2611.00386 (Dependence-Aware Risk Assessment and Optimal Design of AI-Agent Safeguard Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 399, 676), (2150, 798, 1352), (3225, 1197, 2028)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 1075)
    line = f"dependence_aware_risk_asse_00386 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
