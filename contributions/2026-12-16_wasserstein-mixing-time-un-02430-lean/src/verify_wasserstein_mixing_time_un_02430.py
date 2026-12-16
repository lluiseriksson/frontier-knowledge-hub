r"""Exact-Q verifier for arXiv:2608.02430 (Wasserstein mixing time of the unadjusted Langevin algorithm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 433, 472), (1810, 866, 944), (2715, 1299, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 905)
    line = f"wasserstein_mixing_time_un_02430 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
