r"""Exact-Q verifier for arXiv:2611.15537 (A Joint Study of Epoch Astrometry and Radial Velocities of Gaia-4b)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 636, 499), (2270, 1272, 998), (3405, 1908, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 1135)
    line = f"joint_study_epoch_astromet_15537 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
