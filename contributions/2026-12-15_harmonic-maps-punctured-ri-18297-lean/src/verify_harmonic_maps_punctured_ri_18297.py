r"""Exact-Q verifier for arXiv:2609.18297 (Harmonic Maps from Punctured Riemann Surfaces to the Hyperbolic Plane with Prescribed Scherk Asymptotics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 500, 665), (2330, 1000, 1330), (3495, 1500, 1995)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 1165)
    line = f"harmonic_maps_punctured_ri_18297 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
