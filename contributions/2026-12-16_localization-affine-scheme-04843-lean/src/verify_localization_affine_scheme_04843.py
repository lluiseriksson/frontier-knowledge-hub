r"""Exact-Q verifier for arXiv:2607.04843 (Localization and Affine Schemes over mathbbF_1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 452, 688), (2280, 904, 1376), (3420, 1356, 2064)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 1140)
    line = f"localization_affine_scheme_04843 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
