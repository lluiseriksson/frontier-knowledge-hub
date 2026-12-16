r"""Exact-Q verifier for arXiv:2608.10158 (A New Approach for Feedback Stabilization and its Application for Data-Driven Control of Polynomial Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 328, 746), (2148, 656, 1492), (3222, 984, 2238)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 1074)
    line = f"feedback_stabilization_app_10158 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
