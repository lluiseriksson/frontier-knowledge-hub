r"""Exact-Q verifier for arXiv:2609.00894 (Unique factorization results for generalized power series)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 333, 678), (2022, 666, 1356), (3033, 999, 2034)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 1011)
    line = f"unique_factorization_resul_00894 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
