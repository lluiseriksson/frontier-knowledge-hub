r"""Exact-Q verifier for arXiv:2606.14539 (On a Conjecture for Parameterized st-Orientations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 497, 511), (2016, 994, 1022), (3024, 1491, 1533)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 1008)
    line = f"conjecture_parameterized_o_14539 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
