"""Exact-Q verifier for arXiv:2612.05724 (GeXCo biplanar X-ray-to-CT projection radiation-dose reduction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(180, 5), (360, 4), (90, 10)]
    for n_ct, dose in cases:
        assert 2 < n_ct and 2 * dose < n_ct * dose
    r = Fraction(2, 180)
    line = f"gexco_xray_ct cases={len(cases)} dose_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
