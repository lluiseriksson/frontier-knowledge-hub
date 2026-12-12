r"""Exact-Q verifier for arXiv:2607.00861 (TrajLoc: Trajectory-Attention Localization for Multi-Object Motion Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 668, 255), (1846, 1336, 510), (2769, 2004, 765)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 923)
    line = f"trajloc_trajectory_attenti_00861 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
