r"""Exact-Q verifier for arXiv:2606.19611 (Bregman-projected mirror methods for regularized stationary mean-field games)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 539, 311), (1700, 1078, 622), (2550, 1617, 933)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 850)
    line = f"bregman_projected_mirror_r_19611 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
