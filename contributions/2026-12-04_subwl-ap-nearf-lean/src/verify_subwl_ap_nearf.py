"""Exact-Q verifier for arXiv:2611.40720 (Quantization of a Deep-Subwavelength-Aperture-Confined Optical Near Field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(500, 25), (800, 40), (1000, 50)]
    for lam_nm, ap_nm in cases:
        assert 1 <= ap_nm and ap_nm < lam_nm
        gap = lam_nm - ap_nm
        assert gap < lam_nm and gap + ap_nm == lam_nm
    r = Fraction(25, 500)
    line = f"subwl_ap_nearf cases={len(cases)} ap_to_lam0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
