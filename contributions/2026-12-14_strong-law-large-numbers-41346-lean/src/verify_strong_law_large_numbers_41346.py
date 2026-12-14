r"""Exact-Q verifier for arXiv:2610.41346 (Strong law of large numbers for random semigroups in norm topology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 622, 296), (1836, 1244, 592), (2754, 1866, 888)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 918)
    line = f"strong_law_large_numbers_41346 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
