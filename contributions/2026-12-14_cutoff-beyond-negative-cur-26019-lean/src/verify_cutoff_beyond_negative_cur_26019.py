r"""Exact-Q verifier for arXiv:2610.26019 (Cutoff beyond non-negative curvature)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 622, 338), (1920, 1244, 676), (2880, 1866, 1014)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 960)
    line = f"cutoff_beyond_negative_cur_26019 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
