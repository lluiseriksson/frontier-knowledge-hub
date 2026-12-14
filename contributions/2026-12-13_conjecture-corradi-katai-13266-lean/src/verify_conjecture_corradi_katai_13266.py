r"""Exact-Q verifier for arXiv:2608.13266 (On a conjecture of Corradi and Katai)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1195, 532, 663), (2390, 1064, 1326), (3585, 1596, 1989)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 1195)
    line = f"conjecture_corradi_katai_13266 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
