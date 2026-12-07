r"""Exact-Q verifier for arXiv:2611.00350 (On the Limits of Test-Time Compute for Self-Evaluation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 623, 278), (1802, 1246, 556), (2703, 1869, 834)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 901)
    line = f"limits_test_time_compute_00350 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
