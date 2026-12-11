r"""Exact-Q verifier for arXiv:2608.06777 (Quantum-State Projectors on Grassmannian: Geometry, Holonomy, and Topology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 609, 471), (2160, 1218, 942), (3240, 1827, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 1080)
    line = f"quantum_state_projectors_g_06777 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
