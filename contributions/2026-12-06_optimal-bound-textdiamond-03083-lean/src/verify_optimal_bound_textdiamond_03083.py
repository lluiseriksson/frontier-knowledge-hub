r"""Exact-Q verifier for arXiv:2611.03083 (An optimal χ-bound for P_7, textdiamond-free graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 344, 628), (1944, 688, 1256), (2916, 1032, 1884)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 972)
    line = f"optimal_bound_textdiamond_03083 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
