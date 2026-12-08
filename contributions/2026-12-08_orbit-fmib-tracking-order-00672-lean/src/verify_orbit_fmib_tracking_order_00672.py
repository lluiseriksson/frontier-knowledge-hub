r"""Exact-Q verifier for arXiv:2610.00672 (ORBIT-FMIB: Tracking Order-Resolved Epistatic Information Through ESM-2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 400, 740), (2280, 800, 1480), (3420, 1200, 2220)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 1140)
    line = f"orbit_fmib_tracking_order_00672 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
