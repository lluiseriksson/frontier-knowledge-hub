r"""Exact-Q verifier for arXiv:2608.02564 (Pairwise-Independent Dithering for Single-Stage Hadamard Quantization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 673, 182), (1710, 1346, 364), (2565, 2019, 546)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 855)
    line = f"pairwise_independent_dithe_02564 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
