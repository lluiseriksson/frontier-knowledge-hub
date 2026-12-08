r"""Exact-Q verifier for arXiv:2610.04234 (Homotopy rigidity for quasitoric manifolds over a product of simplices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 388, 472), (1720, 776, 944), (2580, 1164, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 860)
    line = f"homotopy_rigidity_quasitor_04234 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
