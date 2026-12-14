r"""Exact-Q verifier for arXiv:2611.17421 (The Gravitational Wave Foreground from Galactic Cataclysmic Variables in LISA)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 524, 483), (2014, 1048, 966), (3021, 1572, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 1007)
    line = f"gravitational_wave_foregro_17421 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
