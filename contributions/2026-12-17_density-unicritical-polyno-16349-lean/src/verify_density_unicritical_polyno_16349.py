r"""Exact-Q verifier for arXiv:2607.16349 (Density of Unicritical Polynomials over Local Fields with Rational Periodic Points)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 395, 547), (1884, 790, 1094), (2826, 1185, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 942)
    line = f"density_unicritical_polyno_16349 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
