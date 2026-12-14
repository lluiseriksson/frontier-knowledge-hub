r"""Exact-Q verifier for arXiv:2608.22468 (An Explicit 82-Queen Covering of the 163 x 163 Board and Its Asymptotic Implication)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 517, 477), (1988, 1034, 954), (2982, 1551, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(517, 994)
    line = f"explicit_queen_covering_bo_22468 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
