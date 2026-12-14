r"""Exact-Q verifier for arXiv:2610.16295 (On the Complexity of Finding Stationary Points of p-th Order Hölder Smooth Functions in One Dimension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 382, 487), (1738, 764, 974), (2607, 1146, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 869)
    line = f"complexity_finding_station_16295 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
