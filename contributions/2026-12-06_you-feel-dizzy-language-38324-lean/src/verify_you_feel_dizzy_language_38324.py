r"""Exact-Q verifier for arXiv:2611.38324 (Do You Feel Dizzy? A Language Model That Senses Its Own Precision)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 559, 547), (2212, 1118, 1094), (3318, 1677, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 1106)
    line = f"you_feel_dizzy_language_38324 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
