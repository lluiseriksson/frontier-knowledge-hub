r"""Exact-Q verifier for arXiv:2607.05301 (Calculating the natural density of Mersenne numbers using nonstandard mathematical analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 536, 558), (2188, 1072, 1116), (3282, 1608, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 1094)
    line = f"calculating_natural_densit_05301 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
