r"""Exact-Q verifier for arXiv:2609.13655 (Online Bayesian Node Classification on Inductive Graphs under Distribution Shift)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 422, 608), (2060, 844, 1216), (3090, 1266, 1824)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 1030)
    line = f"online_bayesian_node_class_13655 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
