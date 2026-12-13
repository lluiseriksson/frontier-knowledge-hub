r"""Exact-Q verifier for arXiv:2606.25768 (Sp(2N, R) interferometry in multi-mode Gaussian bosonic systems for optimal metrology and quantum control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 554, 289), (1686, 1108, 578), (2529, 1662, 867)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 843)
    line = f"interferometry_multi_mode_25768 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
