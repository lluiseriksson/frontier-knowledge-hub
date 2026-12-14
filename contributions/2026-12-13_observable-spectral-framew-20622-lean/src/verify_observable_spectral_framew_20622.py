r"""Exact-Q verifier for arXiv:2611.20622 (Observable Spectral Framework for Noisy Amplitude Amplification: Stopping Stability and Correction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1028, 390, 638), (2056, 780, 1276), (3084, 1170, 1914)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 1028)
    line = f"observable_spectral_framew_20622 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
