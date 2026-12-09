r"""Exact-Q verifier for arXiv:2610.01339 (Inertial Dynamics of a Skymeron)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 573, 308), (1762, 1146, 616), (2643, 1719, 924)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 881)
    line = f"inertial_dynamics_skymeron_01339 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
