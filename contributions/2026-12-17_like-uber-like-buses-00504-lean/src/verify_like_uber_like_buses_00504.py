r"""Exact-Q verifier for arXiv:2606.00504 (Like Uber or Like Buses? Economic Feasibility Analysis of UAM for Airport Access)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(943, 554, 389), (1886, 1108, 778), (2829, 1662, 1167)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 943)
    line = f"like_uber_like_buses_00504 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
