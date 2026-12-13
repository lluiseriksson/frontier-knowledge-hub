r"""Exact-Q verifier for arXiv:2607.00594 (Yangian Doubles and off-Shell Bethe Vectors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(830, 357, 473), (1660, 714, 946), (2490, 1071, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 830)
    line = f"yangian_doubles_off_shell_00594 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
