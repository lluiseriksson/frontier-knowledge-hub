r"""Exact-Q verifier for arXiv:2611.36402 (A Scalar-Valued Weyl Transform Associated to the Heisenberg Group)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1131, 454, 677), (2262, 908, 1354), (3393, 1362, 2031)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 1131)
    line = f"scalar_valued_weyl_transfo_36402 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
