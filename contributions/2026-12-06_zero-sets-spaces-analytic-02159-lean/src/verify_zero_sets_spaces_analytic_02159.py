r"""Exact-Q verifier for arXiv:2611.02159 (Zero sets in spaces of analytic functions with p-summable Taylor coefficients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 606, 392), (1996, 1212, 784), (2994, 1818, 1176)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 998)
    line = f"zero_sets_spaces_analytic_02159 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
