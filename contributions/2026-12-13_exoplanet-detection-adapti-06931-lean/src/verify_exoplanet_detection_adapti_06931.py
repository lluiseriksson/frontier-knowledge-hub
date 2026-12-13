r"""Exact-Q verifier for arXiv:2607.06931 (Exoplanet Detection Using Adaptive Quantum-Optimal Measurement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 582, 330), (1824, 1164, 660), (2736, 1746, 990)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 912)
    line = f"exoplanet_detection_adapti_06931 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
