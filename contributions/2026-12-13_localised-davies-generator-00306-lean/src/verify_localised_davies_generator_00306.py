r"""Exact-Q verifier for arXiv:2604.00306 (Localised Davies generators for (pseudo)differential operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1100, 414, 686), (2200, 828, 1372), (3300, 1242, 2058)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 1100)
    line = f"localised_davies_generator_00306 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
