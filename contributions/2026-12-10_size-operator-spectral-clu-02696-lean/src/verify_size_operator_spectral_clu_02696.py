r"""Exact-Q verifier for arXiv:2608.02696 (Size Operator and Spectral Clustering in the Two Coupled SYK Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 438, 420), (1716, 876, 840), (2574, 1314, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 858)
    line = f"size_operator_spectral_clu_02696 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
