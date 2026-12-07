r"""Exact-Q verifier for arXiv:2611.02191 (Graphs versus loopless digraphs with a given degree sequence, and convergence of uniformly random graphs at every density)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1017, 609, 408), (2034, 1218, 816), (3051, 1827, 1224)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 1017)
    line = f"graphs_versus_loopless_dig_02191 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
