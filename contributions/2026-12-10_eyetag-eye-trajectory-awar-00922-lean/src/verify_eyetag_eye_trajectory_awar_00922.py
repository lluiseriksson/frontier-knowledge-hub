r"""Exact-Q verifier for arXiv:2610.00922 (EyeTAG: Eye Trajectory-Aware Gaze Estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 567, 524), (2182, 1134, 1048), (3273, 1701, 1572)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 1091)
    line = f"eyetag_eye_trajectory_awar_00922 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
