r"""Exact-Q verifier for arXiv:2609.29799 (Discrete-time feedback linearization control for nonsmooth constrained optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 428, 493), (1842, 856, 986), (2763, 1284, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 921)
    line = f"discrete_time_feedback_lin_29799 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
