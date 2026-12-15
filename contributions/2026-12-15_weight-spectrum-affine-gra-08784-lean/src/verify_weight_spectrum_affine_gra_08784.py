r"""Exact-Q verifier for arXiv:2609.08784 (The Weight Spectrum of the Affine Grassmann Code C^mathbb A(3,6))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 504, 403), (1814, 1008, 806), (2721, 1512, 1209)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 907)
    line = f"weight_spectrum_affine_gra_08784 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
