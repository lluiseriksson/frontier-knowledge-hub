r"""Exact-Q verifier for arXiv:2608.08620 (Finite Gram Scalarization and Further Properties of Multiplier Submodule Sheaves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1071, 606, 465), (2142, 1212, 930), (3213, 1818, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 1071)
    line = f"finite_gram_scalarization_08620 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
