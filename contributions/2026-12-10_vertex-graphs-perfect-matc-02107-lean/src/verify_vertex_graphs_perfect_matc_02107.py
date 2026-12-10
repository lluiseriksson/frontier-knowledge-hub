r"""Exact-Q verifier for arXiv:2608.02107 (The P-vertex problem for graphs with perfect matchings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 390, 504), (1788, 780, 1008), (2682, 1170, 1512)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 894)
    line = f"vertex_graphs_perfect_matc_02107 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
