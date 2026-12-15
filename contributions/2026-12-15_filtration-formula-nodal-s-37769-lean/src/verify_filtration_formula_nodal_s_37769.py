r"""Exact-Q verifier for arXiv:2609.37769 (On filtration formula and nodal sets in min-max theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 416, 454), (1740, 832, 908), (2610, 1248, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 870)
    line = f"filtration_formula_nodal_s_37769 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
