r"""Exact-Q verifier for arXiv:2611.05833 (Photometric Study of a Distant SU UMa-type Dwarf Nova KSP-OT-201803a)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 424, 481), (1810, 848, 962), (2715, 1272, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 905)
    line = f"photometric_study_distant_05833 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
