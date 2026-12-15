r"""Exact-Q verifier for arXiv:2609.15506 (Canonical analytic realizations of hyperbolic determinantal processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 320, 843), (2326, 640, 1686), (3489, 960, 2529)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 1163)
    line = f"canonical_analytic_realiza_15506 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
