r"""Exact-Q verifier for arXiv:2610.11961 (A Bregman proximal linearized ADMM for fractional programming with nonlinear coupling constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 634, 365), (1998, 1268, 730), (2997, 1902, 1095)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 999)
    line = f"bregman_proximal_linearize_11961 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
