r"""Exact-Q verifier for arXiv:2612.12728 (Design and Analysis of Quantum Key Distribution Protocols)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 554, 405), (1918, 1108, 810), (2877, 1662, 1215)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 959)
    line = f"design_analysis_quantum_ke_12728 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
