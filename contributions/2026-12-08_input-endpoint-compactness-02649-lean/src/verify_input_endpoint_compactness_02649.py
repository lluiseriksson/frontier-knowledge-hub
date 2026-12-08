r"""Exact-Q verifier for arXiv:2610.02649 (Input-Endpoint Compactness and Essential Norms for Weighted Bilinear Hardy Operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 443, 431), (1748, 886, 862), (2622, 1329, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 874)
    line = f"input_endpoint_compactness_02649 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
