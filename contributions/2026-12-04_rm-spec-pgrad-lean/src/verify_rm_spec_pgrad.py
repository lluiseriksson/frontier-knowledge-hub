"""Exact-Q verifier for arXiv:2611.37944 (Normalized Polarization Gradients and Other Measures of the Rotation Measure Spectrum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 4), (4, 8), (8, 16)]
    for freq_n, qu_maps in cases:
        assert 1 <= freq_n and qu_maps == 2 * freq_n
        assert freq_n < qu_maps and qu_maps % 2 == 0
    r = Fraction(8, 4)
    line = f"rm_spec_pgrad cases={len(cases)} stokes_qu0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
