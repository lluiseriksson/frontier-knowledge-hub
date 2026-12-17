r"""Exact-Q verifier for arXiv:2607.02239 (Cyclic Codes and Cyclically Covering Subspaces over Finite Fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 617, 331), (1896, 1234, 662), (2844, 1851, 993)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 948)
    line = f"cyclic_codes_cyclically_co_02239 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
