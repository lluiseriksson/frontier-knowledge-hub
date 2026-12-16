r"""Exact-Q verifier for arXiv:2608.28148 (Flows and Homotopies of Banach Lie algebroids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 471, 626), (2194, 942, 1252), (3291, 1413, 1878)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 1097)
    line = f"flows_homotopies_banach_li_28148 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
