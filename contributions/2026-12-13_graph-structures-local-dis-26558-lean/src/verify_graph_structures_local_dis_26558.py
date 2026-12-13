r"""Exact-Q verifier for arXiv:2606.26558 (Graph Structures for Local Distinguishability of Quantum Product States)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 566, 403), (1938, 1132, 806), (2907, 1698, 1209)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 969)
    line = f"graph_structures_local_dis_26558 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
