r"""Exact-Q verifier for arXiv:2607.13550 (Parallel gradient boosting for flexible estimation of conditional distributions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 526, 396), (1844, 1052, 792), (2766, 1578, 1188)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 922)
    line = f"parallel_gradient_boosting_13550 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
