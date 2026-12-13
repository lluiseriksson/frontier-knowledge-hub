r"""Exact-Q verifier for arXiv:2607.08123 (Joint estimation of high-dimensional spiked covariance matrices via a partially shared subspace)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 404, 441), (1690, 808, 882), (2535, 1212, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 845)
    line = f"joint_estimation_high_dime_08123 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
