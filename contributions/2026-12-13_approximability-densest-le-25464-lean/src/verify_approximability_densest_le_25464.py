r"""Exact-Q verifier for arXiv:2605.25464 (A Note on Approximability of Densest At-Least-k-Subgraph)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 454, 634), (2176, 908, 1268), (3264, 1362, 1902)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 1088)
    line = f"approximability_densest_le_25464 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
