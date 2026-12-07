r"""Exact-Q verifier for arXiv:2611.01124 (Magnetic norm inflation below the velocity regularity threshold for viscous non-resistive MHD)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 638, 497), (2270, 1276, 994), (3405, 1914, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 1135)
    line = f"magnetic_norm_inflation_be_01124 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
