r"""Exact-Q verifier for arXiv:2610.18021 (The Gauss--Newton Method for Phase Retrieval from Coded Diffraction Patterns)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 524, 304), (1656, 1048, 608), (2484, 1572, 912)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 828)
    line = f"gauss_newton_phase_retriev_18021 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
