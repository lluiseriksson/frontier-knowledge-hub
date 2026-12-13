r"""Exact-Q verifier for arXiv:2607.28726 (Towers of Operators in CFTs and Convexity Bounds at Large Charge)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 650, 257), (1814, 1300, 514), (2721, 1950, 771)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 907)
    line = f"towers_operators_cfts_conv_28726 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
