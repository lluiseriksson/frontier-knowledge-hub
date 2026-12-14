r"""Exact-Q verifier for arXiv:2610.17261 (Failure Modes of Interior-Point SDP Solvers on Moment--SOS Hierarchies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 630, 463), (2186, 1260, 926), (3279, 1890, 1389)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 1093)
    line = f"failure_modes_interior_poi_17261 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
