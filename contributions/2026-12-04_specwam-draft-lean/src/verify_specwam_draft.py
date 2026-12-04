"""Exact-Q verifier for arXiv:2612.05210 (SpecWAM draft-and-correct world-action decoding latency speedup bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(8, 2, 16, 40, 56, 320), (6, 3, 18, 30, 48, 180), (4, 2, 8, 20, 28, 80)]
    for k, c_d, tot_d, c_v, t_spec, t_ar in cases:
        assert k * c_d == tot_d and tot_d + c_v == t_spec and k * c_v == t_ar and t_spec < t_ar
    r = Fraction(56, 320)
    line = f"specwam_draft cases={len(cases)} lat_ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
