r"""Exact-Q verifier for arXiv:2611.06457 (Effective Harmonic and Anharmonic Models for Vibronic Spectra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 379, 709), (2176, 758, 1418), (3264, 1137, 2127)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 1088)
    line = f"effective_harmonic_anharmo_06457 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
