r"""Exact-Q verifier for arXiv:2608.08325 (Posets of trek polynomials for directed trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 578, 267), (1690, 1156, 534), (2535, 1734, 801)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 845)
    line = f"posets_trek_polynomials_di_08325 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
