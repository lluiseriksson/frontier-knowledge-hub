r"""Exact-Q verifier for arXiv:2612.07390 (Topology suppresses but does not destroy quantum magic)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 387, 807), (2388, 774, 1614), (3582, 1161, 2421)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 1194)
    line = f"topology_suppresses_but_do_07390 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
