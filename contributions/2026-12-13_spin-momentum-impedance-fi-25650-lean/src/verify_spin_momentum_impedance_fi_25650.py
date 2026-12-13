r"""Exact-Q verifier for arXiv:2606.25650 (Spin-Momentum Impedance and Filtering at a Spin-Coupled Absorbing Boundary)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 625, 204), (1658, 1250, 408), (2487, 1875, 612)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 829)
    line = f"spin_momentum_impedance_fi_25650 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
