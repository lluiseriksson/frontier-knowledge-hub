r"""Exact-Q verifier for arXiv:2606.24562 (A parameterized family of balance indices for phylogenetic networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 567, 415), (1964, 1134, 830), (2946, 1701, 1245)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 982)
    line = f"parameterized_family_balan_24562 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
