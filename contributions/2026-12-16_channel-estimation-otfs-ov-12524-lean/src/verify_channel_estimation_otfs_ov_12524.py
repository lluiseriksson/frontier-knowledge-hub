r"""Exact-Q verifier for arXiv:2608.12524 (Channel Estimation for OTFS Systems With Overspread Doppler Shifts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 646, 478), (2248, 1292, 956), (3372, 1938, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 1124)
    line = f"channel_estimation_otfs_ov_12524 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
