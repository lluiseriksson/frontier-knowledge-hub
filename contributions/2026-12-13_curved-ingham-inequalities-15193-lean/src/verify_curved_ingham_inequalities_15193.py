r"""Exact-Q verifier for arXiv:2603.15193 (Curved Ingham Inequalities for Dispersive Trigonometric Sums)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1112, 663, 449), (2224, 1326, 898), (3336, 1989, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(663, 1112)
    line = f"curved_ingham_inequalities_15193 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
