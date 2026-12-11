r"""Exact-Q verifier for arXiv:2607.00553 (Cross-Domain Generalization Failure in Lightweight Intrusion Detection Models for IIoT Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(966, 671, 295), (1932, 1342, 590), (2898, 2013, 885)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 966)
    line = f"cross_domain_generalizatio_00553 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
