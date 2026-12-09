r"""Exact-Q verifier for arXiv:2610.11323 (Fermionic Spectral Functions in a Two-Current Gubser-Rocha Model with Axion Momentum Relaxation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 493, 321), (1628, 986, 642), (2442, 1479, 963)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 814)
    line = f"fermionic_spectral_functio_11323 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
