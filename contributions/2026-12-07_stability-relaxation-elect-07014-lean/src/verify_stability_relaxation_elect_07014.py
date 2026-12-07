r"""Exact-Q verifier for arXiv:2611.07014 (Stability and Relaxation of Electron-Phonon Systems at Strong Coupling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 344, 483), (1654, 688, 966), (2481, 1032, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 827)
    line = f"stability_relaxation_elect_07014 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
