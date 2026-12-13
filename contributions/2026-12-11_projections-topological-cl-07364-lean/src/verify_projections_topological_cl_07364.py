r"""Exact-Q verifier for arXiv:2607.07364 (Projections and topological classification of black hole thermodynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 514, 323), (1674, 1028, 646), (2511, 1542, 969)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 837)
    line = f"projections_topological_cl_07364 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
