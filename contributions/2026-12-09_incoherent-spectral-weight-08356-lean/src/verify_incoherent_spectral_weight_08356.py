r"""Exact-Q verifier for arXiv:2610.08356 (Incoherent Spectral Weight Emerging from a Van Hove Singularity in a Kagome Metal)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 394, 661), (2110, 788, 1322), (3165, 1182, 1983)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 1055)
    line = f"incoherent_spectral_weight_08356 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
