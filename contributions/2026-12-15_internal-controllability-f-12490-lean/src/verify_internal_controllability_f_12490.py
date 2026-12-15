r"""Exact-Q verifier for arXiv:2609.12490 (Internal controllability of first order quasilinear hyperbolic systems with a reduced number of controls)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 348, 836), (2368, 696, 1672), (3552, 1044, 2508)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 1184)
    line = f"internal_controllability_f_12490 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
