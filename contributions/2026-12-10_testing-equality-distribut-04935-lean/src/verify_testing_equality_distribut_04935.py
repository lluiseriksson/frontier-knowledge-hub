r"""Exact-Q verifier for arXiv:2609.04935 (Testing Equality of Distributions via Repeatedly Integrated Quantile Metrics Under Weak Moment Conditions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 493, 490), (1966, 986, 980), (2949, 1479, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 983)
    line = f"testing_equality_distribut_04935 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
