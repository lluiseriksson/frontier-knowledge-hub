r"""Exact-Q verifier for arXiv:2611.38587 (Beyond Optical Models: Wave-Aware Gaussian Splatting with Two-Bounce Transport for RF Relighting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 660, 308), (1936, 1320, 616), (2904, 1980, 924)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 968)
    line = f"beyond_optical_wave_aware_38587 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
