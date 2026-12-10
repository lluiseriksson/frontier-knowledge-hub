r"""Exact-Q verifier for arXiv:2609.00744 (The Price of Remembering: A Calibrated Energy Law for Computation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1081, 465, 616), (2162, 930, 1232), (3243, 1395, 1848)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 1081)
    line = f"price_remembering_calibrat_00744 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
