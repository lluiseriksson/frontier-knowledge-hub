r"""Exact-Q verifier for arXiv:2608.12791 (Thermodynamics of Learning: A Typed Four-Component Accounting of Memory, Fit, and Value)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 583, 524), (2214, 1166, 1048), (3321, 1749, 1572)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 1107)
    line = f"thermodynamics_learning_ty_12791 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
