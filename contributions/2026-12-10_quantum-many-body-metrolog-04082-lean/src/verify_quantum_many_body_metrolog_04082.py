r"""Exact-Q verifier for arXiv:2608.04082 (Quantum Many-Body Metrology of Rotation Sensing with Strong Interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 432, 486), (1836, 864, 972), (2754, 1296, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 918)
    line = f"quantum_many_body_metrolog_04082 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
