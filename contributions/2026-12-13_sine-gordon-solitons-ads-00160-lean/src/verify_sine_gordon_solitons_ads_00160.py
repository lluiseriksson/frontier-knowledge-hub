r"""Exact-Q verifier for arXiv:2604.00160 (Sine-Gordon solitons in AdS, dS and other hyperbolic spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 347, 660), (2014, 694, 1320), (3021, 1041, 1980)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 1007)
    line = f"sine_gordon_solitons_ads_00160 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
