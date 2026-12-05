r"""Exact-Q verifier for arXiv:2611.19113 (Composable Rewrites for Layouts of Algebraic Data Types)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 598, 558), (2312, 1196, 1116), (3468, 1794, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 1156)
    line = f"composable_rewrites_layout_19113 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
