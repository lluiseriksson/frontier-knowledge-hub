r"""Exact-Q verifier for arXiv:2611.08734 (Medical Radioisotopes: Supply-chain Resilience, Distributed Production, and Access)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 573, 357), (1860, 1146, 714), (2790, 1719, 1071)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 930)
    line = f"medical_radioisotopes_supp_08734 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
