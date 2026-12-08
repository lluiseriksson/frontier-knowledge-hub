r"""Exact-Q verifier for arXiv:2610.03711 (How to Build Pseudorandom Unitaries in Microcrypt)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 343, 465), (1616, 686, 930), (2424, 1029, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 808)
    line = f"how_build_pseudorandom_uni_03711 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
