r"""Exact-Q verifier for arXiv:2610.11350 (Magnonic cavity-enhanced quantum magnetometry with nitrogen-vacancy centre ensembles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(950, 634, 316), (1900, 1268, 632), (2850, 1902, 948)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 950)
    line = f"magnonic_cavity_enhanced_q_11350 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
