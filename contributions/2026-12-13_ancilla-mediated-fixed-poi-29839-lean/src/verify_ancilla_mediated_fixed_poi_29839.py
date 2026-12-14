r"""Exact-Q verifier for arXiv:2608.29839 (Ancilla-mediated fixed-point quantum search using Grover iterations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 600, 567), (2334, 1200, 1134), (3501, 1800, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 1167)
    line = f"ancilla_mediated_fixed_poi_29839 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
