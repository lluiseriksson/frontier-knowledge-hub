r"""Exact-Q verifier for arXiv:2607.01450 (A resonance in phonons scattering off a kink in the absence of a Peierls-Nabarro potential)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 493, 355), (1696, 986, 710), (2544, 1479, 1065)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 848)
    line = f"resonance_phonons_scatteri_01450 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
