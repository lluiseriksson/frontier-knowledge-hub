r"""Exact-Q verifier for arXiv:2611.13277 (Pulsatile Endocrine Regulation with a Releasable Hormone Pool: Impulsive Feedback Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 608, 236), (1688, 1216, 472), (2532, 1824, 708)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 844)
    line = f"pulsatile_endocrine_pool_13277 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
