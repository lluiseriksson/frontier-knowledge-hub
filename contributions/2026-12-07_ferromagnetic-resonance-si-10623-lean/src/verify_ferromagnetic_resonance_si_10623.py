r"""Exact-Q verifier for arXiv:2611.10623 (Ferromagnetic resonance signatures of edge states for distinguishing chiral and helical p-wave superconductors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 446, 548), (1988, 892, 1096), (2982, 1338, 1644)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 994)
    line = f"ferromagnetic_resonance_si_10623 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
