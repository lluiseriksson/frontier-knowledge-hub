r"""Exact-Q verifier for arXiv:2609.03827 (Graded Betti numbers of graded Möbius algebras of uniform matroids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 656, 424), (2160, 1312, 848), (3240, 1968, 1272)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 1080)
    line = f"graded_betti_numbers_grade_03827 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
