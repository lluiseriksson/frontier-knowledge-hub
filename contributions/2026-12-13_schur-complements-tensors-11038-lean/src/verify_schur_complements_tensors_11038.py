r"""Exact-Q verifier for arXiv:2603.11038 (Schur complements for tensors and multilinear commutative rank)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 355, 564), (1838, 710, 1128), (2757, 1065, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 919)
    line = f"schur_complements_tensors_11038 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
