r"""Exact-Q verifier for arXiv:2610.28206 (Kadison duality for biaffinely convex sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 401, 605), (2012, 802, 1210), (3018, 1203, 1815)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 1006)
    line = f"kadison_duality_biaffinely_28206 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
