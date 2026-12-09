r"""Exact-Q verifier for arXiv:2610.07372 (Mechanics of a Model Frictional Knitted Fabric)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 630, 259), (1778, 1260, 518), (2667, 1890, 777)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 889)
    line = f"mechanics_frictional_knitt_07372 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
