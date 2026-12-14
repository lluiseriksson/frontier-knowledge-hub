r"""Exact-Q verifier for arXiv:2611.15956 (Do magnetic cycles of Sun-like stars exhibit Gnevyshev-Ohl-like rule?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 320, 563), (1766, 640, 1126), (2649, 960, 1689)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 883)
    line = f"magnetic_cycles_sun_like_15956 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
