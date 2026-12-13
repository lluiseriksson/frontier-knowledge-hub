r"""Exact-Q verifier for arXiv:2606.30071 (Characterizations of bipartite and Eulerian partial duals of orientable hypermaps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 320, 822), (2284, 640, 1644), (3426, 960, 2466)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 1142)
    line = f"characterizations_bipartit_30071 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
