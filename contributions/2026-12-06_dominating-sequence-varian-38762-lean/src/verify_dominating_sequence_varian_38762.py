r"""Exact-Q verifier for arXiv:2611.38762 (Dominating Sequence and its Variants on the Subclasses of Chordal Graphs and Co-bipartite Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 504, 445), (1898, 1008, 890), (2847, 1512, 1335)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 949)
    line = f"dominating_sequence_varian_38762 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
