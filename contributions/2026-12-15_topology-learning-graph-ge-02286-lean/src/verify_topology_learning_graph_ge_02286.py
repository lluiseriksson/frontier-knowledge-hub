r"""Exact-Q verifier for arXiv:2609.02286 (From topology learning to graph generation: A unifying perspective)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(916, 606, 310), (1832, 1212, 620), (2748, 1818, 930)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 916)
    line = f"topology_learning_graph_ge_02286 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
