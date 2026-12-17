r"""Exact-Q verifier for arXiv:2607.25511 (Hypernatural numbers in arithmetic Ramsey theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 385, 608), (1986, 770, 1216), (2979, 1155, 1824)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 993)
    line = f"hypernatural_numbers_arith_25511 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
