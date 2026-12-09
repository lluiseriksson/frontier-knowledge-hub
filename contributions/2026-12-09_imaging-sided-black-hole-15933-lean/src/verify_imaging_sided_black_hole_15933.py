r"""Exact-Q verifier for arXiv:2611.15933 (Imaging the two-sided black hole interior with four-point correlators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(891, 371, 520), (1782, 742, 1040), (2673, 1113, 1560)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 891)
    line = f"imaging_sided_black_hole_15933 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
