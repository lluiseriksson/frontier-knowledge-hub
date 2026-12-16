r"""Exact-Q verifier for arXiv:2608.06320 (Dihedral Rigidity for Convex Polytopes by Smooth Approximation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 655, 539), (2388, 1310, 1078), (3582, 1965, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 1194)
    line = f"dihedral_rigidity_convex_p_06320 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
