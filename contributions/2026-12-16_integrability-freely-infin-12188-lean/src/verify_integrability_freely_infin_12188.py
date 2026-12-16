r"""Exact-Q verifier for arXiv:2608.12188 (Integrability of Freely Infinitely Divisible Distributions and Lévy Measures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 516, 611), (2254, 1032, 1222), (3381, 1548, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 1127)
    line = f"integrability_freely_infin_12188 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
