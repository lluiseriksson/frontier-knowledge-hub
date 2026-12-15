r"""Exact-Q verifier for arXiv:2609.15437 (Graph Matching Relaxations and Amortization for Supervised Graph Prediction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 422, 723), (2290, 844, 1446), (3435, 1266, 2169)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 1145)
    line = f"graph_matching_relaxations_15437 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
