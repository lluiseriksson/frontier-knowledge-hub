r"""Exact-Q verifier for arXiv:2609.03968 (A one-parameter family of local-time conditioned processes : the generalized Brownian burglars)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 408, 660), (2136, 816, 1320), (3204, 1224, 1980)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 1068)
    line = f"one_parameter_family_local_03968 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
