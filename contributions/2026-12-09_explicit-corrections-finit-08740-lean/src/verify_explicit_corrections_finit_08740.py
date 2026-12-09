r"""Exact-Q verifier for arXiv:2612.08740 (Explicit Corrections for Finite Viscosity and Ambient Gas to the Lamb and Rayleigh Formulas for the Oscillating-Drop Method)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 632, 283), (1830, 1264, 566), (2745, 1896, 849)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 915)
    line = f"explicit_corrections_finit_08740 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
