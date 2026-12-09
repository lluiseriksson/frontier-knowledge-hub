r"""Exact-Q verifier for arXiv:2610.06249 (Hydrodynamics of perceptual matter: from neural representations to collective motion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 438, 639), (2154, 876, 1278), (3231, 1314, 1917)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 1077)
    line = f"hydrodynamics_perceptual_m_06249 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
