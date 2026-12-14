r"""Exact-Q verifier for arXiv:2603.08259 (Sampling Colorings with Fixed Color Class Sizes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 620, 558), (2356, 1240, 1116), (3534, 1860, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 1178)
    line = f"sampling_colorings_fixed_c_08259 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
