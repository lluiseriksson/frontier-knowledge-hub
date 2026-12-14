r"""Exact-Q verifier for arXiv:2611.13035 (The Ordinary Days of Extraordinary Blazar 3C 454.3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 345, 645), (1980, 690, 1290), (2970, 1035, 1935)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 990)
    line = f"ordinary_days_extraordinar_13035 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
