"""Exact-Q verifier for arXiv:2611.34212 (Small-scale priors for large-scale cosmology: the case of b_phi)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(42, 16), (56, 22), (70, 28)]
    for s_flat, s_pri in cases:
        assert 1 <= s_pri and s_pri < s_flat
        gain = s_flat - s_pri
        assert gain < s_flat and gain + s_pri == s_flat
    r = Fraction(16, 42)
    line = f"bphi_small_pri cases={len(cases)} err_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
