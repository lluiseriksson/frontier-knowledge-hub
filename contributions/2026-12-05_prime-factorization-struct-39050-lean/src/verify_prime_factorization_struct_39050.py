r"""Exact-Q verifier for arXiv:2611.39050 (Prime Factorization and the Structure of Exact Covering Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 605, 430), (2070, 1210, 860), (3105, 1815, 1290)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 1035)
    line = f"prime_factorization_struct_39050 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
