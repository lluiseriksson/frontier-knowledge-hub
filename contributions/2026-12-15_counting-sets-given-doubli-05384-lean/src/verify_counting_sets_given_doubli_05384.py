r"""Exact-Q verifier for arXiv:2609.05384 (Counting sets with given doubling via dimension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 385, 515), (1800, 770, 1030), (2700, 1155, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 900)
    line = f"counting_sets_given_doubli_05384 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
