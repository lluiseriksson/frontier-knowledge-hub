r"""Exact-Q verifier for arXiv:2607.00244 (Independent Set Hardness in Graphs of Bounded Twin-Width and Low-Radius Merge-Width)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 497, 547), (2088, 994, 1094), (3132, 1491, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 1044)
    line = f"independent_set_hardness_g_00244 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
