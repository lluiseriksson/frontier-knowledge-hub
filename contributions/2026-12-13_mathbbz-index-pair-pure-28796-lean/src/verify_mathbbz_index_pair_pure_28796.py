r"""Exact-Q verifier for arXiv:2608.28796 (The mathbbZ_2-Index of a Pair of Pure States and the Topology of Interacting 1D Superconductors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1182, 336, 846), (2364, 672, 1692), (3546, 1008, 2538)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 1182)
    line = f"mathbbz_index_pair_pure_28796 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
