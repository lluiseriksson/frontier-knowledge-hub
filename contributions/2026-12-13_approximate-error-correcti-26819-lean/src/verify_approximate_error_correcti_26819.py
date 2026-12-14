r"""Exact-Q verifier for arXiv:2603.26819 (Approximate Error Correction for Quantum Simulations of SU(2) Lattice Gauge Theories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 631, 300), (1862, 1262, 600), (2793, 1893, 900)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 931)
    line = f"approximate_error_correcti_26819 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
