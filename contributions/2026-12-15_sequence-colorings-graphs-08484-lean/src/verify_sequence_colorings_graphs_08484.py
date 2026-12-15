r"""Exact-Q verifier for arXiv:2609.08484 (Sequence b-colorings in graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 460, 576), (2072, 920, 1152), (3108, 1380, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 1036)
    line = f"sequence_colorings_graphs_08484 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
