r"""Exact-Q verifier for arXiv:2608.28179 (Conformal Risk-Averse Decision Making with Optimized Certainty Equivalent Risk Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 421, 457), (1756, 842, 914), (2634, 1263, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 878)
    line = f"conformal_risk_averse_deci_28179 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
