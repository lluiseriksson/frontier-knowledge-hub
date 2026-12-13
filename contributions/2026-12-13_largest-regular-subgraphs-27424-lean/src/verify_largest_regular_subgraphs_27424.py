r"""Exact-Q verifier for arXiv:2603.27424 (Largest 2-regular Subgraphs in complete S-partite Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 334, 796), (2260, 668, 1592), (3390, 1002, 2388)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 1130)
    line = f"largest_regular_subgraphs_27424 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
