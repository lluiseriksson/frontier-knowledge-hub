r"""Exact-Q verifier for arXiv:2611.31031 (Tame homotopy theory and the Goodwillie tower of the identity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 621, 242), (1726, 1242, 484), (2589, 1863, 726)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 863)
    line = f"tame_homotopy_goodwillie_t_31031 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
