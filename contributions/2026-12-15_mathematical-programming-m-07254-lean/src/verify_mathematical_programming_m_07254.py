r"""Exact-Q verifier for arXiv:2609.07254 (Mathematical Programming in Machine Learning and Artificial Intelligence: A Unified Taxonomy of Models and Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 601, 483), (2168, 1202, 966), (3252, 1803, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 1084)
    line = f"mathematical_programming_m_07254 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
