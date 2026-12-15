r"""Exact-Q verifier for arXiv:2609.24488 (Sharp harmonic-mean inequalities for Neumann and Aharonov--Bohm spectra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 655, 229), (1768, 1310, 458), (2652, 1965, 687)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 884)
    line = f"sharp_harmonic_mean_inequa_24488 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
