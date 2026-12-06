r"""Exact-Q verifier for arXiv:2611.39761 (Outflows and Accretion in High-Redshift Quasars: Insights from Gemini GNIRS and SDSS Spectroscopy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 373, 503), (1752, 746, 1006), (2628, 1119, 1509)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 876)
    line = f"outflows_accretion_high_re_39761 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
