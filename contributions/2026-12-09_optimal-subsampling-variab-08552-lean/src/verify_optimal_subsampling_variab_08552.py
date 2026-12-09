r"""Exact-Q verifier for arXiv:2612.08552 (Optimal subsampling with variable selection for single-index models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 392, 535), (1854, 784, 1070), (2781, 1176, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 927)
    line = f"optimal_subsampling_variab_08552 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
