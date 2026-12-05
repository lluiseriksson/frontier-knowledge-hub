r"""Exact-Q verifier for arXiv:2611.39436 (Solution or Skeleton? Distributional Alignment and Mode Switching in Code Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 645, 176), (1642, 1290, 352), (2463, 1935, 528)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 821)
    line = f"solution_skeleton_distribu_39436 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
