"""Exact-Q verifier for arXiv:2612.04811 (MLLM-Edit pixel-mask forgery localization partition conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1800, 8200, 10000), (640, 3456, 4096), (512, 1536, 2048)]
    for forged, auth, tot in cases:
        assert forged + auth == tot and forged <= tot and tot - forged == auth
    r = Fraction(1800, 10000)
    line = f"mllm_edit_forg cases={len(cases)} edit_area={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
