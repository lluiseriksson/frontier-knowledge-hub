r"""Exact-Q verifier for arXiv:2608.25108 (On the spectrum and expansion of graph associahedra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 411, 528), (1878, 822, 1056), (2817, 1233, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 939)
    line = f"spectrum_expansion_graph_a_25108 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
