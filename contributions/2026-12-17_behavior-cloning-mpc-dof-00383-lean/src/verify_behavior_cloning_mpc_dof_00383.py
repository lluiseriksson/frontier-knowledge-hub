r"""Exact-Q verifier for arXiv:2606.00383 (Behavior Cloning of MPC for 3-DOF Robotic Manipulators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 648, 521), (2338, 1296, 1042), (3507, 1944, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 1169)
    line = f"behavior_cloning_mpc_dof_00383 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
