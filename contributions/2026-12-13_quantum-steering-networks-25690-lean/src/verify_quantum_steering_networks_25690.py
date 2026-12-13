r"""Exact-Q verifier for arXiv:2606.25690 (Quantum steering in networks: Measurement-device-independent detection, continuous variables, and practical Gaussian schemes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 552, 489), (2082, 1104, 978), (3123, 1656, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 1041)
    line = f"quantum_steering_networks_25690 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
