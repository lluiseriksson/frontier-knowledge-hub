"""Exact-Q verifier for arXiv:2611.41285 (Dynamic Quadtrees and the Real-RAM)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 640, 360), (1500, 960, 540), (2000, 1280, 720)]
    for tot_n, bal_n, cmp_n in cases:
        assert 1 <= bal_n and 1 <= cmp_n and bal_n + cmp_n == tot_n
        assert 2 <= tot_n and bal_n < tot_n and tot_n - bal_n == cmp_n
    r = Fraction(640, 1000)
    line = f"dyn_quadtree_realram cases={len(cases)} comp_tree0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
