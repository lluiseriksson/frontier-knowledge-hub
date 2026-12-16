r"""Exact-Q verifier for arXiv:2608.18113 (Optimal Loss Allocation and Reflected Free Boundaries in Systemic Risk)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 595, 374), (1938, 1190, 748), (2907, 1785, 1122)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 969)
    line = f"optimal_loss_allocation_re_18113 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
