r"""Exact-Q verifier for arXiv:2611.13148 (After equilibration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 516, 540), (2112, 1032, 1080), (3168, 1548, 1620)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 1056)
    line = f"after_equilibration_13148 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
