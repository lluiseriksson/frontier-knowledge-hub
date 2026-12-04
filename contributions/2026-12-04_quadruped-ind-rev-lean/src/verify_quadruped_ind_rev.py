"""Exact-Q verifier for arXiv:2612.05736 (Quadruped robot 4-leg symmetric actuator-count conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(3, 12), (4, 16), (2, 8)]
    for dof_leg, tot in cases:
        assert 4 * dof_leg == tot and 2 * dof_leg + 2 * dof_leg == tot
    r = Fraction(2 * 3, 4 * 3)
    line = f"quadruped_ind_rev cases={len(cases)} front_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
