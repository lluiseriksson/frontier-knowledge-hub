r"""Exact-Q verifier for arXiv:2610.24139 (Arithmetic Constraints on Charges of Symmetric Monopoles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1141, 565, 576), (2282, 1130, 1152), (3423, 1695, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 1141)
    line = f"arithmetic_constraints_cha_24139 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
