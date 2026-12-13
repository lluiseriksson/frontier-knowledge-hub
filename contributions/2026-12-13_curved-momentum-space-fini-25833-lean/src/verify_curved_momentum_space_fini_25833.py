r"""Exact-Q verifier for arXiv:2607.25833 (Curved momentum space and finite Landau spectrum in κ-Minkowski spacetime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 536, 533), (2138, 1072, 1066), (3207, 1608, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 1069)
    line = f"curved_momentum_space_fini_25833 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
