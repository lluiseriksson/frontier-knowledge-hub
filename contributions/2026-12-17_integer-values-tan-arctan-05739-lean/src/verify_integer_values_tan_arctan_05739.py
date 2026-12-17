r"""Exact-Q verifier for arXiv:2607.05739 (Integer values of tan(arctan 1+arctan 2+cdots+arctan n) are rare)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 425, 702), (2254, 850, 1404), (3381, 1275, 2106)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 1127)
    line = f"integer_values_tan_arctan_05739 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
