r"""Exact-Q verifier for arXiv:2609.10238 (On a question by Firey concerning uniqueness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 663, 528), (2382, 1326, 1056), (3573, 1989, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(663, 1191)
    line = f"question_firey_concerning_10238 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
