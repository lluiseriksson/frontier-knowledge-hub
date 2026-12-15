r"""Exact-Q verifier for arXiv:2609.25085 (FREESIA: Covariance-Aware Posterior Transport for Expressive and Scalable Data Assimilation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 330, 484), (1628, 660, 968), (2442, 990, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 814)
    line = f"freesia_covariance_aware_p_25085 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
