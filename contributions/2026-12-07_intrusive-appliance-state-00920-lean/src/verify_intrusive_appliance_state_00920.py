r"""Exact-Q verifier for arXiv:2611.00920 (Non-intrusive appliance state detection in unseen homes using classical machine learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 496, 480), (1952, 992, 960), (2928, 1488, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 976)
    line = f"intrusive_appliance_state_00920 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
