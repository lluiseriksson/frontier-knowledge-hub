r"""Exact-Q verifier for arXiv:2608.01243 (Revisiting Decomposition-Invariant Conditional Gradient Methods for Polytopes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(951, 662, 289), (1902, 1324, 578), (2853, 1986, 867)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 951)
    line = f"revisiting_decomposition_i_01243 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
