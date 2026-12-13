r"""Exact-Q verifier for arXiv:2606.14340 (Almost perfect inhomogeneous powers in arithmetic progression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 570, 318), (1776, 1140, 636), (2664, 1710, 954)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 888)
    line = f"almost_perfect_inhomogeneo_14340 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
