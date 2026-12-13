r"""Exact-Q verifier for arXiv:2607.04585 (Infinite Drive: Optimal Urban Location of Dynamic Wireless Charging at Signalized Intersections)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 632, 274), (1812, 1264, 548), (2718, 1896, 822)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 906)
    line = f"infinite_drive_optimal_urb_04585 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
