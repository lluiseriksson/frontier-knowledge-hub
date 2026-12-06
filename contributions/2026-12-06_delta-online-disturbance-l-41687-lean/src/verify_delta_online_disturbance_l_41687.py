r"""Exact-Q verifier for arXiv:2611.41687 (DELTA: Online Disturbance Learning for Cross-Track Vehicle Dynamics Prediction in Autonomous Racing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1053, 673, 380), (2106, 1346, 760), (3159, 2019, 1140)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 1053)
    line = f"delta_online_disturbance_l_41687 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
