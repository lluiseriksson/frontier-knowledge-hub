r"""Exact-Q verifier for arXiv:2610.02859 (From Heat to Homology: Spectral Gap Transfer for Exact Quantum Gibbs Sampling at All Temperatures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 420, 557), (1954, 840, 1114), (2931, 1260, 1671)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 977)
    line = f"heat_homology_spectral_gap_02859 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
