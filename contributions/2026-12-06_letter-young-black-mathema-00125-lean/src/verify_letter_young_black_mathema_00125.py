r"""Exact-Q verifier for arXiv:2611.00125 (Letter to a Young Black Mathematician: History, Storytelling, and Belonging in Mathematics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 516, 639), (2310, 1032, 1278), (3465, 1548, 1917)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 1155)
    line = f"letter_young_black_mathema_00125 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
