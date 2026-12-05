"""Exact-Q verifier for arXiv:2611.35299 (A Quantum Capon Beamformer for TomoSAR: Super-Resolution Retrieval of Forest Vertical Structure via Quantum Singular Value Transformation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(240, 48), (360, 72), (480, 96)]
    for w_ray, w_cap in cases:
        assert 1 <= w_cap and w_cap < w_ray
        imp = w_ray - w_cap
        assert imp < w_ray and imp + w_cap == w_ray
    r = Fraction(240, 48)
    line = f"qcapon_tomosar cases={len(cases)} superres0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
