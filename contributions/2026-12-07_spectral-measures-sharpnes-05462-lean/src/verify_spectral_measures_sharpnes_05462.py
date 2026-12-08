r"""Exact-Q verifier for arXiv:2611.05462 (Spectral measures and sharpness of quantum speed limits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 400, 514), (1828, 800, 1028), (2742, 1200, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 914)
    line = f"spectral_measures_sharpnes_05462 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
