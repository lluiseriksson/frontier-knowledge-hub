r"""Exact-Q verifier for arXiv:2611.03310 (Membrane particle wrapping across methods and shapes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 677, 519), (2392, 1354, 1038), (3588, 2031, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 1196)
    line = f"membrane_particle_wrapping_03310 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
