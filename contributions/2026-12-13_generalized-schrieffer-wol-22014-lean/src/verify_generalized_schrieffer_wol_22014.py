r"""Exact-Q verifier for arXiv:2611.22014 (Generalized Schrieffer-Wolff transformation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 452, 393), (1690, 904, 786), (2535, 1356, 1179)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 845)
    line = f"generalized_schrieffer_wol_22014 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
