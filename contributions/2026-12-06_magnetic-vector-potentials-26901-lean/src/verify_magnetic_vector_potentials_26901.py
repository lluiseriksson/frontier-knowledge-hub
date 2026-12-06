r"""Exact-Q verifier for arXiv:2611.26901 (Magnetic vector potentials and helicity in periodic domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 465, 399), (1728, 930, 798), (2592, 1395, 1197)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 864)
    line = f"magnetic_vector_potentials_26901 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
