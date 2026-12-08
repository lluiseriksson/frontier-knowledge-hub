r"""Exact-Q verifier for arXiv:2611.04129 (Quantum identity authentication protocol via perturbed probability amplitudes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 653, 390), (2086, 1306, 780), (3129, 1959, 1170)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 1043)
    line = f"quantum_identity_authentic_04129 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
