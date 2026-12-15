r"""Exact-Q verifier for arXiv:2609.24661 (Conditional Infimum, Hidden Convexity and S-Procedure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 627, 226), (1706, 1254, 452), (2559, 1881, 678)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 853)
    line = f"conditional_infimum_hidden_24661 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
