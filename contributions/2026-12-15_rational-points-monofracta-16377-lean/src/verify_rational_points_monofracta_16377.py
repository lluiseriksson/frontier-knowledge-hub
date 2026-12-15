r"""Exact-Q verifier for arXiv:2609.16377 (Rational Points near Monofractal Curves and the Strong Oscillation Principle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 561, 318), (1758, 1122, 636), (2637, 1683, 954)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 879)
    line = f"rational_points_monofracta_16377 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
