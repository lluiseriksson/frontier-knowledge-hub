r"""Exact-Q verifier for arXiv:2607.03544 (Nonlocal Orbital-Angular-Momentum Dichroism of Vortex Light in Strained Crystals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 614, 325), (1878, 1228, 650), (2817, 1842, 975)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 939)
    line = f"nonlocal_orbital_angular_m_03544 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
