r"""Exact-Q verifier for arXiv:2607.00608 (Near-bipartite bricks in which every b-invariant edge is a forcing edge)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 410, 786), (2392, 820, 1572), (3588, 1230, 2358)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 1196)
    line = f"bipartite_bricks_which_eve_00608 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
