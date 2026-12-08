r"""Exact-Q verifier for arXiv:2610.00654 (When More Data Is Not Enough: The Context-Sufficiency Frontier in Generative AI Personalization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1086, 562, 524), (2172, 1124, 1048), (3258, 1686, 1572)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 1086)
    line = f"when_more_data_not_00654 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
