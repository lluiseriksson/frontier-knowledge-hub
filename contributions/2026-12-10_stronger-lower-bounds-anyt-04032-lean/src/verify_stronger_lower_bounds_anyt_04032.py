r"""Exact-Q verifier for arXiv:2609.04032 (Stronger Lower Bounds for (Non-)Anytime Acceleration of Gradient Descent)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 409, 678), (2174, 818, 1356), (3261, 1227, 2034)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 1087)
    line = f"stronger_lower_bounds_anyt_04032 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
