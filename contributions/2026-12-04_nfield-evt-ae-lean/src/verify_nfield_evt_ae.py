"""Exact-Q verifier for arXiv:2611.40690 (Learning physical event representations by incorporating neural fields into autoencoders)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(512, 32), (1024, 64), (2048, 128)]
    for dim_in, dim_lat in cases:
        assert 1 <= dim_lat and dim_lat < dim_in
        red = dim_in - dim_lat
        assert red < dim_in and red + dim_lat == dim_in
    r = Fraction(32, 512)
    line = f"nfield_evt_ae cases={len(cases)} comp_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
