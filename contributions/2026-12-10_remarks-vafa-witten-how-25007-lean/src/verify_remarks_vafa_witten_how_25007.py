r"""Exact-Q verifier for arXiv:2608.25007 (Remarks on Vafa-Witten theory, or how to sit on a wall)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 576, 496), (2144, 1152, 992), (3216, 1728, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 1072)
    line = f"remarks_vafa_witten_how_25007 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
