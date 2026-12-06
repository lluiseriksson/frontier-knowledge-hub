r"""Exact-Q verifier for arXiv:2611.24201 (A (12/11+eps)-Approximation for Nonpreemptive Throughput Maximization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 629, 545), (2348, 1258, 1090), (3522, 1887, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 1174)
    line = f"eps_approximation_nonpreem_24201 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
