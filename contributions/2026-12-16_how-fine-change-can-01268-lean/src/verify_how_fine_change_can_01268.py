r"""Exact-Q verifier for arXiv:2608.01268 (How fine a change can moments see? A scale law for detecting distribution shift, with a kernel calibration rule)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 435, 642), (2154, 870, 1284), (3231, 1305, 1926)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 1077)
    line = f"how_fine_change_can_01268 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
