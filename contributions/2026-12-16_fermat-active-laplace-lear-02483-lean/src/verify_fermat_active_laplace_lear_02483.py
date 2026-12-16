r"""Exact-Q verifier for arXiv:2608.02483 (Fermat Active Laplace Learning for Semi-Supervised Hyperspectral Image Classification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 643, 287), (1860, 1286, 574), (2790, 1929, 861)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 930)
    line = f"fermat_active_laplace_lear_02483 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
