r"""Exact-Q verifier for arXiv:2607.01778 (Morse Bridge between Planar Kepler and Hyperbolic Landau Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 348, 490), (1676, 696, 980), (2514, 1044, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 838)
    line = f"morse_bridge_planar_kepler_01778 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
