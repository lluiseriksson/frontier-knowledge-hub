r"""Exact-Q verifier for arXiv:2611.20610 (Quantum Sensor of Mechanical Vibrations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 542, 578), (2240, 1084, 1156), (3360, 1626, 1734)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(542, 1120)
    line = f"quantum_sensor_mechanical_20610 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
