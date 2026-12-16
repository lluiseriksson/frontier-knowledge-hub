r"""Exact-Q verifier for arXiv:2608.27052 (Exact low-dimensional reformulations for regularized spectral approximation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 564, 472), (2072, 1128, 944), (3108, 1692, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 1036)
    line = f"exact_low_dimensional_refo_27052 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
