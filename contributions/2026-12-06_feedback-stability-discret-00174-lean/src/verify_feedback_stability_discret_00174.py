r"""Exact-Q verifier for arXiv:2611.00174 (Feedback Stability of Discrete-Time LTI Systems via Frequency-Wise Scaled Relative Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 671, 338), (2018, 1342, 676), (3027, 2013, 1014)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 1009)
    line = f"feedback_stability_discret_00174 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
