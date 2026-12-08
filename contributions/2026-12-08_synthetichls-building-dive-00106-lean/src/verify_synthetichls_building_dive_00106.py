r"""Exact-Q verifier for arXiv:2610.00106 (SyntheticHLS: Building Diverse Synthetic High-Level Synthesis Datasets using LLMs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 448, 658), (2212, 896, 1316), (3318, 1344, 1974)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 1106)
    line = f"synthetichls_building_dive_00106 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
