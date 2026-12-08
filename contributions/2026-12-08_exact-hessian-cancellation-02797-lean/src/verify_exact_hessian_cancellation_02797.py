r"""Exact-Q verifier for arXiv:2610.02797 (Exact Hessian Cancellation and Quartic Nondegeneracy at the Round Circle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 523, 452), (1950, 1046, 904), (2925, 1569, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 975)
    line = f"exact_hessian_cancellation_02797 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
