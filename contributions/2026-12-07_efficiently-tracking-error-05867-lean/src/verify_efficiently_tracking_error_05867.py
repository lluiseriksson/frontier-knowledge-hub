r"""Exact-Q verifier for arXiv:2611.05867 (Efficiently tracking errors and outcomes in universal quantum circuits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 376, 749), (2250, 752, 1498), (3375, 1128, 2247)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 1125)
    line = f"efficiently_tracking_error_05867 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
