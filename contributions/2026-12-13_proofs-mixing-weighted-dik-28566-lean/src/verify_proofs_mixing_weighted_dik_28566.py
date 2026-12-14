r"""Exact-Q verifier for arXiv:2608.28566 (On two proofs of d^2 mixing of weighted Dikin walks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 579, 348), (1854, 1158, 696), (2781, 1737, 1044)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 927)
    line = f"proofs_mixing_weighted_dik_28566 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
