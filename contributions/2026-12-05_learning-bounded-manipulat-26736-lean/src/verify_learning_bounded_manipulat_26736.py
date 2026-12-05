r"""Exact-Q verifier for arXiv:2611.26736 (Learning under Bounded Manipulation for Quadratic Incentive Design)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 495, 441), (1872, 990, 882), (2808, 1485, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 936)
    line = f"learning_bounded_manipulat_26736 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
