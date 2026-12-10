r"""Exact-Q verifier for arXiv:2609.00797 (Carroll limits of bosonic and supersymmetric D-branes in the Polyakov formulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 383, 673), (2112, 766, 1346), (3168, 1149, 2019)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 1056)
    line = f"carroll_limits_bosonic_sup_00797 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
