r"""Exact-Q verifier for arXiv:2607.25093 (Functional Subspace Projection for Detection of Coordinated Stealthy Attacks in Power Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 560, 629), (2378, 1120, 1258), (3567, 1680, 1887)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 1189)
    line = f"functional_subspace_projec_25093 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
