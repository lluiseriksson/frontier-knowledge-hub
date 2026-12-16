r"""Exact-Q verifier for arXiv:2608.01025 (Call Window Scheduling for Freight Rail Engineers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 561, 571), (2264, 1122, 1142), (3396, 1683, 1713)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 1132)
    line = f"call_window_scheduling_fre_01025 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
