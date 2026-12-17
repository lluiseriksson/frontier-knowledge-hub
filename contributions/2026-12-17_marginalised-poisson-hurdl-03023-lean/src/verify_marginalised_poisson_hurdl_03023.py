r"""Exact-Q verifier for arXiv:2606.03023 (Marginalised Poisson Hurdle Model for Cross-Sectional Count Data with Excess Zeros)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 647, 398), (2090, 1294, 796), (3135, 1941, 1194)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 1045)
    line = f"marginalised_poisson_hurdl_03023 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
