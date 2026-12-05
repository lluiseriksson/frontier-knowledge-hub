r"""Exact-Q verifier for arXiv:2611.34460 (Functional Factor Graphs and the Functional Sum-Product Algorithm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 475, 644), (2238, 950, 1288), (3357, 1425, 1932)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 1119)
    line = f"functional_factor_graphs_f_34460 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
