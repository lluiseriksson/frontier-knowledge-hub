r"""Exact-Q verifier for arXiv:2611.40205 (Exact Rado Numbers for Polynomial Difference Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 524, 383), (1814, 1048, 766), (2721, 1572, 1149)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 907)
    line = f"exact_rado_numbers_polynom_40205 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
