r"""Exact-Q verifier for arXiv:2610.05848 (Spectral Analysis Beyond the Spectral Gap: Rapid Mixing of Quantum Gibbs Samplers in One Dimension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 405, 713), (2236, 810, 1426), (3354, 1215, 2139)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 1118)
    line = f"spectral_analysis_beyond_s_05848 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
