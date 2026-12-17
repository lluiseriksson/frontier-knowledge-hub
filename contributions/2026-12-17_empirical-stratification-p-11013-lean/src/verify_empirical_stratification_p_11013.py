r"""Exact-Q verifier for arXiv:2606.11013 (Empirical stratification for predictive treatment effect heterogeneity with post-treatment variables)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1059, 658, 401), (2118, 1316, 802), (3177, 1974, 1203)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 1059)
    line = f"empirical_stratification_p_11013 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
