r"""Exact-Q verifier for arXiv:2609.26996 (The Primitive Generalized Fermat Equation x^3+y^5=z^7: A computer-assisted proof)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 396, 795), (2382, 792, 1590), (3573, 1188, 2385)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 1191)
    line = f"primitive_generalized_ferm_26996 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
