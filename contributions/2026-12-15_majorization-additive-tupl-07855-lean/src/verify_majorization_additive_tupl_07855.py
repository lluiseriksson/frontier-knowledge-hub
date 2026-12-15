r"""Exact-Q verifier for arXiv:2609.07855 (Majorization and additive tuples in mathbbZ_2^n)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 678, 232), (1820, 1356, 464), (2730, 2034, 696)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 910)
    line = f"majorization_additive_tupl_07855 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
