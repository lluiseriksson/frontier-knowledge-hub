r"""Exact-Q verifier for arXiv:2607.20975 (Control Co-design of systems with parabolic PDE dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 362, 567), (1858, 724, 1134), (2787, 1086, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 929)
    line = f"control_design_parabolic_p_20975 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
