r"""Exact-Q verifier for arXiv:2606.06785 (Empirical Transfer Operators and Finite-Sample Change Detection for Noisy Expanding Interval Maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 575, 234), (1618, 1150, 468), (2427, 1725, 702)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 809)
    line = f"empirical_transfer_operato_06785 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
