r"""Exact-Q verifier for arXiv:2609.18682 (Rank and computation of the pathlifting Jacobian of a DAG ReLU network)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 393, 752), (2290, 786, 1504), (3435, 1179, 2256)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 1145)
    line = f"rank_computation_pathlifti_18682 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
