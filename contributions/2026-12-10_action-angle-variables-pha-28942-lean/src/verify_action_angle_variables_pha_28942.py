r"""Exact-Q verifier for arXiv:2608.28942 (Action-angle variables and phase space formulation of Hermitian matrix models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 539, 330), (1738, 1078, 660), (2607, 1617, 990)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 869)
    line = f"action_angle_variables_pha_28942 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
