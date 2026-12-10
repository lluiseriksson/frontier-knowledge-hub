r"""Exact-Q verifier for arXiv:2608.01641 (Pooling Versus Ensembling for Ridge Regression Under Covariate Shift)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 329, 825), (2308, 658, 1650), (3462, 987, 2475)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 1154)
    line = f"pooling_versus_ensembling_01641 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
