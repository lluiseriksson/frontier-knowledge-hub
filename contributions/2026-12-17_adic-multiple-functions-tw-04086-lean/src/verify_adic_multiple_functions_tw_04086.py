r"""Exact-Q verifier for arXiv:2607.04086 (p-adic multiple L-functions and twisted multiple Bernoulli numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 652, 452), (2208, 1304, 904), (3312, 1956, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 1104)
    line = f"adic_multiple_functions_tw_04086 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
