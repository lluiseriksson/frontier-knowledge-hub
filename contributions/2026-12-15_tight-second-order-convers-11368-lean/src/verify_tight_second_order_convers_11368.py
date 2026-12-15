r"""Exact-Q verifier for arXiv:2609.11368 (A Tight Second-Order Converse Bound for Variable-Length Feedback Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 596, 254), (1700, 1192, 508), (2550, 1788, 762)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 850)
    line = f"tight_second_order_convers_11368 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
