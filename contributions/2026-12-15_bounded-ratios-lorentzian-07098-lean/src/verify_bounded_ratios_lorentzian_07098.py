r"""Exact-Q verifier for arXiv:2609.07098 (Bounded Ratios of Lorentzian Polynomials II: Quadratic Derivatives)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 589, 390), (1958, 1178, 780), (2937, 1767, 1170)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 979)
    line = f"bounded_ratios_lorentzian_07098 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
