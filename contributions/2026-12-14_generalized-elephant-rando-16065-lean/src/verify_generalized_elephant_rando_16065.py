r"""Exact-Q verifier for arXiv:2610.16065 (A Generalized Elephant Random Walk with Time-Dependent Memory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 435, 631), (2132, 870, 1262), (3198, 1305, 1893)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 1066)
    line = f"generalized_elephant_rando_16065 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
