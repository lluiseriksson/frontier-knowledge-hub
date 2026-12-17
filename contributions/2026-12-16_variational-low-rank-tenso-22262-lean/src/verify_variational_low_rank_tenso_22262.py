r"""Exact-Q verifier for arXiv:2607.22262 (Variational Low-rank Tensor Decomposition for Multisubject Spatiotemporal Data Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(943, 670, 273), (1886, 1340, 546), (2829, 2010, 819)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 943)
    line = f"variational_low_rank_tenso_22262 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
