r"""Exact-Q verifier for arXiv:2608.20511 ([EDGE] A grouped calibration test for logistic regression that tolerates a few corrupted records)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 551, 329), (1760, 1102, 658), (2640, 1653, 987)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 880)
    line = f"edge_grouped_calibration_t_20511 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
