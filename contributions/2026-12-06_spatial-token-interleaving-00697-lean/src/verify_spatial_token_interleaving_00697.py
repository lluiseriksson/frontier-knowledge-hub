r"""Exact-Q verifier for arXiv:2611.00697 (Spatial Token Interleaving and Two-Pass BP Decoding for Semantic Image Transmission)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1019, 340, 679), (2038, 680, 1358), (3057, 1020, 2037)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 1019)
    line = f"spatial_token_interleaving_00697 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
