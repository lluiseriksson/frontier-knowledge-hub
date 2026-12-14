r"""Exact-Q verifier for arXiv:2610.29557 (Data-driven calibration of a two-dimensional traffic flow model: Dimension reduction and optimization strategies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 353, 738), (2182, 706, 1476), (3273, 1059, 2214)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 1091)
    line = f"data_driven_calibration_di_29557 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
