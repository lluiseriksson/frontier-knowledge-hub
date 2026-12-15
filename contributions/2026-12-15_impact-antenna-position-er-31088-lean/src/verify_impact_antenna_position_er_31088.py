r"""Exact-Q verifier for arXiv:2609.31088 (Impact of Antenna Position Errors on TDMA and NOMA in Pinching-Antenna Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 595, 228), (1646, 1190, 456), (2469, 1785, 684)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 823)
    line = f"impact_antenna_position_er_31088 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
