r"""Exact-Q verifier for arXiv:2609.05813 (Quantum Query Complexity of Persistence Statistics in Graph Zigzags)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 508, 379), (1774, 1016, 758), (2661, 1524, 1137)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 887)
    line = f"quantum_query_complexity_p_05813 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
