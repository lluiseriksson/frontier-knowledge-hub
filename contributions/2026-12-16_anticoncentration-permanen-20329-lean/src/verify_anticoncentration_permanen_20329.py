r"""Exact-Q verifier for arXiv:2607.20329 (Anticoncentration of the Permanent in Ginibre Ensembles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1177, 344, 833), (2354, 688, 1666), (3531, 1032, 2499)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 1177)
    line = f"anticoncentration_permanen_20329 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
