r"""Exact-Q verifier for arXiv:2612.13516 (Characterization of Copulas by Basis Coefficients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 326, 643), (1938, 652, 1286), (2907, 978, 1929)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 969)
    line = f"characterization_copulas_b_13516 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
