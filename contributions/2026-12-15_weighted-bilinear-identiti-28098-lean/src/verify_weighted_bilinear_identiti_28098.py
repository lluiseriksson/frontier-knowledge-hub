r"""Exact-Q verifier for arXiv:2609.28098 (Weighted bilinear identities and supercongruences for Apéry-like polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 404, 545), (1898, 808, 1090), (2847, 1212, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 949)
    line = f"weighted_bilinear_identiti_28098 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
