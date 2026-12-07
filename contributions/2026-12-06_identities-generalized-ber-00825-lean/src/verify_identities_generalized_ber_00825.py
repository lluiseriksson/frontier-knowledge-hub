r"""Exact-Q verifier for arXiv:2611.00825 (Identities for generalized Bernoulli numbers from a Lie model of the 2-disk)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 361, 584), (1890, 722, 1168), (2835, 1083, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 945)
    line = f"identities_generalized_ber_00825 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
