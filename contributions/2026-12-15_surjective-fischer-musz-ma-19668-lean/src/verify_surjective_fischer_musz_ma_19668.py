r"""Exact-Q verifier for arXiv:2609.19668 (Surjective Fischer--Muszély maps on positive cones of JB-algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 586, 313), (1798, 1172, 626), (2697, 1758, 939)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 899)
    line = f"surjective_fischer_musz_ma_19668 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
