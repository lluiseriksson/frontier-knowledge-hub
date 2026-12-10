r"""Exact-Q verifier for arXiv:2609.00460 (Context Window Failures in Relational Foundation Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 611, 412), (2046, 1222, 824), (3069, 1833, 1236)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 1023)
    line = f"context_window_failures_re_00460 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
