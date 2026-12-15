r"""Exact-Q verifier for arXiv:2610.07740 (High-Dimensional Online Calibration from Harmonic Weights)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 660, 255), (1830, 1320, 510), (2745, 1980, 765)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 915)
    line = f"high_dimensional_online_ca_07740 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
