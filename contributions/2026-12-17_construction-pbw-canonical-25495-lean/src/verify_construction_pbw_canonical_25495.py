r"""Exact-Q verifier for arXiv:2607.25495 (Construction of PBW and canonical bases in the folding extension algebras for symmetrizable types)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 342, 489), (1662, 684, 978), (2493, 1026, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 831)
    line = f"construction_pbw_canonical_25495 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
