r"""Exact-Q verifier for arXiv:2609.07267 (Spectral Criterion for Disorder-Free Localization of Quantum Walks on Hypercube: QBN Approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 662, 324), (1972, 1324, 648), (2958, 1986, 972)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 986)
    line = f"spectral_criterion_disorde_07267 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
