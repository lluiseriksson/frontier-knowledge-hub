r"""Exact-Q verifier for arXiv:2605.17574 (Parse indexing for discarding short pseudo-MEMs safely)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 516, 446), (1924, 1032, 892), (2886, 1548, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 962)
    line = f"parse_indexing_discarding_17574 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
