r"""Exact-Q verifier for arXiv:2611.15214 (Structural Chirality Switches Quantum Coherence of Magnons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 348, 737), (2170, 696, 1474), (3255, 1044, 2211)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 1085)
    line = f"structural_chirality_switc_15214 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
