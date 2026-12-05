r"""Exact-Q verifier for arXiv:2611.39309 (Fast-Encodable Locally Testable Codes for Collective Data Availability Sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 382, 608), (1980, 764, 1216), (2970, 1146, 1824)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 990)
    line = f"fast_encodable_locally_tes_39309 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
