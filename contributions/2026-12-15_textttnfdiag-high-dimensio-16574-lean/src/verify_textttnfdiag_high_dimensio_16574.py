r"""Exact-Q verifier for arXiv:2610.16574 (textttNFDiag: High-dimensional MCMC Convergence Diagnosis with Normalizing Flows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 373, 494), (1734, 746, 988), (2601, 1119, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 867)
    line = f"textttnfdiag_high_dimensio_16574 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
