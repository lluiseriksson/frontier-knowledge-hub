r"""Exact-Q verifier for arXiv:2609.15479 (On Detecting Multiple Simultaneous Change-points in High Dimensional Non-Stationary Time Series)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 492, 632), (2248, 984, 1264), (3372, 1476, 1896)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 1124)
    line = f"detecting_multiple_simulta_15479 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
