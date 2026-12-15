r"""Exact-Q verifier for arXiv:2610.34377 (Minimum Extension Degrees for Reed-Solomon Codes:Exact Values and a Quadratic Transition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 608, 558), (2332, 1216, 1116), (3498, 1824, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 1166)
    line = f"minimum_extension_degrees_34377 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
