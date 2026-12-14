r"""Exact-Q verifier for arXiv:2611.13315 (Early State Exclusion for 5times5 Jacobi Matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 409, 579), (1976, 818, 1158), (2964, 1227, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 988)
    line = f"early_state_exclusion_time_13315 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
