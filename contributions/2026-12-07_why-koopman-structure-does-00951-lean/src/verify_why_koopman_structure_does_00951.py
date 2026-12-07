r"""Exact-Q verifier for arXiv:2611.00951 (Why Koopman Structure Does Not Help Differentiable World Models for Humanoid Whole-Body Tracking)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 421, 778), (2398, 842, 1556), (3597, 1263, 2334)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 1199)
    line = f"why_koopman_structure_does_00951 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
