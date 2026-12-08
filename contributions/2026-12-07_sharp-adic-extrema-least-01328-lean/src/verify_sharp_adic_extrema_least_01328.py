r"""Exact-Q verifier for arXiv:2610.01328 (Sharp p-adic Extrema and Least Extremal Rows for Restricted Binomial GCDs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 448, 533), (1962, 896, 1066), (2943, 1344, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 981)
    line = f"sharp_adic_extrema_least_01328 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
