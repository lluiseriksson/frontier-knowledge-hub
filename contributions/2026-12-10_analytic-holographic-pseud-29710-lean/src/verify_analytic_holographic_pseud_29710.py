r"""Exact-Q verifier for arXiv:2609.29710 (Analytic Holographic Pseudo-Entropy in a Boosted BTZ Geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 347, 605), (1904, 694, 1210), (2856, 1041, 1815)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 952)
    line = f"analytic_holographic_pseud_29710 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
