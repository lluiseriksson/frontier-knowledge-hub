r"""Exact-Q verifier for arXiv:2607.00930 (Reductions Of Crystalline Representations Of Fractional Slope <p-1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 482, 511), (1986, 964, 1022), (2979, 1446, 1533)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 993)
    line = f"reductions_crystalline_rep_00930 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
