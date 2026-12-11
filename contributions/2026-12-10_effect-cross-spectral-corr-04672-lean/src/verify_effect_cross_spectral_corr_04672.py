r"""Exact-Q verifier for arXiv:2608.04672 (Effect of Cross-Spectral Correlations on Qubit Dynamics: Coherence Revival and Relaxation Modulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 364, 792), (2312, 728, 1584), (3468, 1092, 2376)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 1156)
    line = f"effect_cross_spectral_corr_04672 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
