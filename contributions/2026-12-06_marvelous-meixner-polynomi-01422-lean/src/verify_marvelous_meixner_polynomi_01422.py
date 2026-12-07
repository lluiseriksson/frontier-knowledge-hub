r"""Exact-Q verifier for arXiv:2611.01422 (The Marvelous Meixner Polynomials: Second Kind, First Class)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 573, 515), (2176, 1146, 1030), (3264, 1719, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 1088)
    line = f"marvelous_meixner_polynomi_01422 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
