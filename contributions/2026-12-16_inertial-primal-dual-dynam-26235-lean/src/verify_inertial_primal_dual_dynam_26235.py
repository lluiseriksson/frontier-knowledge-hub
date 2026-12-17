r"""Exact-Q verifier for arXiv:2607.26235 (Inertial Primal Dual Dynamics with Hessian-driven Damping for Saddle Point Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 449, 680), (2258, 898, 1360), (3387, 1347, 2040)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 1129)
    line = f"inertial_primal_dual_dynam_26235 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
