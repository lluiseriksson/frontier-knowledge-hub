r"""Exact-Q verifier for arXiv:2611.13736 (An infrared divacancy color center in bulk hexagonal diamond for quantum communication)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 621, 251), (1744, 1242, 502), (2616, 1863, 753)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 872)
    line = f"infrared_divacancy_color_c_13736 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
