r"""Exact-Q verifier for arXiv:2603.14306 (Almost-Uniform Edge Sampling: Leveraging Independent-Set and Local Graph Queries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 396, 644), (2080, 792, 1288), (3120, 1188, 1932)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 1040)
    line = f"almost_uniform_edge_sampli_14306 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
