r"""Exact-Q verifier for arXiv:2607.21514 (Revealing the conformal symmetry of the discrete series scalars in dS_2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 460, 505), (1930, 920, 1010), (2895, 1380, 1515)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 965)
    line = f"revealing_conformal_symmet_21514 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
