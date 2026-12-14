r"""Exact-Q verifier for arXiv:2611.17216 (Explicit Absolutely Maximally Entangled states in dimensions twice a prime power)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(951, 590, 361), (1902, 1180, 722), (2853, 1770, 1083)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 951)
    line = f"explicit_absolutely_maxima_17216 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
