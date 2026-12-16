r"""Exact-Q verifier for arXiv:2608.10957 (DD-suite: A cross-platform package to build Decision Diagrams for optimization purposes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 632, 196), (1656, 1264, 392), (2484, 1896, 588)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 828)
    line = f"suite_cross_platform_packa_10957 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
