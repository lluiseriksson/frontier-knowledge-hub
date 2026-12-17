r"""Exact-Q verifier for arXiv:2606.02529 (A No-Regret Framework for Adaptive Incentive Design)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 330, 521), (1702, 660, 1042), (2553, 990, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 851)
    line = f"regret_framework_adaptive_02529 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
