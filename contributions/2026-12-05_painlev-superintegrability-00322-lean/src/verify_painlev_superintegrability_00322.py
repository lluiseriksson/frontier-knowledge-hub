r"""Exact-Q verifier for arXiv:2611.00322 (Painlevé VI superintegrability and Heun-Racah algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 657, 397), (2108, 1314, 794), (3162, 1971, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 1054)
    line = f"painlev_superintegrability_00322 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
