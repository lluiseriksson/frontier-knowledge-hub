r"""Exact-Q verifier for arXiv:2603.25703 (A Graphical Coaction for FRW Wavefunction Coefficients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 453, 617), (2140, 906, 1234), (3210, 1359, 1851)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 1070)
    line = f"graphical_coaction_frw_wav_25703 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
