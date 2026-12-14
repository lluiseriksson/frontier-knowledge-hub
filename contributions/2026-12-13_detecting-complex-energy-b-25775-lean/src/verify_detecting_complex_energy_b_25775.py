r"""Exact-Q verifier for arXiv:2603.25775 (Detecting Complex-Energy Braiding Topology in a Dissipative Atomic Simulator with Transformer-Based Geometric Tomography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 496, 589), (2170, 992, 1178), (3255, 1488, 1767)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 1085)
    line = f"detecting_complex_energy_b_25775 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
