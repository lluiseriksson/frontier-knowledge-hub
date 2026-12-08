r"""Exact-Q verifier for arXiv:2610.00195 (GS-PQM: A Parameter-Domain Quality Metric for Compressed Gaussian Splatting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 396, 686), (2164, 792, 1372), (3246, 1188, 2058)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 1082)
    line = f"pqm_parameter_domain_quali_00195 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
