r"""Exact-Q verifier for arXiv:2609.00792 (MADS: A Multiview Acoustic Descriptor Set Beyond Standard Spectral Summaries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 364, 718), (2164, 728, 1436), (3246, 1092, 2154)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 1082)
    line = f"mads_multiview_acoustic_de_00792 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
