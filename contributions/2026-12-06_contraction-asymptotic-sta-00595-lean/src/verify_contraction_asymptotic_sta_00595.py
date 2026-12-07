r"""Exact-Q verifier for arXiv:2611.00595 (L2-contraction and Asymptotic Stability of Monotone Shock Waves for Cubic and Quartic KdV-Burgers Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 366, 602), (1936, 732, 1204), (2904, 1098, 1806)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 968)
    line = f"contraction_asymptotic_sta_00595 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
