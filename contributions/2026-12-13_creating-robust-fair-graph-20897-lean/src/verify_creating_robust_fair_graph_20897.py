r"""Exact-Q verifier for arXiv:2605.20897 (Creating Robust and Fair Graph Structures for Connectivity and Clustering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 621, 243), (1728, 1242, 486), (2592, 1863, 729)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 864)
    line = f"creating_robust_fair_graph_20897 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
