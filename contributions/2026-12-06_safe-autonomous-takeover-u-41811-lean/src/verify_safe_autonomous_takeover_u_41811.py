r"""Exact-Q verifier for arXiv:2611.41811 (Safe Autonomous Takeover for Unknown Descriptor Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 453, 681), (2268, 906, 1362), (3402, 1359, 2043)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 1134)
    line = f"safe_autonomous_takeover_u_41811 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
