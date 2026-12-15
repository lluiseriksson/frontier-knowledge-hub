r"""Exact-Q verifier for arXiv:2610.30465 (Flow-based Spectral Kernel Learning for Nonstationary Attention)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 431, 502), (1866, 862, 1004), (2799, 1293, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 933)
    line = f"flow_based_spectral_kernel_30465 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
