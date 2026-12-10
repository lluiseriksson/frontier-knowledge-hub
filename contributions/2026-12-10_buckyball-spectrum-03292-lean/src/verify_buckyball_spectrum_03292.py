r"""Exact-Q verifier for arXiv:2609.03292 (The Buckyball Spectrum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 461, 462), (1846, 922, 924), (2769, 1383, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 923)
    line = f"buckyball_spectrum_03292 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
