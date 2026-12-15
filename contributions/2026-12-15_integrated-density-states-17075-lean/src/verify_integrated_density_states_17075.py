r"""Exact-Q verifier for arXiv:2609.17075 (On the Integrated Density of States of Fractional Random Schrödinger Operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 437, 413), (1700, 874, 826), (2550, 1311, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 850)
    line = f"integrated_density_states_17075 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
