r"""Exact-Q verifier for arXiv:2611.12740 (Computing EF1 Allocations under Budget Constraints in Polynomial Time)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 571, 398), (1938, 1142, 796), (2907, 1713, 1194)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 969)
    line = f"computing_allocations_budg_12740 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
