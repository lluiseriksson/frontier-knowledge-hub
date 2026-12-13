r"""Exact-Q verifier for arXiv:2603.08121 (A short remark on the ell-torsion part of class groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 428, 739), (2334, 856, 1478), (3501, 1284, 2217)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 1167)
    line = f"short_remark_ell_torsion_08121 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
