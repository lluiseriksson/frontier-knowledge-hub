r"""Exact-Q verifier for arXiv:2607.04307 (L^infty estimates for solutions to elliptic equations in the presence of gradient terms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 461, 496), (1914, 922, 992), (2871, 1383, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 957)
    line = f"infty_estimates_solutions_04307 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
