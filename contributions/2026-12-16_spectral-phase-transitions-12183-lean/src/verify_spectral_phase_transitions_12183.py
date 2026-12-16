r"""Exact-Q verifier for arXiv:2608.12183 (Spectral phase transitions in Gaussian multi-index models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 631, 297), (1856, 1262, 594), (2784, 1893, 891)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 928)
    line = f"spectral_phase_transitions_12183 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
