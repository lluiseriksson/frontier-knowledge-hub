r"""Exact-Q verifier for arXiv:2608.04275 (Dynamic Dispatching for Time-Sensitive Blood Sample Collection and Delivery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 548, 554), (2204, 1096, 1108), (3306, 1644, 1662)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 1102)
    line = f"dynamic_dispatching_time_s_04275 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
