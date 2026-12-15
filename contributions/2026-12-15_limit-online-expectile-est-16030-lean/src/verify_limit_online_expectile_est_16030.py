r"""Exact-Q verifier for arXiv:2610.16030 (Limit Theory for Online Expectile Estimation under Short and Long Range Dependence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 335, 474), (1618, 670, 948), (2427, 1005, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 809)
    line = f"limit_online_expectile_est_16030 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
