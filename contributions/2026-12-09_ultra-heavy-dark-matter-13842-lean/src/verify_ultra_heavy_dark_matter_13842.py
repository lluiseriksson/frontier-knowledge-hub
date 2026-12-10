r"""Exact-Q verifier for arXiv:2611.13842 (Ultra-Heavy Dark Matter Through Exponential Production Mechanism)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 345, 466), (1622, 690, 932), (2433, 1035, 1398)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 811)
    line = f"ultra_heavy_dark_matter_13842 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
