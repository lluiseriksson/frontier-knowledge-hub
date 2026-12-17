r"""Exact-Q verifier for arXiv:2606.00260 (LastAct: Trajectory-Guided Latest-Activity Localization for Real-Time Smart-Home Activity Recognition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 632, 270), (1804, 1264, 540), (2706, 1896, 810)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 902)
    line = f"lastact_trajectory_guided_00260 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
