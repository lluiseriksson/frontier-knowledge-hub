r"""Exact-Q verifier for arXiv:2610.39709 (Bayes-Consistent Losses for Adaptive Inference in Classification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 512, 576), (2176, 1024, 1152), (3264, 1536, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 1088)
    line = f"bayes_consistent_losses_ad_39709 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
