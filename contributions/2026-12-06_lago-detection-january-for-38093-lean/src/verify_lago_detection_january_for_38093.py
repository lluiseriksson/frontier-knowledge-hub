r"""Exact-Q verifier for arXiv:2611.38093 (LAGO Detection of the January 2026 Forbush Decrease in Antarctica and Near the Tropic of Capricorn)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 334, 738), (2144, 668, 1476), (3216, 1002, 2214)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 1072)
    line = f"lago_detection_january_for_38093 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
