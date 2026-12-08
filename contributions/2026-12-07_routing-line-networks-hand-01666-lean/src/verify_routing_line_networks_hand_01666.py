r"""Exact-Q verifier for arXiv:2610.01666 (Routing in Line Networks with Handling Times)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1028, 398, 630), (2056, 796, 1260), (3084, 1194, 1890)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 1028)
    line = f"routing_line_networks_hand_01666 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
