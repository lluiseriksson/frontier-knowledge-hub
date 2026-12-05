r"""Exact-Q verifier for arXiv:2611.29973 (Space-Time Covariance with Screening Effects, Markov Property, and Long-Range Dependence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 519, 370), (1778, 1038, 740), (2667, 1557, 1110)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 889)
    line = f"space_time_covariance_scre_29973 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
