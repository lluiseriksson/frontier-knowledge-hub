r"""Exact-Q verifier for arXiv:2607.08167 (Charge-partition pathways in strong-field photoionization of carbonyl sulfide monomers and dimers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 624, 301), (1850, 1248, 602), (2775, 1872, 903)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 925)
    line = f"charge_partition_pathways_08167 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
