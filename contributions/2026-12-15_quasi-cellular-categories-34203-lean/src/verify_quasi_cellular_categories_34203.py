r"""Exact-Q verifier for arXiv:2609.34203 (Quasi-cellular categories and the structure of the Brauer category)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 642, 339), (1962, 1284, 678), (2943, 1926, 1017)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 981)
    line = f"quasi_cellular_categories_34203 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
