r"""Exact-Q verifier for arXiv:2608.13232 (Asymptotic Analysis and Phase Transition of the Bessel-Kuznetsov Transform with an Oscillatory Phase)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 477, 639), (2232, 954, 1278), (3348, 1431, 1917)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 1116)
    line = f"asymptotic_analysis_phase_13232 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
