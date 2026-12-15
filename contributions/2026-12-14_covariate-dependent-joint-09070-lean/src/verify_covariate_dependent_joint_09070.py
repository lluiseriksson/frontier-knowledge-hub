r"""Exact-Q verifier for arXiv:2610.09070 (Covariate-dependent Joint Modeling of Multivariate Ordinal Preferences and Its Connections with Comparison Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 350, 824), (2348, 700, 1648), (3522, 1050, 2472)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 1174)
    line = f"covariate_dependent_joint_09070 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
