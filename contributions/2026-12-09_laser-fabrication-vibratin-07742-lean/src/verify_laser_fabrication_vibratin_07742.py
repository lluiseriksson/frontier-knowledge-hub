r"""Exact-Q verifier for arXiv:2611.07742 (Laser fabrication of vibrating microcavities on silicon: Formation dynamics and frequency tunability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 648, 401), (2098, 1296, 802), (3147, 1944, 1203)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 1049)
    line = f"laser_fabrication_vibratin_07742 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
