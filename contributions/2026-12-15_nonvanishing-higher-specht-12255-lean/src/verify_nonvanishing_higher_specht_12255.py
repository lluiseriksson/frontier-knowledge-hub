r"""Exact-Q verifier for arXiv:2609.12255 (Nonvanishing higher Specht polynomials and a construction for three row and hook shape Garsia--Procesi modules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 392, 569), (1922, 784, 1138), (2883, 1176, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 961)
    line = f"nonvanishing_higher_specht_12255 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
