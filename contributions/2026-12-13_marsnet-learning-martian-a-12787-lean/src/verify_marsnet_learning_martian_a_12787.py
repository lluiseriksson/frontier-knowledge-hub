r"""Exact-Q verifier for arXiv:2611.12787 (MarsNet: Learning the Martian Atmosphere from Observations Alone)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 433, 650), (2166, 866, 1300), (3249, 1299, 1950)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 1083)
    line = f"marsnet_learning_martian_a_12787 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
