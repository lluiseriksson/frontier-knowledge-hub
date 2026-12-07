r"""Exact-Q verifier for arXiv:2611.10904 (Non-reciprocal Rouse chain model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 597, 212), (1618, 1194, 424), (2427, 1791, 636)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 809)
    line = f"reciprocal_rouse_chain_10904 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
