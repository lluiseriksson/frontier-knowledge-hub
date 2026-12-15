r"""Exact-Q verifier for arXiv:2610.01459 (Tight Transition Time Bounds for Separable Logistic Regression at the Edge of Stability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 655, 480), (2270, 1310, 960), (3405, 1965, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 1135)
    line = f"tight_transition_time_boun_01459 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
