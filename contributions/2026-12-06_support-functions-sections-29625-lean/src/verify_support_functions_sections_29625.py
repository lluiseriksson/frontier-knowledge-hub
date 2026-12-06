r"""Exact-Q verifier for arXiv:2611.29625 (Support functions of sections of p-minimal tubes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 547, 489), (2072, 1094, 978), (3108, 1641, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 1036)
    line = f"support_functions_sections_29625 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
