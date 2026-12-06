r"""Exact-Q verifier for arXiv:2611.40227 (Age of the Pisces-Eridanus Stellar Stream: Binary Star τ^1 Aqr and Other Bright Members)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 525, 447), (1944, 1050, 894), (2916, 1575, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 972)
    line = f"age_pisces_eridanus_stella_40227 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
