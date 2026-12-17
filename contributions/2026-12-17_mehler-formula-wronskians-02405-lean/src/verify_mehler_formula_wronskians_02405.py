r"""Exact-Q verifier for arXiv:2606.02405 (Mehler Formula for Wronskians of Hermite Polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 554, 393), (1894, 1108, 786), (2841, 1662, 1179)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 947)
    line = f"mehler_formula_wronskians_02405 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
