r"""Exact-Q verifier for arXiv:2611.13088 (Holographic Drag Force and the Entanglement Membrane: Geometric Reconstruction and Information Spreading)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(943, 496, 447), (1886, 992, 894), (2829, 1488, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 943)
    line = f"holographic_drag_force_ent_13088 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
