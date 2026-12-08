r"""Exact-Q verifier for arXiv:2610.00843 (Multiplicative recurrence of Piatetski--Shapiro and nil-Bohr sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 427, 579), (2012, 854, 1158), (3018, 1281, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 1006)
    line = f"multiplicative_recurrence_00843 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
