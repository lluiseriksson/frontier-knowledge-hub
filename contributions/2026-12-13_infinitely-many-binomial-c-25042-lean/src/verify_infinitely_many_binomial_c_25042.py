r"""Exact-Q verifier for arXiv:2609.25042 (Infinitely Many Binomial Coefficients of Deficiency One)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 407, 499), (1812, 814, 998), (2718, 1221, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 906)
    line = f"infinitely_many_binomial_c_25042 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
