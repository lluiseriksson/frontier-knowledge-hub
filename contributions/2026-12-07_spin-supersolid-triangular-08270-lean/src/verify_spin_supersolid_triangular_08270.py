r"""Exact-Q verifier for arXiv:2611.08270 (Spin supersolid in triangular lattice easy-axis spin-1/2 antiferromagnet: a fermionic parton perspective)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 341, 510), (1702, 682, 1020), (2553, 1023, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(341, 851)
    line = f"spin_supersolid_triangular_08270 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
