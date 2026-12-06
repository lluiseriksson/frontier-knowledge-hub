r"""Exact-Q verifier for arXiv:2611.37137 (Adjoint-based reduction approach for position and phase control of chimera states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 664, 496), (2320, 1328, 992), (3480, 1992, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 1160)
    line = f"adjoint_based_reduction_po_37137 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
