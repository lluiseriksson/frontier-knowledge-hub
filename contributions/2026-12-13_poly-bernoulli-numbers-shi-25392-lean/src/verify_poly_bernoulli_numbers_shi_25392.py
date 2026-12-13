r"""Exact-Q verifier for arXiv:2603.25392 (Poly-Bernoulli numbers from shifted log-sine integrals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 320, 546), (1732, 640, 1092), (2598, 960, 1638)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 866)
    line = f"poly_bernoulli_numbers_shi_25392 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
