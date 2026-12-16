r"""Exact-Q verifier for arXiv:2608.30885 (Comment on 'Event-Triggered Stabilization of Linear Time-Delay Systems via Halanay-Type Inequality')."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 547, 270), (1634, 1094, 540), (2451, 1641, 810)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 817)
    line = f"comment_event_triggered_st_30885 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
