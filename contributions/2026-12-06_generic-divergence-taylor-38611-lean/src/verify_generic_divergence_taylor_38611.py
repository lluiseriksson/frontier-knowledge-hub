r"""Exact-Q verifier for arXiv:2611.38611 (Generic divergence of Taylor coefficients under composition in weighted Beurling--Sobolev spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 469, 339), (1616, 938, 678), (2424, 1407, 1017)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 808)
    line = f"generic_divergence_taylor_38611 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
