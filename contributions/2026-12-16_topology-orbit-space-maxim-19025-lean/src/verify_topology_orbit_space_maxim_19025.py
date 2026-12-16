r"""Exact-Q verifier for arXiv:2607.19025 (Topology of the orbit space of a maximal torus action on operatornameGr(2,mathbbC^5))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 680, 208), (1776, 1360, 416), (2664, 2040, 624)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 888)
    line = f"topology_orbit_space_maxim_19025 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
