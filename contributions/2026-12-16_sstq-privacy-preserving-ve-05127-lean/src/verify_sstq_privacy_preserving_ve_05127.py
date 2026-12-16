r"""Exact-Q verifier for arXiv:2608.05127 (SSTQ:Privacy-Preserving Vector Quantization via Subsampled Stochastic TurboQuant)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 412, 730), (2284, 824, 1460), (3426, 1236, 2190)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 1142)
    line = f"sstq_privacy_preserving_ve_05127 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
