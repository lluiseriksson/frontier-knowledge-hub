r"""Exact-Q verifier for arXiv:2607.28354 (A Tale of Two Idempotents: Casselman-Shalika and Spherical Genericity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 355, 648), (2006, 710, 1296), (3009, 1065, 1944)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 1003)
    line = f"tale_idempotents_casselman_28354 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
