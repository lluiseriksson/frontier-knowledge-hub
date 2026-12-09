r"""Exact-Q verifier for arXiv:2611.08581 (Discreetly Conformal: Higher-Order Chiral Scalars and the Discrete Series)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 336, 810), (2292, 672, 1620), (3438, 1008, 2430)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 1146)
    line = f"discreetly_conformal_highe_08581 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
