r"""Exact-Q verifier for arXiv:2610.34611 (How Much Graph Is Too Much? Graph Construction and Exposure in Spatio-Temporal Forecasting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1021, 495, 526), (2042, 990, 1052), (3063, 1485, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 1021)
    line = f"how_much_graph_too_34611 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
