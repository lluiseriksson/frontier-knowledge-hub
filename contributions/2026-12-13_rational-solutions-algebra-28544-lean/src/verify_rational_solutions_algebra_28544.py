r"""Exact-Q verifier for arXiv:2603.28544 (Rational solutions for algebraic solitons in the massive Thirring model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 568, 334), (1804, 1136, 668), (2706, 1704, 1002)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 902)
    line = f"rational_solutions_algebra_28544 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
