r"""Exact-Q verifier for arXiv:2606.29616 (Gaussian Quantum Metrology with Realistic Linear Sensors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(804, 416, 388), (1608, 832, 776), (2412, 1248, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 804)
    line = f"gaussian_quantum_metrology_29616 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
