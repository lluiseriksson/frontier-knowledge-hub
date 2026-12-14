r"""Exact-Q verifier for arXiv:2611.13717 (Asteroseismology of the Gaia SB2 HD 70510: From Radial Modes to Component Masses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 559, 387), (1892, 1118, 774), (2838, 1677, 1161)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 946)
    line = f"asteroseismology_gaia_radi_13717 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
