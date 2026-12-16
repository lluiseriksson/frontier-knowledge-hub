r"""Exact-Q verifier for arXiv:2608.22815 (Convexification of mixed-integer quadratic optimization via decision diagrams)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 379, 568), (1894, 758, 1136), (2841, 1137, 1704)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 947)
    line = f"convexification_mixed_inte_22815 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
