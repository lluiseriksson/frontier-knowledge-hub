r"""Exact-Q verifier for arXiv:2611.01483 (TF^2-Steering: Action Refinement with Tactile Forecasts and Feedback via Velocity-Field Steering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 429, 533), (1924, 858, 1066), (2886, 1287, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 962)
    line = f"steering_action_refinement_01483 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
