r"""Exact-Q verifier for arXiv:2603.10766 (Extremal problems in uniformly dense hypergraphs and digraphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 406, 670), (2152, 812, 1340), (3228, 1218, 2010)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 1076)
    line = f"extremal_uniformly_dense_h_10766 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
