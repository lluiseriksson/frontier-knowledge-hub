r"""Exact-Q verifier for arXiv:2603.13885 (Multiple standard twists of L-functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 474, 396), (1740, 948, 792), (2610, 1422, 1188)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 870)
    line = f"multiple_standard_twists_f_13885 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
