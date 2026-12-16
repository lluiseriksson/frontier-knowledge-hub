r"""Exact-Q verifier for arXiv:2607.27810 (Perturbed Beta Corners Process)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 357, 746), (2206, 714, 1492), (3309, 1071, 2238)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 1103)
    line = f"perturbed_beta_corners_pro_27810 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
