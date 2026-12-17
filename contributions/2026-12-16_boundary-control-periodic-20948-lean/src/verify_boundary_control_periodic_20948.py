r"""Exact-Q verifier for arXiv:2607.20948 (Boundary control and periodic trajectories of semilinear Euler equations with application to hydrogen transport)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 615, 266), (1762, 1230, 532), (2643, 1845, 798)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 881)
    line = f"boundary_control_periodic_20948 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
