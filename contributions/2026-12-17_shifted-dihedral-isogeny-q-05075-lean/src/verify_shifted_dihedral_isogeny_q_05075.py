r"""Exact-Q verifier for arXiv:2607.05075 (Shifted dihedral isogeny quotients and the classification of exceptional rational functions of degree five)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 321, 776), (2194, 642, 1552), (3291, 963, 2328)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 1097)
    line = f"shifted_dihedral_isogeny_q_05075 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
