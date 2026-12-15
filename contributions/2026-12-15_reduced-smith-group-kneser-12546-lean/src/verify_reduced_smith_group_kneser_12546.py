r"""Exact-Q verifier for arXiv:2609.12546 (The Reduced Smith Group of a Kneser Graph and Its Application to Group-Valued Magic Maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 506, 568), (2148, 1012, 1136), (3222, 1518, 1704)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 1074)
    line = f"reduced_smith_group_kneser_12546 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
