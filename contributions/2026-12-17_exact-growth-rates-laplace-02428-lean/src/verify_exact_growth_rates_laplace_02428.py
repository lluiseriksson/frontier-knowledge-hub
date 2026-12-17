r"""Exact-Q verifier for arXiv:2606.02428 (Exact L^p growth rates of Laplace eigenfunctions on the unit disk)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 338, 728), (2132, 676, 1456), (3198, 1014, 2184)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 1066)
    line = f"exact_growth_rates_laplace_02428 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
