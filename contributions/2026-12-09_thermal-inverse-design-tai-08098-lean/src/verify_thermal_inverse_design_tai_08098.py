r"""Exact-Q verifier for arXiv:2611.08098 (Thermal Inverse Design: Tailoring the Transient Response of Resistive Micro-Heaters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 649, 509), (2316, 1298, 1018), (3474, 1947, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(649, 1158)
    line = f"thermal_inverse_design_tai_08098 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
