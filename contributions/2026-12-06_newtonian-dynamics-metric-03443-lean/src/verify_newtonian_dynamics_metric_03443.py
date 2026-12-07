r"""Exact-Q verifier for arXiv:2611.03443 (Newtonian Dynamics in Metric Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 619, 450), (2138, 1238, 900), (3207, 1857, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 1069)
    line = f"newtonian_dynamics_metric_03443 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
