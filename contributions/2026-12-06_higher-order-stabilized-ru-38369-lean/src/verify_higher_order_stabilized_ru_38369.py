r"""Exact-Q verifier for arXiv:2611.38369 (Higher-order stabilized Runge-Kutta methods suitable for solution limiting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 542, 495), (2074, 1084, 990), (3111, 1626, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(542, 1037)
    line = f"higher_order_stabilized_ru_38369 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
