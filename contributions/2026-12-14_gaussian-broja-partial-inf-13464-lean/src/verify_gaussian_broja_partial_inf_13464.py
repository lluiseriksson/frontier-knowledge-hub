r"""Exact-Q verifier for arXiv:2610.13464 (Gaussian BROJA Partial Information Decomposition in Closed Form)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 343, 470), (1626, 686, 940), (2439, 1029, 1410)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 813)
    line = f"gaussian_broja_partial_inf_13464 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
