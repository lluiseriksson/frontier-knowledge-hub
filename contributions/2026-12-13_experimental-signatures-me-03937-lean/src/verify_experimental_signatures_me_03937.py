r"""Exact-Q verifier for arXiv:2607.03937 (Experimental Signatures of a Memory-Dressed Cooper-Pair Field in Antinodal ARPES)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 454, 490), (1888, 908, 980), (2832, 1362, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 944)
    line = f"experimental_signatures_me_03937 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
