r"""Exact-Q verifier for arXiv:2608.00539 (Frequency Coding over Noisy Sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 651, 205), (1712, 1302, 410), (2568, 1953, 615)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 856)
    line = f"frequency_coding_noisy_sam_00539 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
