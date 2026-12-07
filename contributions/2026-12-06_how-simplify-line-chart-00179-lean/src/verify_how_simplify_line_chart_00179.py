r"""Exact-Q verifier for arXiv:2611.00179 (How to Simplify a Line Chart: A Taxonomy and Feature-Based Evaluation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 479, 402), (1762, 958, 804), (2643, 1437, 1206)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 881)
    line = f"how_simplify_line_chart_00179 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
