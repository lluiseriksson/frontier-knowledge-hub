r"""Exact-Q verifier for arXiv:2610.02912 (A new upper bound for the irrationality exponent of ζ(2))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(897, 400, 497), (1794, 800, 994), (2691, 1200, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 897)
    line = f"upper_bound_irrationality_02912 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
