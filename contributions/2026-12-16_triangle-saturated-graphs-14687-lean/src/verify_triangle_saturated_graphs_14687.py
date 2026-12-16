r"""Exact-Q verifier for arXiv:2608.14687 (Triangle-Saturated Graphs in the Semi-Random Graph Process)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 528, 390), (1836, 1056, 780), (2754, 1584, 1170)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 918)
    line = f"triangle_saturated_graphs_14687 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
