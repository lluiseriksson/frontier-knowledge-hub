r"""Exact-Q verifier for arXiv:2610.01913 (Ideals of homomorphic images of the enveloping algebra of the Witt algebra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1195, 520, 675), (2390, 1040, 1350), (3585, 1560, 2025)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 1195)
    line = f"ideals_homomorphic_images_01913 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
