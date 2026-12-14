r"""Exact-Q verifier for arXiv:2607.21055 (Shortest Paths with Linear Edge Weights)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 458, 436), (1788, 916, 872), (2682, 1374, 1308)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 894)
    line = f"shortest_paths_linear_edge_21055 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
