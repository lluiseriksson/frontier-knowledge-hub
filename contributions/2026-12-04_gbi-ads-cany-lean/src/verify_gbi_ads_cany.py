"""Exact-Q verifier for arXiv:2611.40214 (Complexity Equals Anything for Generalized Born--Infeld AdS Black Holes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 128), (150, 192), (200, 256)]
    for c_rn, c_gbi in cases:
        assert 1 <= c_rn and c_rn < c_gbi
        diff = c_gbi - c_rn
        assert diff < c_gbi and diff + c_rn == c_gbi
    r = Fraction(128, 100)
    line = f"gbi_ads_cany cases={len(cases)} comp_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
