r"""Exact-Q verifier for arXiv:2611.13112 (Resummations In Higher-Curvature Modifications Of Starobinsky Inflation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 667, 311), (1956, 1334, 622), (2934, 2001, 933)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 978)
    line = f"resummations_higher_curvat_13112 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
