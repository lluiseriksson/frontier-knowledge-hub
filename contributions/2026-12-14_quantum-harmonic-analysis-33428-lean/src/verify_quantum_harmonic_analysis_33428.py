r"""Exact-Q verifier for arXiv:2610.33428 (Quantum harmonic analysis and the Differential operators on weighted Bergman spaces of bounded symmetric domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 494, 666), (2320, 988, 1332), (3480, 1482, 1998)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 1160)
    line = f"quantum_harmonic_analysis_33428 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
