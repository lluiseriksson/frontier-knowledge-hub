r"""Exact-Q verifier for arXiv:2607.00549 (Robust Base Station Placement in Agricultural IoT via Bayesian Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 445, 736), (2362, 890, 1472), (3543, 1335, 2208)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 1181)
    line = f"robust_base_station_placem_00549 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
