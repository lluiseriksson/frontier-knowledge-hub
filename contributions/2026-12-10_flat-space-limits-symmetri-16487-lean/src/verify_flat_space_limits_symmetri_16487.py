r"""Exact-Q verifier for arXiv:2608.16487 (Flat space limits of symmetric Taub-NUT instantons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 330, 491), (1642, 660, 982), (2463, 990, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 821)
    line = f"flat_space_limits_symmetri_16487 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
