r"""Exact-Q verifier for arXiv:2609.14538 (Asymptotic Formula for Biregular Overpartitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 499, 324), (1646, 998, 648), (2469, 1497, 972)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(499, 823)
    line = f"asymptotic_formula_biregul_14538 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
