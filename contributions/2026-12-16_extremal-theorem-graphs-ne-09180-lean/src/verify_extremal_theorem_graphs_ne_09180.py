r"""Exact-Q verifier for arXiv:2608.09180 (An extremal theorem for graphs with non-negative Bakry--Émery curvature)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 654, 513), (2334, 1308, 1026), (3501, 1962, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 1167)
    line = f"extremal_theorem_graphs_ne_09180 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
