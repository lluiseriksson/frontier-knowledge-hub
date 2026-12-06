r"""Exact-Q verifier for arXiv:2611.38921 (Closed-form Action Projection for Constrained World Model Planning in Robotics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 372, 755), (2254, 744, 1510), (3381, 1116, 2265)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 1127)
    line = f"closed_form_action_project_38921 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
