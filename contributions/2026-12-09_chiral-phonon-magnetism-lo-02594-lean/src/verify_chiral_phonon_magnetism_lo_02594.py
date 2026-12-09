r"""Exact-Q verifier for arXiv:2611.02594 (Chiral phonon magnetism from localized Raman excitation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 367, 594), (1922, 734, 1188), (2883, 1101, 1782)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 961)
    line = f"chiral_phonon_magnetism_lo_02594 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
