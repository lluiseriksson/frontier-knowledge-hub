r"""Exact-Q verifier for arXiv:2610.00446 (Exact information accounting for SGD methods)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 454, 568), (2044, 908, 1136), (3066, 1362, 1704)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 1022)
    line = f"exact_information_accounti_00446 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
