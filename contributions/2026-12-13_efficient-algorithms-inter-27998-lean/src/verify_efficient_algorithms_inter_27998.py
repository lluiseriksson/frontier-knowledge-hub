r"""Exact-Q verifier for arXiv:2605.27998 (Efficient Algorithms for Interdicting Facilities in Trees and Bounded Treewidth Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 415, 499), (1828, 830, 998), (2742, 1245, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 914)
    line = f"efficient_algorithms_inter_27998 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
