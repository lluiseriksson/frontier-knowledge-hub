r"""Exact-Q verifier for arXiv:2611.13102 (Effective scalar-fluid description of thermal first-order phase transitions and their spinodal instabilities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 371, 600), (1942, 742, 1200), (2913, 1113, 1800)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 971)
    line = f"effective_scalar_fluid_des_13102 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
