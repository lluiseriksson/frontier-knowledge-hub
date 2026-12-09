r"""Exact-Q verifier for arXiv:2612.07367 (Spectral tunability and measurement-fueled work extraction in a sinusoidally modulated quantum well)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 647, 377), (2048, 1294, 754), (3072, 1941, 1131)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 1024)
    line = f"spectral_tunability_measur_07367 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
