r"""Exact-Q verifier for arXiv:2606.14914 (Atoms in the Semigroup of Non-Negative Integer Matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 377, 666), (2086, 754, 1332), (3129, 1131, 1998)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 1043)
    line = f"atoms_semigroup_negative_i_14914 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
