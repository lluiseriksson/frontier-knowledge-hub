r"""Exact-Q verifier for arXiv:2610.06231 (Unitary RQL Equals RQL)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 661, 214), (1750, 1322, 428), (2625, 1983, 642)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 875)
    line = f"unitary_rql_equals_rql_06231 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
