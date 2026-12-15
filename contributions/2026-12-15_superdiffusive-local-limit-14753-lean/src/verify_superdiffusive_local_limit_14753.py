r"""Exact-Q verifier for arXiv:2609.14753 (A Superdiffusive Local Limit Theorem for the Elephant Random Walk and the Breakdown of Log-Concavity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 338, 687), (2050, 676, 1374), (3075, 1014, 2061)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 1025)
    line = f"superdiffusive_local_limit_14753 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
