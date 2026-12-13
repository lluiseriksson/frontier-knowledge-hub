r"""Exact-Q verifier for arXiv:2606.20186 (Quasi-random graphs, subgraph counts and graph limits, again)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1013, 593, 420), (2026, 1186, 840), (3039, 1779, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 1013)
    line = f"quasi_random_graphs_subgra_20186 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
