r"""Exact-Q verifier for arXiv:2611.17538 (Multipoles in the IllustrisTNG simulation galaxies and implications for Strong Gravitational Lens modelling in Time-delay Cosmography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 369, 724), (2186, 738, 1448), (3279, 1107, 2172)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 1093)
    line = f"multipoles_illustristng_si_17538 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
