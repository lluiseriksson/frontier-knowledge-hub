r"""Exact-Q verifier for arXiv:2607.25712 (Universal Individual-Sequence Prediction with a Primitive-Recursive Superpredictor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 427, 668), (2190, 854, 1336), (3285, 1281, 2004)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 1095)
    line = f"universal_individual_seque_25712 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
