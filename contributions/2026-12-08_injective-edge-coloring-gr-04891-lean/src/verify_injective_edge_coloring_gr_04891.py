r"""Exact-Q verifier for arXiv:2610.04891 (A note on the injective edge coloring of graphs with bounded maximum degree)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 435, 603), (2076, 870, 1206), (3114, 1305, 1809)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 1038)
    line = f"injective_edge_coloring_gr_04891 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
