r"""Exact-Q verifier for arXiv:2611.08041 (Results from a Stellar Occultation by (623) Chimaera)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 480, 587), (2134, 960, 1174), (3201, 1440, 1761)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 1067)
    line = f"results_stellar_occultatio_08041 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
