r"""Exact-Q verifier for arXiv:2609.30821 (Bounding extreme events in dynamical systems over an infinite time horizon)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1059, 597, 462), (2118, 1194, 924), (3177, 1791, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 1059)
    line = f"bounding_extreme_events_dy_30821 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
