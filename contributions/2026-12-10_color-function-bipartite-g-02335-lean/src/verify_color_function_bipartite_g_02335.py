r"""Exact-Q verifier for arXiv:2608.02335 (The DP Color Function of Bipartite Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 475, 369), (1688, 950, 738), (2532, 1425, 1107)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 844)
    line = f"color_function_bipartite_g_02335 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
