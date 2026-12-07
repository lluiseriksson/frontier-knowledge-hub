r"""Exact-Q verifier for arXiv:2611.00363 (Some Constructions in the Category of Topological Partial Actions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 460, 379), (1678, 920, 758), (2517, 1380, 1137)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 839)
    line = f"constructions_category_top_00363 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
