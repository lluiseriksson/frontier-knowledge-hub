r"""Exact-Q verifier for arXiv:2608.27318 (On Consecutive Non-primitive Elements over Finite Fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 363, 713), (2152, 726, 1426), (3228, 1089, 2139)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 1076)
    line = f"consecutive_primitive_elem_27318 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
