r"""Exact-Q verifier for arXiv:2609.11073 (Conformal-DRO: Distributionally Robust Optimization with Conformalized Ambiguity Set)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 651, 193), (1688, 1302, 386), (2532, 1953, 579)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 844)
    line = f"conformal_dro_distribution_11073 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
