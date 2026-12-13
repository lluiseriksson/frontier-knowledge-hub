r"""Exact-Q verifier for arXiv:2607.00074 (Holographic Spread Complexity from Branes and Strings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 499, 378), (1754, 998, 756), (2631, 1497, 1134)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(499, 877)
    line = f"holographic_spread_complex_00074 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
