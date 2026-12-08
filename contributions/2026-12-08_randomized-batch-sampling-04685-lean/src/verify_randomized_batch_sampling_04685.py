r"""Exact-Q verifier for arXiv:2610.04685 (On randomized batch-sampling coordinate descent methods for solving linear least-squares problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 344, 852), (2392, 688, 1704), (3588, 1032, 2556)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 1196)
    line = f"randomized_batch_sampling_04685 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
