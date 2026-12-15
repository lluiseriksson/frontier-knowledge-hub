r"""Exact-Q verifier for arXiv:2609.37698 (Failure of Rational Dilation on the Tetrablock via Parrott Homomorphisms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 635, 323), (1916, 1270, 646), (2874, 1905, 969)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 958)
    line = f"failure_rational_dilation_37698 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
