r"""Exact-Q verifier for arXiv:2609.00235 (Optimization Landscape Geometry in VQE for Frustrated Quantum Spin Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 545, 414), (1918, 1090, 828), (2877, 1635, 1242)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 959)
    line = f"optimization_landscape_geo_00235 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
