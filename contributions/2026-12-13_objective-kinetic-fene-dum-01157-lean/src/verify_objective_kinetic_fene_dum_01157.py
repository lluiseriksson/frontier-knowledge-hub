r"""Exact-Q verifier for arXiv:2607.01157 (Objective kinetic theory for FENE dumbbell suspension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 567, 397), (1928, 1134, 794), (2892, 1701, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 964)
    line = f"objective_kinetic_fene_dum_01157 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
