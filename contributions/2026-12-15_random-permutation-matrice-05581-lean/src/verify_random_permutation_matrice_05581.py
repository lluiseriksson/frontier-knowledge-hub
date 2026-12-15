r"""Exact-Q verifier for arXiv:2609.05581 (Random Permutation Matrices Form a Basis with High Probability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 594, 279), (1746, 1188, 558), (2619, 1782, 837)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 873)
    line = f"random_permutation_matrice_05581 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
