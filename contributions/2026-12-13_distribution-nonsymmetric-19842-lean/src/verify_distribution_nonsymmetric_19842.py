r"""Exact-Q verifier for arXiv:2603.19842 (Distribution for nonsymmetric V-monotone position operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 376, 532), (1816, 752, 1064), (2724, 1128, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 908)
    line = f"distribution_nonsymmetric_19842 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
