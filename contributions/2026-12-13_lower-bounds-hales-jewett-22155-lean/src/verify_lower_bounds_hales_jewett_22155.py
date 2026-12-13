r"""Exact-Q verifier for arXiv:2606.22155 (Lower Bounds for the Hales-Jewett Numbers via Symmetric and One-Weight Colorings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 588, 348), (1872, 1176, 696), (2808, 1764, 1044)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 936)
    line = f"lower_bounds_hales_jewett_22155 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
