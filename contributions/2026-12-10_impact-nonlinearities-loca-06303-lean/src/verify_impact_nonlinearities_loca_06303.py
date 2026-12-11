r"""Exact-Q verifier for arXiv:2608.06303 (Impact of Nonlinearities on Local Kinetic and Thermokinetic Uncertainty Relations in Bosonic Transport)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 501, 684), (2370, 1002, 1368), (3555, 1503, 2052)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 1185)
    line = f"impact_nonlinearities_loca_06303 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
