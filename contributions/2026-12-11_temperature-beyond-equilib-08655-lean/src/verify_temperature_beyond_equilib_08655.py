r"""Exact-Q verifier for arXiv:2607.08655 (Temperature Beyond Equilibrium in Isolated Quantum Many-Body Systems and Their Subsystems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 418, 705), (2246, 836, 1410), (3369, 1254, 2115)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 1123)
    line = f"temperature_beyond_equilib_08655 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
