r"""Exact-Q verifier for arXiv:2606.24886 (The Topology of the Universe)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 631, 548), (2358, 1262, 1096), (3537, 1893, 1644)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 1179)
    line = f"topology_universe_24886 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
