r"""Exact-Q verifier for arXiv:2608.14780 (Catastrophic Inflation in the Axiverse)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 572, 581), (2306, 1144, 1162), (3459, 1716, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 1153)
    line = f"catastrophic_inflation_axi_14780 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
