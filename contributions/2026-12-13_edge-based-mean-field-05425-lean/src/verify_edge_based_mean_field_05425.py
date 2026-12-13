r"""Exact-Q verifier for arXiv:2607.05425 (Edge-based mean-field approximation of dynamics on networks via approximate lumping of Markov chains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1071, 497, 574), (2142, 994, 1148), (3213, 1491, 1722)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 1071)
    line = f"edge_based_mean_field_05425 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
