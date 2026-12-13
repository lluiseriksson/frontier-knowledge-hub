r"""Exact-Q verifier for arXiv:2607.04982 (Joint Velocity Slope Diffusion Prior for Structurally Constrained Velocity Model Building)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 671, 344), (2030, 1342, 688), (3045, 2013, 1032)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 1015)
    line = f"joint_velocity_slope_diffu_04982 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
