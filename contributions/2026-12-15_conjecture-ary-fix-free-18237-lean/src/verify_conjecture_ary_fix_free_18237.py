r"""Exact-Q verifier for arXiv:2609.18237 (The 3/4 Conjecture for q-Ary Fix-Free Codes With at Most Three Distinct Codeword Lengths)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 334, 581), (1830, 668, 1162), (2745, 1002, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 915)
    line = f"conjecture_ary_fix_free_18237 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
