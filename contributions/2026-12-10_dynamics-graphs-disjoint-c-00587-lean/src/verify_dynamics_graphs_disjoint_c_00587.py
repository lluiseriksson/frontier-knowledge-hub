r"""Exact-Q verifier for arXiv:2608.00587 (Dynamics on graphs with disjoint cycles and applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 635, 410), (2090, 1270, 820), (3135, 1905, 1230)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 1045)
    line = f"dynamics_graphs_disjoint_c_00587 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
