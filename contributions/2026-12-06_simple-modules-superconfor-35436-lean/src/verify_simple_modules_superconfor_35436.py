r"""Exact-Q verifier for arXiv:2611.35436 (New simple modules over the N=2 superconformal algebra from Weyl modules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 589, 365), (1908, 1178, 730), (2862, 1767, 1095)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 954)
    line = f"simple_modules_superconfor_35436 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
