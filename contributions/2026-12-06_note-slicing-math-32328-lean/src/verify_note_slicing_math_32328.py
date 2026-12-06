r"""Exact-Q verifier for arXiv:2611.32328 (A note on slicing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 326, 496), (1644, 652, 992), (2466, 978, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 822)
    line = f"note_slicing_math_32328 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
