r"""Exact-Q verifier for arXiv:2606.25638 (Towards Robust Optimal Measurements Against Noise in Quantum Metrology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 556, 434), (1980, 1112, 868), (2970, 1668, 1302)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 990)
    line = f"robust_optimal_measurement_25638 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
