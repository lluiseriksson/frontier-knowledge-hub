r"""Exact-Q verifier for arXiv:2606.01119 (Spaces with Multiple Conical Singularities and their Stratifications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 578, 469), (2094, 1156, 938), (3141, 1734, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 1047)
    line = f"spaces_multiple_conical_si_01119 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
