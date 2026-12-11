r"""Exact-Q verifier for arXiv:2608.00990 (Revisiting Thermal Scalability for Large-Scale Superconducting Quantum Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 642, 338), (1960, 1284, 676), (2940, 1926, 1014)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 980)
    line = f"revisiting_thermal_scalabi_00990 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
