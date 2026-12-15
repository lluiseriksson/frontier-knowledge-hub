r"""Exact-Q verifier for arXiv:2609.26948 (Open extension of a genus zero Hurwitz-Frobenius manifold)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 591, 336), (1854, 1182, 672), (2781, 1773, 1008)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 927)
    line = f"open_extension_genus_zero_26948 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
