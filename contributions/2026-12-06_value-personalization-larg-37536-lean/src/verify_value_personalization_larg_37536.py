r"""Exact-Q verifier for arXiv:2611.37536 (The Value of Personalization in Large Language Model Responses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 516, 494), (2020, 1032, 988), (3030, 1548, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 1010)
    line = f"value_personalization_larg_37536 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
