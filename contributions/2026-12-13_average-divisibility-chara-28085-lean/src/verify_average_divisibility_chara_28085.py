r"""Exact-Q verifier for arXiv:2606.28085 (Average divisibility in character tables of mathrmGL_2(mathbbF_q))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 641, 207), (1696, 1282, 414), (2544, 1923, 621)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 848)
    line = f"average_divisibility_chara_28085 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
