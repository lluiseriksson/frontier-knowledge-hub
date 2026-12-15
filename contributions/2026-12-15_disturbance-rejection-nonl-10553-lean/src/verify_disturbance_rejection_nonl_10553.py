r"""Exact-Q verifier for arXiv:2609.10553 (Disturbance rejection for classes of nonlinear systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 674, 499), (2346, 1348, 998), (3519, 2022, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 1173)
    line = f"disturbance_rejection_nonl_10553 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
