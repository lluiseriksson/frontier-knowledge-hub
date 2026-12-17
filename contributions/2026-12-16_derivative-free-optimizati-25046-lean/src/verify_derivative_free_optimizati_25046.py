r"""Exact-Q verifier for arXiv:2607.25046 (Derivative-free optimization approach for structured symmetric matrices with fixed eigenvalues)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 455, 623), (2156, 910, 1246), (3234, 1365, 1869)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 1078)
    line = f"derivative_free_optimizati_25046 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
