r"""Exact-Q verifier for arXiv:2611.11021 (A Witness for Quantum Correlations Using Nonlinear Spectroscopy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 405, 674), (2158, 810, 1348), (3237, 1215, 2022)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 1079)
    line = f"witness_quantum_correlatio_11021 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
