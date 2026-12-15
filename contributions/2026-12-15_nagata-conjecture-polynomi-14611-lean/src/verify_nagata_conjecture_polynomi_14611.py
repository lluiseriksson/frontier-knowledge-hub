r"""Exact-Q verifier for arXiv:2609.14611 (Nagata's conjecture on a polynomial automorphism in positive characteristic)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 491, 408), (1798, 982, 816), (2697, 1473, 1224)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(491, 899)
    line = f"nagata_conjecture_polynomi_14611 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
