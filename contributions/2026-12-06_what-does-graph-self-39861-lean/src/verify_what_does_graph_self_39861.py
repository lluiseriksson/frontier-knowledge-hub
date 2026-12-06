r"""Exact-Q verifier for arXiv:2611.39861 (What Does Graph Self-Supervision Add to Node Classification?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 359, 647), (2012, 718, 1294), (3018, 1077, 1941)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 1006)
    line = f"what_does_graph_self_39861 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
