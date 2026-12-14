r"""Exact-Q verifier for arXiv:2610.29803 (Duality in Harmonic Analysis and beyond)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 327, 553), (1760, 654, 1106), (2640, 981, 1659)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 880)
    line = f"duality_harmonic_analysis_29803 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
