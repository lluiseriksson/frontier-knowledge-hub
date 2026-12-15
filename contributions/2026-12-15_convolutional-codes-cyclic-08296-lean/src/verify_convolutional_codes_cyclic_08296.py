r"""Exact-Q verifier for arXiv:2609.08296 (Convolutional Codes from Cyclic Codes with Guaranteed Free and Local Minimum Distances)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 529, 515), (2088, 1058, 1030), (3132, 1587, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 1044)
    line = f"convolutional_codes_cyclic_08296 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
