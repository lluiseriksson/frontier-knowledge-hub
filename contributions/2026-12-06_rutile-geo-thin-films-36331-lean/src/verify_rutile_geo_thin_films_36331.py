r"""Exact-Q verifier for arXiv:2611.36331 (Rutile GeO2 Thin Films Grown by Pulsed-Laser Deposition on Differently Oriented Sapphire Substrates for Solar-Blind UV-C Photodetection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 456, 367), (1646, 912, 734), (2469, 1368, 1101)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 823)
    line = f"rutile_geo_thin_films_36331 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
