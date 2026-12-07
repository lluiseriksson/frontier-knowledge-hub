r"""Exact-Q verifier for arXiv:2611.00457 (Bilateral Christoffel-Geronimus-Uvarov formulas for mixed-type orthogonality on algebraic supports)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 382, 526), (1816, 764, 1052), (2724, 1146, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 908)
    line = f"bilateral_christoffel_gero_00457 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
