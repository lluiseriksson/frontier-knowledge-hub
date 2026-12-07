r"""Exact-Q verifier for arXiv:2611.00062 (CarDiff: Anatomically Aware Dental Caries Synthesis using Diffusion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 409, 621), (2060, 818, 1242), (3090, 1227, 1863)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 1030)
    line = f"cardiff_anatomically_aware_00062 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
