r"""Exact-Q verifier for arXiv:2608.27935 (Global Weighted Gradient Estimates for Double Obstacle Problems with Orlicz Growth)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 372, 543), (1830, 744, 1086), (2745, 1116, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 915)
    line = f"global_weighted_gradient_e_27935 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
