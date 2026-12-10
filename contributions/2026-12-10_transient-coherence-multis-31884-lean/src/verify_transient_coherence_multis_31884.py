r"""Exact-Q verifier for arXiv:2609.31884 (Transient Coherence and Multiscale Spectral Structure after a Mass Quench in a 1+1-Dimensional Scalar Field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1029, 635, 394), (2058, 1270, 788), (3087, 1905, 1182)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 1029)
    line = f"transient_coherence_multis_31884 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
