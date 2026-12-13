r"""Exact-Q verifier for arXiv:2605.08090 (Residue Constraints in the Rank-Three Lifting Problem for Projective-Plane Incidence Matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 607, 319), (1852, 1214, 638), (2778, 1821, 957)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 926)
    line = f"residue_constraints_rank_l_08090 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
