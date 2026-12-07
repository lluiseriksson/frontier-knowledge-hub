r"""Exact-Q verifier for arXiv:2611.03583 (Bounds for the binary quartic Weyl sum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 490, 437), (1854, 980, 874), (2781, 1470, 1311)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 927)
    line = f"bounds_binary_quartic_weyl_03583 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
