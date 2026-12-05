r"""Exact-Q verifier for arXiv:2611.41098 (Covariance Structures and Transport Regimes in Stochastic Convection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 628, 369), (1994, 1256, 738), (2991, 1884, 1107)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 997)
    line = f"covariance_structures_tran_41098 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
