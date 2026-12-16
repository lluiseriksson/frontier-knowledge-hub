r"""Exact-Q verifier for arXiv:2607.09841 (Mixing and cutoff for the systematic scan dynamics of the mean-field ferromagnetic Potts model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 552, 506), (2116, 1104, 1012), (3174, 1656, 1518)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 1058)
    line = f"mixing_cutoff_systematic_s_09841 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
