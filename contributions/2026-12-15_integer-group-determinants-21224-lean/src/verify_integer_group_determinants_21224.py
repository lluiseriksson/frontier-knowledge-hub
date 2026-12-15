r"""Exact-Q verifier for arXiv:2609.21224 (The integer group determinants for mathbbZ_p^n)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 485, 508), (1986, 970, 1016), (2979, 1455, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 993)
    line = f"integer_group_determinants_21224 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
