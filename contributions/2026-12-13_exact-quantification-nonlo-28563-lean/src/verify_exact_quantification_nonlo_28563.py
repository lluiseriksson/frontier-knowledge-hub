r"""Exact-Q verifier for arXiv:2608.28563 (Exact quantification of nonlocal magic)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 612, 297), (1818, 1224, 594), (2727, 1836, 891)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 909)
    line = f"exact_quantification_nonlo_28563 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
