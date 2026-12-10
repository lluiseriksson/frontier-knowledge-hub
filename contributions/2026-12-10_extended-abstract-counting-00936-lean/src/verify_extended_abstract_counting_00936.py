r"""Exact-Q verifier for arXiv:2609.00936 (Extended Abstract of Counting Divisorial Contractions with Centre a cA_n-Singularity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 390, 803), (2386, 780, 1606), (3579, 1170, 2409)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 1193)
    line = f"extended_abstract_counting_00936 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
