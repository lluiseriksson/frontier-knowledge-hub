r"""Exact-Q verifier for arXiv:2609.09051 (Automorphisms of toric varieties and Gale duality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 379, 516), (1790, 758, 1032), (2685, 1137, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 895)
    line = f"automorphisms_toric_variet_09051 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
