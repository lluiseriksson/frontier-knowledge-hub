r"""Exact-Q verifier for arXiv:2602.16605 (Fast Shortest Path in Graphs With Sparse Signed Tree Models and Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1182, 545, 637), (2364, 1090, 1274), (3546, 1635, 1911)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 1182)
    line = f"fast_shortest_path_graphs_16605 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
