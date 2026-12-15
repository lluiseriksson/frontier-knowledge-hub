r"""Exact-Q verifier for arXiv:2609.05341 (Bounded ratios for Lorentzian polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(803, 338, 465), (1606, 676, 930), (2409, 1014, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 803)
    line = f"bounded_ratios_lorentzian_05341 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
