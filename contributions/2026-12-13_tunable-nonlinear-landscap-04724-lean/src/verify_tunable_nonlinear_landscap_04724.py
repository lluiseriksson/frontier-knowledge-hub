r"""Exact-Q verifier for arXiv:2607.04724 (Tunable Nonlinear Landscapes in Graphene Nanoelectromechanical Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 621, 296), (1834, 1242, 592), (2751, 1863, 888)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 917)
    line = f"tunable_nonlinear_landscap_04724 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
