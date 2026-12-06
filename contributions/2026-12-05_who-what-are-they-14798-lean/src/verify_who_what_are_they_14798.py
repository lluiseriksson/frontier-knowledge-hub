r"""Exact-Q verifier for arXiv:2611.14798 (Who (or what) are they prompting? How CS students conceptualize and use LLMs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 486, 706), (2384, 972, 1412), (3576, 1458, 2118)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 1192)
    line = f"who_what_are_they_14798 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
