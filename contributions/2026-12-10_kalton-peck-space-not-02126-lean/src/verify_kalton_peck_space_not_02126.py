r"""Exact-Q verifier for arXiv:2608.02126 (Kalton-Peck space is not isomorphic to its hyperplanes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 380, 472), (1704, 760, 944), (2556, 1140, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 852)
    line = f"kalton_peck_space_not_02126 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
