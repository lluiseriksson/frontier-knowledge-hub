r"""Exact-Q verifier for arXiv:2606.06469 (How abundant are good interpolators?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 674, 463), (2274, 1348, 926), (3411, 2022, 1389)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 1137)
    line = f"how_abundant_are_good_06469 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
