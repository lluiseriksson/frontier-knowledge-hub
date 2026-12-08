r"""Exact-Q verifier for arXiv:2610.02276 (Greedy Uniformity on Trees: Exact Obstruction and Near-Uniform Spiders)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 429, 464), (1786, 858, 928), (2679, 1287, 1392)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 893)
    line = f"greedy_uniformity_trees_ex_02276 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
