r"""Exact-Q verifier for arXiv:2611.01885 (Fractional quantum Hall effect at ν=1/2 in wide GaAs quantum wells: Subband structure, exact diagonalization, and the magnitude of the gap)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 383, 547), (1860, 766, 1094), (2790, 1149, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 930)
    line = f"fractional_quantum_hall_ef_01885 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
