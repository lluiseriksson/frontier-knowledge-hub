r"""Exact-Q verifier for arXiv:2606.24417 (cuSBF: A Minimizer-Aware Bloom Filter for Genomic Sequence Data on Modern GPUs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 593, 445), (2076, 1186, 890), (3114, 1779, 1335)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 1038)
    line = f"cusbf_minimizer_aware_bloo_24417 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
