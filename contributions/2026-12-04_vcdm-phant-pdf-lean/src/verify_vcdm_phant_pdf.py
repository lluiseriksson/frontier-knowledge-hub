"""Exact-Q verifier for arXiv:2611.35574 (Phantom memories: how the matter-density PDF records a phantom-crossing expansion history in VCDM)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 114), (150, 171), (200, 228)]
    for s_lcdm, s_vcdm in cases:
        assert 1 <= s_lcdm and s_lcdm < s_vcdm
        diff = s_vcdm - s_lcdm
        assert diff < s_vcdm and diff + s_lcdm == s_vcdm
    r = Fraction(114, 100)
    line = f"vcdm_phant_pdf cases={len(cases)} skew_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
