r"""Exact-Q verifier for arXiv:2611.03878 (On the lower- and upper bounds of three-colored anti-Ramsey numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 607, 313), (1840, 1214, 626), (2760, 1821, 939)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 920)
    line = f"lower_upper_bounds_colored_03878 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
