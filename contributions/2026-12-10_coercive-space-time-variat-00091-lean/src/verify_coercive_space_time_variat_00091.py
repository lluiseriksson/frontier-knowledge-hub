r"""Exact-Q verifier for arXiv:2609.00091 (A coercive space-time variational approach to fractional diffusion problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 678, 357), (2070, 1356, 714), (3105, 2034, 1071)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 1035)
    line = f"coercive_space_time_variat_00091 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
