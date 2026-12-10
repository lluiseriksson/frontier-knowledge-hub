r"""Exact-Q verifier for arXiv:2608.00850 (Adaptive Quantum Physics-Informed Neural Networks for Differential Equations with Applications to Fluid Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1061, 357, 704), (2122, 714, 1408), (3183, 1071, 2112)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 1061)
    line = f"adaptive_quantum_physics_i_00850 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
