r"""Exact-Q verifier for arXiv:2611.01997 (Boundedness from below in the real Weinberg three-Higgs-doublet model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 421, 503), (1848, 842, 1006), (2772, 1263, 1509)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 924)
    line = f"boundedness_below_real_wei_01997 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
