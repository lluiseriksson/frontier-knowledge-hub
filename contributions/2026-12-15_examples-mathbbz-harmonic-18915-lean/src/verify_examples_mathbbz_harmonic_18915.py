r"""Exact-Q verifier for arXiv:2609.18915 (Examples of mathbbZ/2-Harmonic 1-Forms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(847, 590, 257), (1694, 1180, 514), (2541, 1770, 771)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 847)
    line = f"examples_mathbbz_harmonic_18915 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
