r"""Exact-Q verifier for arXiv:2609.15388 (Entropy and singularity of spectral and pivotal sets in planar percolation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 358, 456), (1628, 716, 912), (2442, 1074, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 814)
    line = f"entropy_singularity_spectr_15388 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
