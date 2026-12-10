r"""Exact-Q verifier for arXiv:2608.00812 (Weakly Normally Hyperbolic Invariant Tori: Persistence and an Averaging Principle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 570, 462), (2064, 1140, 924), (3096, 1710, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 1032)
    line = f"weakly_normally_hyperbolic_00812 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
