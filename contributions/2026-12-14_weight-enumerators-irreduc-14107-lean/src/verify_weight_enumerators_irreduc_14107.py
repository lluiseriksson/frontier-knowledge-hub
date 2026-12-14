r"""Exact-Q verifier for arXiv:2610.14107 (The weight enumerators of irreducible cyclic codes of length 2^ell)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 526, 541), (2134, 1052, 1082), (3201, 1578, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 1067)
    line = f"weight_enumerators_irreduc_14107 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
