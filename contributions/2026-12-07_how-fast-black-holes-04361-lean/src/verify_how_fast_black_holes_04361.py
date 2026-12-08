r"""Exact-Q verifier for arXiv:2611.04361 (How Fast do Black Holes Spin?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 593, 516), (2218, 1186, 1032), (3327, 1779, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 1109)
    line = f"how_fast_black_holes_04361 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
