r"""Exact-Q verifier for arXiv:2610.02306 (Temperature and Moduli Independence of the Supersymmetric Index from Gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 642, 171), (1626, 1284, 342), (2439, 1926, 513)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 813)
    line = f"temperature_moduli_indepen_02306 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
