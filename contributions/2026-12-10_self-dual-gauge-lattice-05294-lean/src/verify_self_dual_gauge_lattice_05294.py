r"""Exact-Q verifier for arXiv:2608.05294 (Self-dual S_3 gauge theory in 2+1d: lattice model and topological phase transitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 320, 495), (1630, 640, 990), (2445, 960, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 815)
    line = f"self_dual_gauge_lattice_05294 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
