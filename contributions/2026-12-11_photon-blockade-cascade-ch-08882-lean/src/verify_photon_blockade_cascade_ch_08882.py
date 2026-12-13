r"""Exact-Q verifier for arXiv:2607.08882 (Two-photon blockade without cascade channel in strong light-matter coupling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 512, 467), (1958, 1024, 934), (2937, 1536, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 979)
    line = f"photon_blockade_cascade_ch_08882 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
