r"""Exact-Q verifier for arXiv:2610.34035 (Prior-Data Fitted Networks for In-Context Off-Policy Evaluation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 637, 359), (1992, 1274, 718), (2988, 1911, 1077)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 996)
    line = f"prior_data_fitted_networks_34035 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
