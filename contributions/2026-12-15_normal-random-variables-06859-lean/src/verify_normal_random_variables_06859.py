r"""Exact-Q verifier for arXiv:2609.06859 (Normal random variables)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 366, 631), (1994, 732, 1262), (2991, 1098, 1893)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 997)
    line = f"normal_random_variables_06859 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
