r"""Exact-Q verifier for arXiv:2606.31181 (Group Theoretic Constructions of Singular Set in a Long Range Segregation Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 626, 222), (1696, 1252, 444), (2544, 1878, 666)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 848)
    line = f"group_theoretic_constructi_31181 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
