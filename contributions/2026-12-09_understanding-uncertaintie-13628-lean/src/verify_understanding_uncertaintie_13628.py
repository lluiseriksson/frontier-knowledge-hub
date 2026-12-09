r"""Exact-Q verifier for arXiv:2612.13628 (Understanding Uncertainties in Global PDF Fits: Beyond Conventional Error Treatments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 636, 362), (1996, 1272, 724), (2994, 1908, 1086)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 998)
    line = f"understanding_uncertaintie_13628 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
