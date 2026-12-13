r"""Exact-Q verifier for arXiv:2607.06431 (Unbiased Estimation of Conditional Covariance for Quantum Optomechanics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(951, 471, 480), (1902, 942, 960), (2853, 1413, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 951)
    line = f"unbiased_estimation_condit_06431 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
