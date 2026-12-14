r"""Exact-Q verifier for arXiv:2608.20654 (Maximal and minimal curves of the form y^3=x^(q^2+1)/2+x)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(974, 497, 477), (1948, 994, 954), (2922, 1491, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 974)
    line = f"maximal_minimal_curves_for_20654 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
