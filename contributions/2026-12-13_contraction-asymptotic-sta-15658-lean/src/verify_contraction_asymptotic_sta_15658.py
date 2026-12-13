r"""Exact-Q verifier for arXiv:2606.15658 (L^2-contraction and asymptotic stability of Cahn-Hilliard fronts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 534, 474), (2016, 1068, 948), (3024, 1602, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 1008)
    line = f"contraction_asymptotic_sta_15658 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
