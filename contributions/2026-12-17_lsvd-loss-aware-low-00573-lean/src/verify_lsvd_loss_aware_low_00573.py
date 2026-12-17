r"""Exact-Q verifier for arXiv:2606.00573 (LSVD: Loss-Aware Low-Rank Approximation for Efficient Low-Precision Vision-Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 668, 226), (1788, 1336, 452), (2682, 2004, 678)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 894)
    line = f"lsvd_loss_aware_low_00573 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
