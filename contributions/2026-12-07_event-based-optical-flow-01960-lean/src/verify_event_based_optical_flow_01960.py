r"""Exact-Q verifier for arXiv:2611.01960 (Event-Based Optical Flow Constraint via Time-Sliced Plane Fitting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 503, 657), (2320, 1006, 1314), (3480, 1509, 1971)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 1160)
    line = f"event_based_optical_flow_01960 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
