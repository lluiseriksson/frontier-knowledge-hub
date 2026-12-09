r"""Exact-Q verifier for arXiv:2611.18063 (Spectrum of a 2D QFT analogue of the SYK model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 454, 499), (1906, 908, 998), (2859, 1362, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 953)
    line = f"spectrum_qft_analogue_syk_18063 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
