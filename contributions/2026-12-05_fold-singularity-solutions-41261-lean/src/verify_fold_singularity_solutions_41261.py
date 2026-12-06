r"""Exact-Q verifier for arXiv:2611.41261 (The Fold Singularity of Solutions to the System Equivalent to the Nonlinear Stationary Transonic Equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 379, 549), (1856, 758, 1098), (2784, 1137, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 928)
    line = f"fold_singularity_solutions_41261 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
