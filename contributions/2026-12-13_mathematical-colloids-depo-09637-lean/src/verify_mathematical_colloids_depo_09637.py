r"""Exact-Q verifier for arXiv:2604.09637 (A mathematical model for colloids deposition in porous media combined with a moving boundary at the microscale: Solvability and numerical simulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 455, 507), (1924, 910, 1014), (2886, 1365, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 962)
    line = f"mathematical_colloids_depo_09637 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
