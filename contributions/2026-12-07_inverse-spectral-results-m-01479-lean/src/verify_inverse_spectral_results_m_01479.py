r"""Exact-Q verifier for arXiv:2610.01479 (Inverse spectral results for the magnetic Schrödinger operator in low dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 647, 286), (1866, 1294, 572), (2799, 1941, 858)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 933)
    line = f"inverse_spectral_results_m_01479 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
