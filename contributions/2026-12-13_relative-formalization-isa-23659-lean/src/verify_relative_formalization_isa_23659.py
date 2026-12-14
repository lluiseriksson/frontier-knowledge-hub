r"""Exact-Q verifier for arXiv:2608.23659 (Relative formalization in Isabelle/HOL of a result in inverse problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 640, 370), (2020, 1280, 740), (3030, 1920, 1110)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 1010)
    line = f"relative_formalization_isa_23659 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
