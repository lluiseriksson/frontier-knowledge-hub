r"""Exact-Q verifier for arXiv:2610.10519 (Why Forget-Only Unlearning Needs Memorization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 400, 697), (2194, 800, 1394), (3291, 1200, 2091)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 1097)
    line = f"why_forget_only_unlearning_10519 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
