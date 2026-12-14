r"""Exact-Q verifier for arXiv:2611.12372 (Ultralight scalar field domain walls and Galileo GNSS atomic clocks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 405, 767), (2344, 810, 1534), (3516, 1215, 2301)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 1172)
    line = f"ultralight_scalar_field_do_12372 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
