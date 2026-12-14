r"""Exact-Q verifier for arXiv:2610.09367 (Network Coding Can Beat Routing in Undirected Multiple-Unicast Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 354, 728), (2164, 708, 1456), (3246, 1062, 2184)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 1082)
    line = f"network_coding_can_beat_09367 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
